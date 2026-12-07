import json
import unittest

from jsonschema import ValidationError

from scripts.validate_data import ROOT, validate_record


class ValidateDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "schemas" / "evidence-record.schema.json").open(
            encoding="utf-8"
        ) as schema_file:
            cls.evidence_schema = json.load(schema_file)
        with (ROOT / "schemas" / "match-observation.schema.json").open(
            encoding="utf-8"
        ) as schema_file:
            cls.match_schema = json.load(schema_file)

    def test_accepts_evidence_with_provenance(self):
        record = {
            "schema_version": 1,
            "id": "market-cap-observation",
            "claim": "A live measurement from the game.",
            "reliability_tier": 2,
            "status": "observed",
            "evidence": [
                {
                    "type": "live_observation",
                    "description": "Recorded from the in-game transfer screen.",
                }
            ],
        }
        validate_record(record, self.evidence_schema)

    def test_rejects_evidence_without_provenance(self):
        record = {
            "schema_version": 1,
            "id": "unsupported-claim",
            "claim": "An unsupported claim.",
            "reliability_tier": 1,
            "status": "verified",
            "evidence": [],
        }
        with self.assertRaises(ValidationError):
            validate_record(record, self.evidence_schema)

    def test_accepts_match_observation(self):
        record = {
            "schema_version": 1,
            "id": "league-match-2026-12-01",
            "date": "2026-12-01",
            "venue": "home",
            "ratings": {"us": 90, "opponent": 88},
            "our_tactic": {"formation": "4-3-3 B"},
            "score": {"us": 2, "opponent": 1},
            "stats": {"possession_us": 54},
        }
        validate_record(record, self.match_schema)

    def test_rejects_match_with_out_of_range_possession(self):
        record = {
            "schema_version": 1,
            "id": "league-match-2026-12-01",
            "date": "2026-12-01",
            "venue": "home",
            "ratings": {"us": 90, "opponent": 88},
            "our_tactic": {"formation": "4-3-3 B"},
            "score": {"us": 2, "opponent": 1},
            "stats": {"possession_us": 105},
        }
        with self.assertRaises(ValidationError):
            validate_record(record, self.match_schema)


if __name__ == "__main__":
    unittest.main()
