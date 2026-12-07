import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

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
                    "method": "Read the displayed value from a user-provided screenshot.",
                }
            ],
        }
        validate_record(record, self.evidence_schema)

    def test_rejects_evidence_without_verification_method(self):
        record = {
            "schema_version": 1,
            "id": "missing-method",
            "claim": "An observation without a recorded method.",
            "reliability_tier": 2,
            "status": "observed",
            "evidence": [
                {
                    "type": "live_observation",
                    "description": "A value was seen.",
                }
            ],
        }
        with self.assertRaises(ValidationError):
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
            "our_tactic": {
                "formation": "4-3-3 B",
                "pressing": "High",
                "style": "Attacking",
                "tempo": "Fast",
                "marking": "Zonal",
                "offside_trap": "Off",
                "tackling": "Normal",
            },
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

    def test_accepts_match_context_and_observation_limits(self):
        record = {
            "schema_version": 1,
            "id": "contextual-match-2026-12-01",
            "date": "2026-12-01",
            "venue": "away",
            "ratings": {"us": 90, "opponent": 88},
            "our_tactic": {"formation": "4-3-3 B"},
            "score": {"us": 0, "opponent": 0},
            "stats": {},
            "context": {
                "match_importance": "Cup semi-final",
                "fitness": "Values transcribed from squad screen",
            },
            "observation_notes": "Opponent formation was not visible.",
        }
        validate_record(record, self.match_schema)

    def test_markdown_local_links_resolve(self):
        link_pattern = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
        broken_links = []
        for markdown_path in ROOT.rglob("*.md"):
            text = markdown_path.read_text(encoding="utf-8")
            for target in link_pattern.findall(text):
                target = target.strip().split()[0].strip("<>")
                if "://" in target or target.startswith(("mailto:", "//")):
                    continue
                local_target = unquote(target.split("#", 1)[0].split("?", 1)[0])
                if not local_target:
                    continue
                resolved = (markdown_path.parent / Path(local_target)).resolve()
                if not resolved.exists():
                    broken_links.append(
                        f"{markdown_path.relative_to(ROOT)} -> {local_target}"
                    )

        self.assertEqual([], broken_links, "\n".join(broken_links))

    def test_skill_frontmatter_has_required_metadata(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill_text.startswith("---\n"))
        metadata = skill_text.split("---", 2)[1]
        self.assertRegex(metadata, r"(?m)^name: osm-tactical-assistant$")
        self.assertRegex(metadata, r"(?m)^description: .+")

    def test_nationality_bonus_is_not_active_guidance(self):
        active_guidance = "\n".join(
            (ROOT / path).read_text(encoding="utf-8")
            for path in (
                "SKILL.md",
                "README.md",
                "references/mechanics-and-economy.md",
                "references/tactics-and-counters.md",
            )
        ).casefold()
        mechanics = (ROOT / "references" / "mechanics-and-economy.md").read_text(
            encoding="utf-8"
        ).casefold()

        self.assertIn(
            "former claim that five same-nationality players yield a hidden "
            "squad bonus is unverified",
            mechanics,
        )
        self.assertNotIn("activate a hidden squad strength bonus", active_guidance)

    def test_legacy_mechanics_are_not_active_instructions(self):
        active_guidance = "\n".join(
            (ROOT / path).read_text(encoding="utf-8")
            for path in (
                "SKILL.md",
                "references/mechanics-and-economy.md",
                "references/tactics-and-counters.md",
            )
        ).casefold()
        unsupported_instructions = (
            "every transfer simulation window (8 per day, every 2 hours)",
            "85 and above, set slider to the 75% - 80% band",
            "resting a player for one match restores them to 100% form",
            "if defenders equal forwards",
            "green (lenient) | reckless",
            "vs 4-3-3 a/b",
        )

        for instruction in unsupported_instructions:
            with self.subTest(instruction=instruction):
                self.assertNotIn(instruction, active_guidance)


if __name__ == "__main__":
    unittest.main()
