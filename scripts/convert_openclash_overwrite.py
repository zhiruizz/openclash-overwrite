#!/usr/bin/env python3
"""Convert common OpenClash Ruby overwrite provider declarations to YAML."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def parse_providers(text: str) -> list[str]:
    result = []
    for line in text.splitlines():
        if "ruby_merge_hash" in line and "rule-providers" in line:
            result.append(line)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert OpenClash overwrite scripts")
    parser.add_argument("--script", required=True, type=Path)
    parser.add_argument("--rules", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    script = args.script.read_text(encoding="utf-8")
    providers = parse_providers(script)
    rules = []
    for line in script.splitlines() + (args.rules.read_text(encoding="utf-8").splitlines() if args.rules else []):
        if "RULE-SET" in line:
            rules.append(line.strip())

    out = ["+rule-providers:"]
    for item in providers:
        out.append("  # Convert provider declaration manually if complex Ruby syntax is used")
        out.append("  # " + item)
    if rules:
        out += ["", "+rules:"] + ["  - " + r.removeprefix("- ") for r in rules]

    result = "\n".join(out) + "\n"
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
