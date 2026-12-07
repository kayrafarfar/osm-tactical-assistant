# Match observations

Store one match observation per `.json` file in this directory. Validate records
against `schemas/match-observation.schema.json` with
`python scripts/validate_data.py`.

Enter only observed or user-provided match data. Keep tactical conclusions in
`hypothesis_note` as hypotheses; a valid record is not proof that a tactic
caused a result.
