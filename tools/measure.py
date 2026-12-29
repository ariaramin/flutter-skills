"""Measure a checkout or clean source archive with tiktoken's o200k_base."""
import argparse
import csv
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import tiktoken

ENCODING = tiktoken.get_encoding("o200k_base")
FENCE = re.compile(r"^ *```[^\n]*\n(.*?)^ *``` *$", re.M | re.S)


def tokens(text):
    return len(ENCODING.encode_ordinary(text))


def sources(root):
    if (root / ".git").exists():
        listing = subprocess.check_output(
            ["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=root
        )
        paths = {root / name for name in listing.decode().split("\0") if name}
    else:
        paths = root.rglob("*")
    for path in sorted(paths):
        if path.is_file() and not path.is_symlink():
            try:
                yield path.relative_to(root).as_posix(), path.read_bytes().decode()
            except UnicodeDecodeError:
                continue  # Binary asset


def split_entry(content):
    if not content.startswith("---\n"):
        return "", content
    end = content.index("\n---\n", 4) + 5
    return content[:end], content[end:]


def repeated_words(body, seen):
    """Count each word covered by an already-seen 12-word run at most once."""
    words = body.lower().split()
    repeated = end = 0
    for i in range(len(words) - 11):
        phrase = " ".join(words[i:i + 12])
        if phrase in seen:
            repeated += i + 12 - max(i, end)
            end = i + 12
        seen.add(phrase)
    return repeated


def measure(root, output):
    totals = Counter()
    seen = set()
    assets = {}
    costs = {}
    entries = {}
    for name, content in sources(root):
        size = tokens(content)
        totals["repository"] += size
        if name.startswith(("skills/", "rules/")):
            totals["distribution"] += size
        if re.fullmatch(r"skills/[^/]+/SKILL.md|rules/[^/]+\.md", name):
            entries[name] = content
        elif name.startswith("skills/") and name.endswith((".md", ".dart")):
            costs[name] = size
            assets[name] = (size, sum(map(tokens, FENCE.findall(content))))

    names = {path.split("/")[1] for path in entries if path.startswith("skills/")}
    mentions = re.compile(r"(?<![\w-])(?:" + "|".join(map(re.escape, sorted(names))) + r")(?![\w-])")
    output.writerow("path lines words characters tokens frontmatter body optional "
                    "core_code optional_code repeated_words other_skill_mentions".split())
    for name, content in entries.items():
        front, body = split_entry(content)
        skill = name.startswith("skills/")
        folder = name.rsplit("/", 1)[0] + "/"
        linked = [v for k, v in assets.items() if k.startswith(folder)]
        optional = sum(v[0] for v in linked)
        examples = sum(v[1] for v in linked)
        code = sum(map(tokens, FENCE.findall(body)))
        repeated = repeated_words(body, seen)
        others = set(mentions.findall(content)) - {name.split("/")[1]}
        costs[name] = tokens(body if skill else content)
        output.writerow([name, len(content.splitlines()), len(content.split()), len(content),
                         tokens(content), tokens(front), tokens(body), optional,
                         code, examples, repeated, " ".join(sorted(others))])
        totals["skills" if skill else "rules"] += 1
        totals["core" if skill else "rule_tokens"] += costs[name]
        if skill:
            totals["core_lines"] += len(body.splitlines())
            totals["discovery"] += tokens(front)
        totals.update(optional=optional, core_code=code, optional_code=examples,
                      repeated_words=repeated)
    print(dict(totals), file=sys.stderr)
    return costs


def cases(costs, destination):
    table = Path(__file__).resolve().parents[1] / "audit/CASES.md"
    rows = [line for line in table.read_text(encoding="utf-8").splitlines()
            if line.startswith("| ")][2:]
    with destination.open("w", newline="", encoding="utf-8") as stream:
        out = csv.writer(stream)
        out.writerow(["task", "global", "activated", "optional", "total"])
        for row in rows:
            task, primary, extra, reference, *_ = map(str.strip, row.strip("|").split("|"))
            global_rule = costs["rules/rules.md"]
            active = sum(costs[f"skills/{s}/SKILL.md"] for s in (primary, extra) if s != "-")
            optional = 0 if reference == "-" else costs[f"skills/{primary}/references/{reference}"]
            out.writerow([task, global_rule, active, optional, global_rule + active + optional])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--cases", type=Path, help="Also write fixed-route task costs to this CSV")
    args = parser.parse_args()
    costs = measure(args.root.resolve(), csv.writer(sys.stdout, lineterminator="\n"))
    if args.cases:
        cases(costs, args.cases)
