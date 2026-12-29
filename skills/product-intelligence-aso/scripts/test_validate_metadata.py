"""Regression cases for storefront metadata checks. Run with python3 -m unittest discover -s scripts."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


VALIDATOR = Path(__file__).with_name("validate-metadata.py")


class ValidatorTests(unittest.TestCase):
    def check(self, *listings, partial=False):
        with tempfile.TemporaryDirectory() as directory:
            metadata = Path(directory) / "listings.json"
            metadata.write_text(json.dumps({"listings": listings}), encoding="utf-8")
            command = [sys.executable, str(VALIDATOR), str(metadata)]
            if partial:
                command.append("--partial")
            result = subprocess.run(
                command,
                check=False, capture_output=True, text=True,
            )
        return result.returncode, json.loads(result.stdout)

    def test_exact_limits_across_locales(self):
        play = {
            "platform": "google-play", "locale": "es-MX", "surface": "main",
            "release_stage": "initial",
            "fields": {"app_name": "A" * 30, "short_description": "á" * 80,
                       "full_description": "Herramienta de estudio", "release_notes": "á" * 500},
        }
        apple = {
            "platform": "apple-app-store", "locale": "ar-SA", "surface": "main",
            "release_stage": "initial",
            "fields": {"app_name": "دفتر", "description": "ملاحظات", "keywords": "ح" * 50,
                       "support_url": "https://example.com/help"},
        }
        code, report = self.check(play, apple)
        self.assertEqual(code, 0)
        keyword = next(field for field in report["listings"][1]["fields"] if field["field"] == "keywords")
        self.assertEqual((keyword["length"], keyword["unit"]), (100, "utf8_bytes"))

        play["fields"]["short_description"] += "á"
        apple["fields"]["keywords"] += "ح"
        code, report = self.check(play, apple)
        self.assertEqual(code, 1)
        self.assertEqual(
            [field["length"] for listing in report["listings"] for field in listing["fields"]
             if field["status"] == "fail"],
            [81, 102],
        )

    def test_update_requirements_and_format(self):
        listing = {
            "platform": "apple-app-store", "locale": "en-US", "surface": "main",
            "release_stage": "update",
            "fields": {"app_name": "A", "description": "<p>Example</p>", "keywords": "notes, timer",
                       "support_url": "javascript:alert(1)"},
        }
        code, report = self.check(listing)
        self.assertEqual(code, 1)
        self.assertEqual({field["field"] for field in report["listings"][0]["fields"]
                          if field["status"] == "fail"},
                         {"app_name", "description", "keywords", "support_url", "whats_new"})

        listing["release_stage"] = "initial"
        listing["fields"]["whats_new"] = "First release"
        _, report = self.check(listing)
        whats_new = next(field for field in report["listings"][0]["fields"] if field["field"] == "whats_new")
        self.assertEqual(whats_new["status"], "fail")

    def test_partial_update_checks_only_supplied_text(self):
        listing = {
            "platform": "apple-app-store", "locale": "en-US", "surface": "main",
            "release_stage": "update", "fields": {"whats_new": "Fixed a crash when renaming a session."},
        }
        code, report = self.check(listing, partial=True)
        self.assertEqual(code, 0)
        self.assertFalse(report["required_fields_checked"])
        self.assertEqual([field["field"] for field in report["listings"][0]["fields"]], ["whats_new"])
        self.assertEqual(self.check(listing)[0], 1)
        listing["fields"]["whats_new"] = "x" * 4001
        self.assertEqual(self.check(listing, partial=True)[0], 1)

    def test_variant_field_eligibility(self):
        variant = {
            "platform": "apple-app-store", "locale": "en-US", "surface": "custom",
            "variant": "Quiet study", "release_stage": "update",
            "fields": {"promotional_text": "Make room for quiet study."},
        }
        self.assertEqual(self.check(variant)[0], 0)
        variant["fields"]["keywords"] = "study,planner"
        self.assertEqual(self.check(variant)[0], 1)
        variant["surface"] = "experiment"
        self.assertEqual(self.check(variant)[0], 2)

    def test_invalid_unicode_cannot_pass(self):
        listing = {
            "platform": "google-play", "locale": "en-US", "surface": "main",
            "release_stage": "initial", "fields": {"app_name": "\ud800"},
        }
        code, report = self.check(listing, partial=True)
        self.assertEqual(code, 1)
        self.assertIsNone(report["listings"][0]["fields"][0]["length"])

    def test_empty_batch_cannot_pass(self):
        self.assertEqual(self.check()[0], 2)
