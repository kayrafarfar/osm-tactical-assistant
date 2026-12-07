# Tactical analysis and match review

## What this guide supports

This is a decision framework, not a verified OSM counter chart. The previous guide's slider combinations, line instructions, marking/offside rules, referee mapping and formation-specific counters had no source, version, or test data in the repository. They are listed in the [legacy claim audit](claim-audit.md); none should be presented as a proven match-engine rule.

The [official OSM Help Center](https://support.onlinesoccermanager.com/hc/en-us) encourages trying tactics to see what suits a team. The wording is recorded in [`data/evidence/osm-official-tactics-experimentation.json`](../data/evidence/osm-official-tactics-experimentation.json); it is general advice, not evidence for any specific formation, setting or match-engine effect.

Use the tactical options actually shown in the user's game. A general football argument (for example, preferring width when a squad has suitable wide players) is an inference, not evidence that the OSM engine rewards that choice.

## Build a conditional plan

Assess these factors when supplied:

- Relative team strength using comparable in-game measures, not an assumed overall-rating formula.
- Position fit and quality of the likely starting XI and replacements.
- Opponent formation, visible strengths and weaknesses, and how recently that setup was observed.
- Home/away venue, match importance, form, fitness, injuries and suspensions.
- Available tactical controls, referee information, and any user constraints.

Then give the user a preferred option and, where meaningful, an alternative. Explain the football reasoning, label unverified engine effects, and name the trade-off. Revisit the recommendation if missing information (especially an opponent change, unavailable starter, or unavailable setting) would alter it. Never frame a formation matchup as a guaranteed win formula.

Do not treat a tactical slider value, referee color, offside setting, marking choice, lineup instruction or other UI label as universal across versions/platforms. Ask for the relevant screen or exact options if it matters.

## Testing a tactical hypothesis

The former formation counters, marking/offside rules and referee-to-tackling mappings in the audit are not match instructions. If the user wants to evaluate one, label it as an unverified hypothesis, record the exact available settings and game context, then compare observed results while noting differences in squad strength, opponent, venue and lineup. One result does not verify a counter or mechanic; do not present a proposed test as a prediction or guaranteed advantage.

## Record a match

`schemas/match-observation.schema.json` describes optional structured records. Save only results and conditions supplied by the user or transcribed from a screenshot. Record uncertainty rather than guessing unreadable values. Useful observations include:

- Date, competition, opponent and venue.
- Both teams' displayed strengths and observed formations.
- Our formation and settings, plus the opponent setup when known.
- Starting lineup/availability context, if supplied.
- Score, shots, shots on target, possession and notable events, if shown.
- A short hypothesis, kept separate from the recorded facts.

## Learn cautiously

Compare records with similar conditions and show the actual sample size and differences. A raw win/loss tally does not isolate a tactic's effect: team strength, opponent, venue, lineup and match events can all differ. A small or non-comparable sample is descriptive only. Do not invent a minimum sample that supposedly proves a counter or causal effect. Ask for more comparable observations when they could meaningfully distinguish between explanations.
