#!/usr/bin/env python3
"""Validate CSV rows against a small versionable data contract."""
import argparse
import csv
import json
from pathlib import Path


def validate(rows, contract):
    errors, seen = [], {name: set() for name, rule in contract["columns"].items() if rule.get("unique")}
    required = set(contract["columns"])
    for index, row in enumerate(rows, 2):
        for name in required - set(row): errors.append({"row": index, "column": name, "kind": "missing-column"})
        for name, rule in contract["columns"].items():
            value = row.get(name, "")
            if rule.get("required") and value == "": errors.append({"row": index, "column": name, "kind": "required"}); continue
            if value and rule.get("type") == "integer":
                try: numeric = int(value)
                except ValueError: errors.append({"row": index, "column": name, "kind": "type"}); continue
                if "min" in rule and numeric < rule["min"]: errors.append({"row": index, "column": name, "kind": "min"})
            if rule.get("unique") and value:
                if value in seen[name]: errors.append({"row": index, "column": name, "kind": "duplicate"})
                seen[name].add(value)
    return {"rows": len(rows), "errors": errors, "valid": not errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file"); parser.add_argument("contract")
    args = parser.parse_args()
    with open(args.csv_file, newline="", encoding="utf-8") as handle: rows = list(csv.DictReader(handle))
    report = validate(rows, json.loads(Path(args.contract).read_text()))
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["valid"] else 1)


if __name__ == "__main__":
    main()
