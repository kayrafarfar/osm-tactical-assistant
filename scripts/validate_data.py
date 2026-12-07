#!/usr/bin/env python3
"""Validate JSON records in data/ against the repository's JSON Schemas."""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, ValidationError


ROOT = Path(__file__).resolve().parents[1]
DATASETS = {
    "evidence": "evidence-record.schema.json",
    "matches": "match-observation.schema.json",
}


def validate_record(record, schema):
    """Raise ValidationError if a record does not satisfy its schema."""
    Draft202012Validator(
        schema, format_checker=FormatChecker()
    ).validate(record)


def main():
    failures = 0
    checked = 0

    for dataset, schema_name in DATASETS.items():
        schema_path = ROOT / "schemas" / schema_name
        data_dir = ROOT / "data" / dataset
        with schema_path.open(encoding="utf-8") as schema_file:
            schema = json.load(schema_file)
        Draft202012Validator.check_schema(schema)

        for path in sorted(data_dir.rglob("*.json")):
            checked += 1
            try:
                with path.open(encoding="utf-8") as record_file:
                    record = json.load(record_file)
                validate_record(record, schema)
            except (json.JSONDecodeError, ValidationError) as error:
                print(f"{path.relative_to(ROOT)}: {error}", file=sys.stderr)
                failures += 1

    if failures:
        print(f"Validation failed: {failures} invalid record(s) out of {checked}.")
        return 1

    print(f"Validation passed: {checked} record(s) checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
