#!/usr/bin/env python3
"""Check storefront metadata against a documented rule snapshot."""

import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


DEFAULT_RULES = Path(__file__).resolve().parents[1] / "references" / "metadata-rules.json"
STAGES = {"initial", "update"}
UNITS = {"code_points", "utf8_bytes"}


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON key: {key}")
        obj[key] = value
    return obj


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def is_web_url(value):
    if any(char.isspace() or ord(char) < 32 for char in value) or "\\" in value:
        return False
    try:
        parts = urlsplit(value)
        return bool(
            parts.scheme in {"http", "https"} and parts.hostname
            and parts.username is None and (parts.port is None or parts.port > 0)
        )
    except ValueError:
        return False


def check_format(format_name, value):
    if format_name == "plain_text" and re.search(r"</?[A-Za-z][^>]*>", value):
        return "Use plain text and remove HTML tags."
    if format_name == "web_url" and not is_web_url(value):
        return "Supply a complete HTTP or HTTPS URL with a hostname and no credentials."
    if format_name == "apple_keywords":
        terms = value.split(",")
        if any(len(term) < 3 or term != term.strip() for term in terms):
            return "Use terms longer than two characters separated by ASCII commas with no surrounding spaces."
    return None


def load_rules(path):
    rules = read_json(path)
    date.fromisoformat(rules["reviewed_on"])
    if set(rules["platforms"]) != {"google-play", "apple-app-store"}:
        raise ValueError("Rules must cover both supported storefronts.")
    for platform, spec in rules["platforms"].items():
        fields = spec["fields"]
        if not spec["main_required"] or not set(spec["main_required"]) <= fields.keys():
            raise ValueError(f"Invalid required fields in rules for {platform}.")
        for surface, eligible in spec["surfaces"].items():
            if surface not in {"custom", "experiment"} or not eligible or not set(eligible) <= fields.keys():
                raise ValueError(f"Invalid {surface} surface in rules for {platform}.")
        for name, rule in fields.items():
            unit, maximum = rule.get("unit"), rule.get("max")
            minimum = rule.get("min", 0)
            valid_limit = (unit is None and maximum is None and "min" not in rule) or (
                unit in UNITS and type(minimum) is int and type(maximum) is int and 0 <= minimum <= maximum
            )
            if (
                not valid_limit or not is_web_url(rule["source"])
                or rule.get("stage") not in STAGES | {None}
                or rule.get("format") not in {None, "plain_text", "apple_keywords", "web_url"}
                or ("required" in rule and (type(rule["required"]) is not bool or "stage" not in rule))
            ):
                raise ValueError(f"Invalid rule for {platform}.{name}.")
    return rules


def validate_field(name, value, rule, allowed, required, reviewed_on):
    unit = rule.get("unit")
    result = {
        "field": name,
        "length": None,
        "unit": unit,
        "minimum": rule.get("min"),
        "maximum": rule.get("max"),
        "source": rule.get("source"),
        "reviewed_on": reviewed_on if rule else None,
        "status": "pass",
        "issues": [],
    }
    issues = result["issues"]
    if isinstance(value, str):
        try:
            byte_length = len(value.encode("utf-8"))
        except UnicodeEncodeError:
            issues.append("Replace the invalid Unicode characters.")
        else:
            if unit == "utf8_bytes":
                result["length"] = byte_length
            elif unit == "code_points":
                result["length"] = len(value)
    if not allowed:
        issues.append("Remove this field from the specified platform, surface, or release stage.")
    elif value is None and required:
        issues.append("Supply this required field.")
    elif not isinstance(value, str) or not value.strip():
        issues.append("Supply non-blank text or omit the optional field.")
    else:
        length = result["length"]
        if length is not None and length > rule["max"]:
            issues.append(f"Shorten to {rule['max']} {unit} or fewer.")
        if length is not None and length < rule.get("min", 0):
            issues.append(f"Expand to at least {rule['min']} {unit}.")
        format_issue = check_format(rule.get("format"), value)
        if format_issue:
            issues.append(format_issue)
    if issues:
        result["status"] = "fail"
    return result


def validate_listing(listing, rules, partial):
    required_keys = {"platform", "locale", "surface", "release_stage", "fields"}
    if (
        not isinstance(listing, dict) or not required_keys <= listing.keys()
        or not listing.keys() <= required_keys | {"market", "variant"}
    ):
        raise ValueError("Each listing needs platform, locale, surface, release_stage, and fields.")
    platform, locale, surface, stage, fields = (
        listing[key] for key in ("platform", "locale", "surface", "release_stage", "fields")
    )
    if platform not in rules["platforms"] or stage not in STAGES:
        raise ValueError("Use a supported platform and an initial or update release stage.")
    if not isinstance(locale, str) or not re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*", locale):
        raise ValueError("Use a locale identifier such as en-US or es-419.")
    if not isinstance(fields, dict) or not fields:
        raise ValueError("fields must be a non-empty object.")
    for key in ("market", "variant"):
        if key in listing and (not isinstance(listing[key], str) or not listing[key].strip()):
            raise ValueError(f"{key} must be a non-blank string.")

    spec = rules["platforms"][platform]
    field_rules = spec["fields"]
    if surface == "main":
        if "variant" in listing:
            raise ValueError("Use variant only with a custom or experiment surface.")
        eligible = {field for field, rule in field_rules.items() if rule.get("stage", stage) == stage}
        required = set(spec["main_required"])
        required.update(field for field in eligible if field_rules[field].get("required"))
    else:
        if surface not in spec["surfaces"] or "variant" not in listing:
            raise ValueError("Use a supported metadata surface and name the variant.")
        eligible = set(spec["surfaces"][surface])
        required = set()

    if partial:
        required.clear()

    results = [
        validate_field(
            field, fields.get(field), field_rules.get(field, {}), field in eligible, field in required,
            rules["reviewed_on"]
        )
        for field in sorted(fields.keys() | required)
    ]
    return {
        **{key: value for key, value in listing.items() if key != "fields"},
        "status": "fail" if any(field["status"] == "fail" for field in results) else "pass",
        "fields": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metadata", type=Path)
    parser.add_argument("--rules", type=Path, default=DEFAULT_RULES)
    parser.add_argument("--partial", action="store_true", help="Check supplied fields only.")
    args = parser.parse_args()
    try:
        rules = load_rules(args.rules)
        payload = read_json(args.metadata)
        if not isinstance(payload, dict) or payload.keys() != {"listings"}:
            raise ValueError("Input must contain only the listings array.")
        listings = payload["listings"]
        if not isinstance(listings, list) or not listings:
            raise ValueError("Provide at least one listing.")
        results = [validate_listing(listing, rules, args.partial) for listing in listings]
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(json.dumps({"status": "invalid_input", "error": str(error)}))
        return 2

    failed = any(listing["status"] == "fail" for listing in results)
    print(json.dumps({
        "status": "fail" if failed else "pass",
        "scope": "Text lengths, selected formats, and text-field eligibility only",
        "rules_reviewed_on": rules["reviewed_on"],
        "required_fields_checked": not args.partial,
        "listings": results,
    }, ensure_ascii=True, indent=2))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
