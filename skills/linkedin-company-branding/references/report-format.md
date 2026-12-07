# Deliverable Kit Format

For an audit deliver evidence.json, metrics.json, blueprint.json and report.md. The full kit adds the assets and calendar listed below. Both reports include the sourced strategic activity review, the complete rewrite and all three buyer-resource concepts from [analysis and copy](analysis-and-copy.md). In report.md lead with the buyer-fit bottom line and proposed copy, then give the scorecard, evidence and priorities. Label unavailable sections. In full mode use [the drafting desk](drafting-desk.md) for research and copy handoff.


Everything lands in one output directory:
`company-review/<slug>-<YYYYMMDD>/`

```
evidence.json     # page + posts + amplification + website + ICP + offer + operators + signals
metrics.json      # deterministic metrics (compute_metrics.py output)
blueprint.json    # machine-readable deliverable (validated against assets/blueprint-schema.json)
report.md         # the human review: scores, findings, activity review, strategy, page rewrite, flagship ladder
content-plan.md   # 60-day plan overview
artifacts/phase-1-<slug>.md … phase-4-<slug>.md   # the 4 generated flagship assets
rows/day-01.md … day-60.md   # one execution-ready row per day
```

## report.md structure

1. Header (company, window, counts, ICP, offer, named operators)
2. **Page Score: NN/100** — table of the 5 dimensions, then per-dimension
   subscores + evidence (including the observed 3-2-1 mix classification and
   format variety of the page's actual posts)
3. **What's Working / Revenue Leaks** — tagged findings, bottom line
4. **Activity Review** — cadence/engagement facts from metrics.json, post
   classification (archetypes AND content categories), themes/tone/hooks/
   proof, amplification observations (who carries the voice today), posting
   guidance
5. **Strategy** — buyer persona · strategic gap · strategic opportunity ·
   fit score + assessment · campaign thesis · audience angle · **content
   pillars** (each: name, definition, 3 example topics, ICP pain, category
   affinity) · publishing notes · next steps
6. **Page Rewrite** — 3 tagline variants + recommendation · the rewritten
   About/overview · page analysis · banner/CTA-button/completeness notes ·
   voice & style guide (page register + each operator's register) ·
   improvement checklist
7. **The Offer & The Ladder** — the offer and how the 4 flagships ladder to
   it across the phases and awareness stages
8. **Phase Flagships** — table: phase, flagship, type, drop day, keyword,
   what it demonstrates; hosting decision callout (needed before day 9)
9. **60-Day Content Plan** — pointer to content-plan.md and rows/, the
   weekly 3-2-1-1 grid, format spread, publisher split, scheduled/needs-
   review row list

## content-plan.md structure

```markdown
# 60-Day Brand Content Plan — <Company>

Offer everything ladders to: **<name>** — <url> (keyword: <KEYWORD>)
Operators: <name (role)> · <name (role)>

Arc: Weeks 1–2 Reposition · 3–4 Prove · 5–6 Productize · 7–8 Activate · 57–60 offer week
Weekly mix: 3 educational · 2 humanizing · 1 promotional · 1 amplification
Awareness ladder: days 1–12 problem_unaware · 13–26 problem_aware · 27–38 problem_quantified · 39–48 why_now · 49–54 solution_aware · 55–60 product_aware

| Phase | Flagship | Type | Drop | Keyword |
…4 rows…

| Day | Wk | Cat | Format | Publisher | Stage | Wave | Title | Status |
…all 60 rows…
```

`Status`: ✅ post_ready · 📅 scheduled (event-tied, copy deferred) · ⚠️
needs_review.

## rows/day-NN.md structure

Frontmatter (all formats):

```yaml
day, week, title, content_category, format, publisher,
archetype, buyer_awareness_stage, campaign_phase, primary_goal, source_mode,
cta_type, wave_role, flagship_phase, flagship (slug or null),
target_persona, problem_angle, quantification_angle, urgency_angle,
content_offer_mode, content_offer_artifact, estimated_output_posts,
proof_required, review_status, post_ready, items_to_verify, to_fix
```

Body by format:

- **text_post**: the publishable post.
- **carousel**: `## Caption` · `## Slides` (one `### Slide N: <heading>` with
  body + `*Visual:*` line) · `## Design` (overall direction + source
  materials).
- **poll**: `## Setup post` · `## Poll` (question + options) · `## Follow-up
  comment`.
- **newsletter_article**: `## Announcement post` · `## Article outline`
  (H2 headings + summaries) · `## Attached flagship` (slug).
- **video**: `## Draft caption` · `## Recording brief` (theme, outcome,
  featured people) · `## Interview questions` (the 5) · `## Repurposing
  plan`.
- **live_event**: `## Announcement post` · `## Event brief` (title, format,
  premise, timing, host/guests) · `## Outline` · `## Promo plan`.
- **employee_reshare**: `## Operator post brief` (who, the angle, the
  @mention) · `## Page reshare comment` (the publishable comment) ·
  `## Timing`.

## blueprint.json

Must validate via `scripts/validate_blueprint.py` (pass the output DIRECTORY
so flagship files are checked). Sections: `meta`, `offer`, `observed_page`,
`scores`, `findings`, `activity_review`, `strategy` (with pillar objects),
`page_rewrite`, `flagship_artifacts` (exactly 4, files must exist),
`content_plan` (exactly 60 rows with format-correct `asset_brief`s). The
markdown files are renderings of this object — when fixing validation
errors, fix both.
