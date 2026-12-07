---
name: linkedin-company-branding
description: Audit a LinkedIn company page against an ICP using available Audienti or connected readers. Score the page, analyze page activity and employee amplification, rewrite taglines, About and CTAs, and design three buyer resources. A full company branding kit adds four flagships and a 60-day multi-voice, seven-format plan.
---

# LinkedIn Company Branding Blueprint

Review a company page from the perspective of the buyer the user wants to reach.

- **Audit or rewrite request:** use the LinkedIn URL and ICP. Deliver the complete diagnostic, activity analysis, recommendations, three copy directions, finished rewrite and three buyer-resource concepts. Write evidence.json, metrics.json, blueprint.json and report.md. Set meta.mode to "audit".
- **Full branding kit or content-plan request:** build the same review, then execute the artifact and calendar steps below. Set meta.mode to "full". The established company 3-2-1 mix, practitioner voices, seven formats and four flagships govern the campaign.

## Core invariants

1. **Evidence before judgment.** Collect the page, its posts, and the website
   first. Never invent activity, metrics, customers, or outcomes that are not
   in the evidence.
2. **Deterministic metrics are facts.** `compute_metrics.py` output is the
   source of truth for cadence and engagement. Quote it; never contradict it.
3. **Read-only toward LinkedIn.** Navigate, scroll, and read. Never follow,
   react, comment, post, or edit anything (v1 scope).
4. **Audit against the platform's own best practices.** Scores come from
   `references/scoring-rubric.md` — page completeness, the 3-2-1 mix, native
   format variety, employee amplification — applied to evidence with
   confidence levels.
5. **Stable taxonomy only.** Archetypes, awareness stages, content
   categories, formats, publishers, wave roles, source modes, and CTAs come
   from `references/post-taxonomy.md`. Never rename.
6. **The 3-2-1(+1) weekly mix is law.** Every plan week: 3 educational, 2
   humanizing, 1 promotional, 1 amplification row — validated exactly. The
   awareness ladder is fixed by day (1–12 problem_unaware → 55–60
   product_aware); early rows never pitch.
7. **Multi-voice is structural.** Every row names its publisher. Bold-opinion
   and amplification rows route to named operators; the page carries proof,
   resources, and announcements. Use individual voices where firsthand experience substantiates a claim.
8. **Full-kit deliverable counts.** 3 tagline variants, 4 flagship artifacts
   (generated as real files), 60 rows with format-correct briefs.
   `validate_blueprint.py` must pass before close-out.
9. **All killer, no filler — practitioner positioning is the goal.** Every
   row passes the five kill-filler tests in `references/artifact-system.md`
   (humanizing rows also pass real-people-real-moments). Rows extract from
   the live flagship. Brand-megaphone voice is a defect.
10. **Everything ladders to the offer.** Four flagships, one per phase, the
    last one rung below the offer; no flagship is hollow bait.
11. **Files are the deliverable.** Write progressively; a crash should leave
    usable partial output.

## Inputs and output

Use a LinkedIn company page URL and the target ICP, supplied as a description or a brief the agent can read. Use its roles, company context, responsibilities and jobs. A website, offer record and browser login are optional. Infer a visible offer only from owned evidence. If none is clear, diagnose the gap. For a full kit, record the current offer, campaign context, third-party signals, and any named operators with their actual role and voice. Keep unassigned operator posts marked for review. If a full-kit offer cannot be established, deliver the complete audit now and identify the missing campaign decision.

Use Python 3 for the bundled metrics and validation scripts. Start with a 90-day activity window unless the caller supplies another. Use [reader routing](references/reader-routing.md) for Audienti, other connected readers and exports. Keep artifacts in the caller's output directory following [the report format](references/report-format.md).

## Workflow

### Step 1: Workspace and resume check

Create `company-review/<slug>-<YYYYMMDD>/` (with `artifacts/` and `rows/`).
If an output directory for this slug already has an `evidence.json` less
than a day old, offer to reuse it and skip to Step 3.

### Step 2: Collect evidence

Follow [reader routing](references/reader-routing.md). Inspect the actual target, recent activity and relevant linked destinations. Use [the collection guide](references/collection-guide.md) for field mapping and browser extraction where appropriate. Write evidence.json in the format of assets/example-evidence.json. Record each source, identity, time window and coverage. Spot-check author, permalink, text and counts on two or three items when available.

### Step 3: Compute metrics

```
python3 <skill-dir>/scripts/compute_metrics.py <output-dir>
```

These numbers are now facts. Zero posts in the window is reported honestly
and the plan becomes the page's restart plan.

Read metrics.json alongside collection_notes. Counts measure the retrieved sample. If a route hides activity or engagement, report that limitation and withhold the affected comparison. Distinguish a verified inactive feed from missing access.

### Step 4: Review synthesis (report.md, part 1)

Use [analysis and copy](references/analysis-and-copy.md) for the full V10 review, including commercial messaging, comment alignment, conversion timing, link strategy, concrete experiments and source attribution. Populate the strategy_review, lead_magnets and evidence_log fields of blueprint.json. These carry the analysis in both delivery modes.


