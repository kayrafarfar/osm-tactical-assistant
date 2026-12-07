# OSM Tactical Assistant Skill

An AI agent skill that turns any LLM assistant into an **evidence-based, disciplined Online Soccer Manager (OSM) assistant manager**, replacing outdated internet myths with verified in-game mechanics.

Built from real-season measurements, flip-grinding economy tracking, form/rotation math, and strict epistemic source verification.

## Features

- **6-Tier Information Reliability System:** Separates official mechanics and live in-game measurements from single-source AI-generated fan-site rumors.
- **Verified Transfer & Flip-Grinding Rules:** ~2.5x - 2.6x max ceiling multiplier, 85-rating pricing split, <25M fast-sale band, and 8 daily transfer simulation cycles.
- **Pre-Match Decision Framework:** Position-specific line scoring (`FW=Att / MID=Mid / DEF=Def`), referee-based tackling, and coherent slider/marking/offside setups.
- **Form & Derby Rotation Math:** 1-match rest = 100% form recovery, plus yellow-card protection ahead of key derbies.

## Repository Structure

```text
osm-tactical-assistant/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   └── evidence-submission.yml
│   └── workflows/
│       └── validate-data.yml
├── data/
│   ├── evidence/
│   └── matches/
├── references/
├── schemas/
├── scripts/
└── tests/
```

## Installation & Usage

1. Clone this repository or download the `.zip` package.
2. Add the `osm-tactical-assistant` folder (or `SKILL.md`) to your AI assistant's skill/instructions directory (Gemini, Claude, Cursor, etc.).
3. Share screenshots or squad/opponent details from OSM and ask:
   - *"Audit my squad, identify positional gaps, and build my transfer list."*
   - *"My next opponent plays 4-4-2 with a strict referee. How should I set up?"*
   - *"I have a derby in 3 days. Plan my rotation and form recovery."*

## Data Validation

Evidence records and match observations are kept separate from the skill guidance:

- Evidence records use `schemas/evidence-record.schema.json` and belong in `data/evidence/`.
- Match observations use `schemas/match-observation.schema.json` and belong in `data/matches/`.
- Keep provenance and uncertainty explicit. The six reliability tiers in `SKILL.md` are unchanged; an observation or single-source claim must not be presented as an official mechanic.

Each data file must contain one JSON record. Validate the repository data with Python 3.11 or newer:

```shell
python -m pip install -r requirements-dev.txt
python scripts/validate_data.py
python -m unittest discover -s tests
```

The GitHub Actions workflow runs the validator and tests on pushes and pull requests.

To propose a new or corrected claim, use the **Evidence submission** issue template and include the source or in-game observation needed to assess it.
