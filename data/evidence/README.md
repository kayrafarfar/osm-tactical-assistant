# Evidence records

Store one evidence record per `.json` file in this directory. Validate records
against `schemas/evidence-record.schema.json` with `python scripts/validate_data.py`.

Use the reliability tier definitions in `SKILL.md`. Record the provenance and
scope of a claim, and keep unverified, inferred, and unknown information labeled
as such. Do not copy a claim into the skill guidance just because it passes
schema validation.