Read `references/scoring-rubric.md` and `references/post-taxonomy.md` first.
Then write:

1. **Scores.** Five dimensions (page_optimization, content_presence,
   amplification_systems, inbound_infrastructure, social_proof) with
   subscores, confidence, and concrete evidence — including the observed
   3-2-1 mix classification and native-format variety of the page's actual
   posts. Weighted authority score.
2. **Findings.** `whats_working` / `revenue_leaks` with rubric tags. Bottom
   line.
3. **Activity review.** Classify the page's posts (archetypes AND content
   categories), themes/tone/hook/proof patterns with evidence counts,
   amplification observations (who carries the company's voice today),
   engagement facts from `metrics.engagement`.
4. **Strategy.** Buyer persona · strategic gap · strategic opportunity · fit
   score with honest assessment · **campaign thesis** · **audience angle** ·
   **3–5 concrete content pillars** — each an object: name, definition, 3
   example topics, the ICP pain it maps to, its category affinity ·
   publishing notes · next steps.

### Step 5: Page rewrite (report.md, part 2)

Per the rubric: 3 tagline variants (A outcome, B authority, C hybrid) with a
recommendation; the rewritten About/overview (8-part structure, practitioner
voice, real proof only); page analysis; banner/CTA-button/completeness
notes; the voice & style guide (page register AND each operator's register);
improvement checklist.

Before planning a campaign, deliver the three resource concepts and prioritize the actual edits. For each high-priority change show the current wording or visible element, its effect on the ICP, the replacement and the source. In audit mode skip the artifact and calendar steps, assemble blueprint.json and report.md, then run the same validator. In full mode continue below. Use [the drafting desk](references/drafting-desk.md) for row research and finished copy.

### Step 6 (full kit): Design and GENERATE the 4 phase flagships

Per `references/artifact-system.md`. One flagship per phase — reposition
(worldview standard) → prove (calculator/benchmark, bridging to the offer) →
productize (audit/template) → activate (the playbook, one rung below the
offer). Reuse assets that already exist on the website. **Write each as a
real file** in `artifacts/phase-N-<slug>.md` — opinionated thresholds,
complete checks, worked examples, substantial enough to anchor a fortnight.
Field-pattern claims get `proof_required` flags unless the evidence contains
the numbers.

### Step 7 (full kit): 60-day content plan

Follow `references/post-system.md` (the weekly grid: 3-2-1-1 categories ×
formats × publishers, the awareness ladder, fortnight waves, CTA discipline)
and `references/formats.md` (per-format briefs and writing rules). Generate
fortnight by fortnight, flagship first, then its 14 rows:

- **text rows**: publish-ready copy, house style.
- **carousels**: caption + 5–8 slides with per-slide copy and visual
  direction.
- **polls**: setup copy, the question, 2–4 options, the follow-up comment.
- **newsletter drops**: announcement post + article outline mapping the
  flagship.
- **videos**: recording briefs — featured people, 5 interview questions,
  repurposing plan.
- **live events**: premise, timing, host, promo plan (usually `scheduled`).
- **employee reshares**: the operator's post angle (@mentioning the org) +
  the page's reshare comment + timing.

Every row honors its awareness stage, extracts from the live flagship where
the stage allows, passes the kill-filler tests, and flags unverifiable
claims via `proof_required` + `needs_review` — never invented numbers,
customers, or reception claims. Event-dependent promotional rows use
`review_status: scheduled` with the brief and timing complete. Write
`rows/day-NN.md` per `references/report-format.md` and maintain
`content-plan.md` as you go.

### Step 8: Assemble and validate blueprint.json

Use the matching mode in [the blueprint schema](assets/blueprint-schema.json). Both modes include the observed surface, dimension scores and confidence, findings, activity review, commercial strategy, rewrite, three buyer resources and the evidence log. A full kit adds the verified offer, generated assets and 60-day plan.

```sh
python3 <skill-dir>/scripts/validate_blueprint.py <output-dir>
```

Correct validation errors. Verify quotations, ready-to-paste copy, source links and proposed edits against the collected material. Review any warnings about the calendar before marking a full kit ready.

### Step 9: Deliver the review

Lead with the buyer's first obstacle, the recommended replacement and its supporting evidence. Give the score or coverage limit, the other prioritized changes, and links to the report and structured results. For a full kit, include the generated assets and calendar and identify any rows awaiting proof, access or owner decisions. When the agent has no writable workspace, return the report and structured results directly to the caller and identify any script verification it could not run.

## Access and recovery

Use available, authorized reads and the caller's permitted budget. Keep LinkedIn collection read-only. Use browser extractors only on a session the user can already access. Respect checkpoints. If a connector cannot return a section, try an available reader with that coverage or use supplied material. Mark the source and gap. Distinguish author activity from received engagement. Return a coverage note if no target evidence can be verified.

Resume from saved evidence after confirming the target, ICP, time window and collection date. In audit mode close with the score or coverage limit, the highest-impact edit, recommended copy, and the report path. In full mode also link the generated assets and calendar, with unresolved proof and owner assignments identified.
