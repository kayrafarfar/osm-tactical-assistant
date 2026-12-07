# Audit of legacy gameplay claims

**Audit date:** 2026-12-07

**Scope:** All specific mechanics, tactical rules and numerical recommendations in the previous `SKILL.md`, `references/mechanics-and-economy.md` and `references/tactics-and-counters.md`.

**Method:** Compared each claim with repository records and references; no source or reproducible, versioned test was identified for the listed claims. An official Help Center statement about trying tactics is recorded separately, but it does not support a specific mechanic or any claim below.

**Disposition:** Every claim below is **unknown / not verified from this repository**. This does not prove a claim false; it means it must not be used as an established mechanic. Re-evaluate only with dated, scoped evidence. Sources and test notes should be submitted as described in `../data/evidence/README.md`.

## Market and economy

| Legacy claim | Audit disposition |
|---|---|
| Maximum listing price is about 2.5–2.6 times base value. | Unknown; no source, version, or price test recorded. |
| Players below rating 85 should be listed at the maximum; players rated 85+ sell faster around 75–80% of a slider. | Unknown; threshold, slider meaning and outcome are unsupported. |
| Listings at or below 25M sell reliably, while listings over 30M sell very slowly. | Unknown; currency context, sample and observation dates are absent. |
| Forwards sell slower than midfielders and defenders. | Unknown; no comparable market observations recorded. |
| Eight transfer simulations occur daily, two hours apart; all four slots should stay occupied. | Unknown; schedule, slot count and revenue effect are unsupported. |
| Purchases cost at least one Boss Coin and require the full offer in cash. | Unknown; no current in-game or official evidence recorded. |
| A 4/4 transfer list guarantees better income or an empty slot loses a sale opportunity. | Unknown; the causal claim has not been tested or sourced. |

## Squad, training and club mechanics

| Legacy claim | Audit disposition |
|---|---|
| Forward lineup strength uses Att, midfield uses Mid or `(Att + Def) / 2`, and defenders/goalkeepers use Def; market Ovr misstates their value. | Unknown; rating formulas and the UI interpretation lack a source. Use displayed attributes without asserting this formula. |
| An 18–22-player squad is ideal and larger squads waste wages. | Unknown; no wage, roster, or performance comparison recorded. |
| Exact natural position grants a performance bonus. | Unknown; no documented mechanic or controlled test recorded. |
| Five players of one nationality activate a hidden squad bonus. | Unknown; no source or reproducible test recorded. |
| Players aged 25 or younger develop faster; progression slows above about 110 rating. | Unknown; age effect and rating threshold lack versioned evidence. |
| Repeating training in one day has diminishing returns; a near-full progress bar gives a quick +1. | Unknown; no training observations or method recorded. |
| Training directly increases market value and creates a reliable buy/train/sell loop. | Unknown; neither value changes nor profitability are established. |
| Captain should be the oldest starter; penalties go to the highest-Att forward; free kicks/corners go to the highest-rated midfielder. | Unknown; specialist effects and selection rules lack evidence. |
| Four sponsor boards should always be active; savings gives 2% interest. | Unknown; counts, rate and conditions lack current evidence. |
| Training ground, stadium capacity, then pitch quality is the correct upgrade order. | Unknown; no sourced or user-specific cost/benefit comparison recorded. |

## Form, tactics and match engine

| Legacy claim | Audit disposition |
|---|---|
| Players lose about 4–5% form per match and recover to 100% after one match of rest. | Unknown; definitions, conditions and measurements are absent. |
| Rotating a B-team before a derby restores the A-team to 100% and removes suspension risk. | Unknown; recovery and card-risk effects are unsupported. |
| Pressing, style and tempo must be aligned; three named slider combinations are more effective. | Unknown; these labels and effects may vary and have no test record. |
| Fixed attacking, balanced and defensive line-instruction sets are optimal. | Unknown; no mechanic evidence or comparative results recorded. |
| Defender/forward count determines zonal versus man marking; pressing at 75+ mandates man marking. | Unknown; rule and threshold are unsupported. |
| Offside trap should be on only with 3–4 defenders, high pressing and a high line, and off with 5–6 defenders or a deep block. | Unknown; no official source or tested comparisons recorded. |
| Green/blue/yellow/orange/red referee colors map to fixed tackling settings. | Unknown; color meanings and card effects are not established here. |
| Favoring teams should use normal tackling against strict referees. | Unknown; not supported by recorded match data. |
| Specific formations, game plans and marking choices counter 4-3-3, 4-4-2, 4-5-1, 4-2-3-1, 5-3-2 or 6-3-1. | Unknown; the former counter chart was not sourced or validated. No formation guarantees a result. |
| At least three “comparable” matches are enough to draw tactical conclusions. | Unsupported threshold; a small set can suggest a hypothesis but cannot establish causation. |
| Scouting immediately before kickoff prevents a last-minute formation change. | Unknown; no evidence or control over another manager's actions. |
| Yellow-card warnings predict suspension risk in the stated way; resting a starter removes that risk. | Unknown; no current rule or test recorded. |
| Position modifiers or formation changes resolve out-of-position pack rewards. | Unknown; pack rewards, modifiers and the claimed effect have no evidence here. |
| The earlier match schema's 0–100 slider bounds, fixed marking/tackling choices and boolean offside field represent universal OSM controls. | Unknown; those schema assumptions were removed. The current schema records the exact UI value/label as text instead. |

## How to update this audit

Do not silently replace an unknown with “verified.” Add a structured record under `data/evidence/` with the source or direct observation, evidence class, method, date, game version/platform when known, sample and limitations. Record contradictory findings separately. Update the relevant guidance only when its confidence and scope are explicit; keep version-sensitive or conflicting findings labeled.
