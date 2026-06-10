# 60-Day Company Page Content System

## Goal

Run a LinkedIn company page the way the platform actually rewards — the
**3-2-1 content mix** from LinkedIn Pages best practices, multi-voice
publishing, native format variety — while shipping 4 flagship assets and
walking the market up the buyer-awareness ladder toward the offer.

Four interlocking spines:

1. **The 3-2-1(+1) weekly mix** — the cadence law (below).
2. **The awareness ladder** — every row carries a `buyer_awareness_stage`,
   ascending in a fixed sequence across the days.
3. **Phase flagships** — one substantial artifact per 2-week phase, dropped
   as a newsletter article and promoted by a 6-row wave.
4. **Multi-voice publishing** — every row names its publisher: the page or a
   named operator.

## The 3-2-1(+1) weekly mix

Per LinkedIn Pages best practices, a structured mix prevents the page from
feeling like a ghost town or a pure sales pitch. Every week (weeks 1–8):

- **3 × Educational ("Good to Know")** — industry insights, trends,
  step-by-step guides, frameworks. Carousels, charts, native documents, and
  polls carry these well.
- **2 × Humanizing ("Good to Feel")** — employee spotlights, milestones,
  behind-the-scenes, bold opinions on the industry. Authentic stories and
  real people perform exceptionally.
- **1 × Promotional ("Good to Buy")** — client wins, case studies, subtle
  product mentions, event/newsletter announcements. Event-tied rows may ship
  as `scheduled` slots (brief + timing locked, copy written closer to the
  event) — the cadence and timing are the point.
- **+1 × Amplification** — the employee-reshare slot: a named operator posts
  in their own voice @mentioning the organization, and the page reshares it
  with a comment. People outrank pages in the feed; this slot is how the
  page borrows human reach every single week.

`content_category` ∈ `educational | humanizing | promotional | amplification`
— the weekly counts are validated.

## The awareness ladder (fixed by day)

| Days | Stage | Job |
|---|---|---|
| 1–12 | `problem_unaware` | make the problem visible |
| 13–26 | `problem_aware` | give it language and edges |
| 27–38 | `problem_quantified` | price it on the buyer's numbers |
| 39–48 | `why_now` | the cost of waiting |
| 49–54 | `solution_aware` | what good looks like, vendor-agnostic |
| 55–60 | `product_aware` | how the offer runs the method; the ask |

Deterministic — the validator enforces it. Early-stage rows never pitch;
`dm_me` CTAs only from day 39.

## Campaign phases and flagships

`campaign_phase` by week: 1–2 `reposition` · 3–4 `prove` · 5–6 `productize` ·
7–8 `activate` (offer week inherits `activate`).

One **flagship artifact per phase** (4 total — see
`references/artifact-system.md`), dropped on the phase's second Tuesday
(days 9, 23, 37, 51) as a **newsletter article** whose attached asset is the
generated artifact file. Each fortnight runs a 6-row promotion wave woven
into the 3-2-1 cadence:

| Wave role | Slot | Week of fortnight |
|---|---|---|
| `agitation` | day 1 educational text | first |
| `tactical` | day 2 educational carousel | first |
| `contrarian` | day 3 humanizing bold-opinion (operator) | first |
| `drop` | day 2 newsletter article | second |
| `proof` | day 6 promotional row | second |
| `activation` | day 4 poll | second |

All other rows carry `wave_role: "none"` but still extract from the live
flagship where natural.

## The weekly grid (canonical)

| Day | Category | Format | Publisher | Notes |
|---|---|---|---|---|
| 1 | educational | text_post | page | insight/trend; wave `agitation` in odd weeks |
| 2 | educational | carousel (odd wks) / **newsletter_article** (even wks) | page | odd = framework walkthrough (wave `tactical`); even = **flagship drop** |
| 3 | humanizing | text_post | **operator** | bold industry opinion in a named human's voice; wave `contrarian` in odd weeks |
| 4 | educational | poll (wks 1,2,3,5,6,7) / carousel (wks 4,8) | page | discussion starter; wave `activation` in even weeks |
| 5 | humanizing | video | page | employee spotlight / behind-the-scenes / milestone — recording brief for real people |
| 6 | promotional | carousel (wks 1,2,3,5,6,7) / **live_event** (wks 4,8) | page | client wins, case stories, event announcements; wave `proof` in even weeks |
| 7 | amplification | employee_reshare | **operator** + page | operator posts @mentioning the org; page reshares with comment |

Days 57–60 (offer week, `recap` wave role): promotional text (receipts) ·
educational carousel (the thresholds, as slides) · educational text (the
symptom-to-flagship map) · promotional text (the standing offer, `dm_me`).

### Canonical counts (60 rows)

Formats: **19 text_post · 13 carousel · 6 poll · 4 newsletter_article ·
8 video · 2 live_event · 8 employee_reshare**

Categories: **26 educational · 16 humanizing · 10 promotional ·
8 amplification** (3-2-1-1 exactly, weeks 1–8)

Publishers: 16 operator rows (days 3 and 7 of each week); day-5 videos are
page-published but feature named humans.

Archetypes (secondary classification, taxonomy labels): roughly 12
`founder_story` · 8 `contrarian_pov` · 8 `community_milestone` · 7
`diagnostic_framework` · 7 `audience_activation` · 7 `results_case_study` ·
5 `tactical_blueprint` · 4 `resource_guide` · 2 `feature_announcement`.

## CTA discipline

- Flagship drops (newsletters): `comment_keyword` or `visit_link`.
- Polls: the poll IS the CTA (`comment_prompt`).
- Employee reshares: `soft_reflection` on the page reshare; the operator's
  post carries its own single ask.
- `dm_me` only from day 39, at most once per week.
- One CTA per row. External links in the first comment, never a text body.

## Quality rules

- No repeated hooks. No more than 2 consecutive rows with the same archetype
  or the same format.
- Weekly 3-2-1-1 category counts are exact (validated).
- Every row passes the five kill-filler tests in
  `references/artifact-system.md`.
- Every fortnight contains its full 6-role wave.
- Rows extract from the live flagship where the stage allows; humanizing rows
  extract from real people and real moments — never stock sentiment.
- Promotional `scheduled` rows still need the full brief and timing
  rationale; only copy is deferred.

## Voice grounding

- The page speaks as practitioners, never a megaphone; operator rows are
  written in that named human's register (intake collects their voice notes).
- Real proof only; gaps get `proof_required` + `needs_review`, never
  invention.
- Per-format writing rules live in `references/formats.md`.
