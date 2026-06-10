---
name: linkedin-company-branding
description: >
  Review a LinkedIn company page through the user's own logged-in browser and build
  an evidence-backed company branding blueprint that establishes the company as a
  practitioner-authority: a best-practices page audit, findings, strategy with
  concrete content pillars, a full page rewrite (taglines + overview), four phase
  flagship artifacts laddering to the company's offer, and a 60-day multi-voice,
  multi-format content plan (text, carousels, polls, newsletters, video briefs, live
  events, employee reshares) running LinkedIn's 3-2-1 content mix up the
  buyer-awareness ladder. Use when the user says "review our company page", "company
  page audit", "LinkedIn company branding", "brand content plan", "company content
  plan", "60-day brand plan", or asks to analyze a LinkedIn company page and plan its
  content. Read-only toward LinkedIn: never posts, edits, follows, or messages.
---

# LinkedIn Company Branding Blueprint

Turn a LinkedIn company page plus its website into a complete company
branding kit. All collection happens through the user's own logged-in browser
session — no Harvest, Unipile, or any third-party scraping API. The corporate
sibling of `linkedin-personal-branding`, built on a different spine: the
company page is audited against **LinkedIn Pages best practices**, and the
plan runs the **3-2-1 content mix**, **multi-voice publishing** (page +
named operators), **seven native formats**, and **four phase flagships** —
because a company motion is an orchestrated program, not one person's feed.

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
   resources, and announcements. People outrank pages in the feed — the plan
   is built around that fact.
8. **Exact deliverable counts.** 3 tagline variants, 4 flagship artifacts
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

## Requirements

- A browser automation tool connected to the user's real browser with a
  logged-in LinkedIn session (Claude in Chrome, chrome-devtools MCP,
  Playwright MCP, or equivalent). If none is available, stop and say what to
  connect.
- `python3` for `scripts/compute_metrics.py` and `scripts/validate_blueprint.py`.

## Outcome

One directory, `company-review/<slug>-<YYYYMMDD>/`, containing
`evidence.json`, `metrics.json`, `blueprint.json`, `report.md`,
`content-plan.md`, `artifacts/phase-1-<slug>.md` … `phase-4-<slug>.md`, and
`rows/day-01.md` … `day-60.md` — per `references/report-format.md`.

## Workflow

### Step 0: Inputs

Establish, asking only for what's missing (one question, all parts at once):

- **Company page**: a LinkedIn company URL or slug.
- **The offer** (required): what the company moves buyers toward — demo,
  assessment, pilot, call. Capture `name`, `primary_url`, `cta_keyword`,
  one-line description. Propose from the website and confirm.
- **Target ICP** (required): who the company sells to. Propose from the
  website's own language and confirm.
- **Named operators** (required for full output): 1–3 founders/execs/SMEs
  who will publish bold-opinion rows, appear in videos, and run the weekly
  employee-reshare slot — name, role, and a line on their voice. If the user
  provides none, those rows are written role-generic and flagged
  `needs_review` ("assign an operator").
- **Campaign context** (optional): launches, events, themes for this cycle —
  promotional and live_event rows carry them, as `scheduled` slots when the
  detail isn't known yet.
- **Third-party signals** (optional): links/notes the plan may react to.
- **Analysis window**: default 90 days.

### Step 1: Workspace and resume check

Create `company-review/<slug>-<YYYYMMDD>/` (with `artifacts/` and `rows/`).
If an output directory for this slug already has an `evidence.json` less
than a day old, offer to reuse it and skip to Step 3.

### Step 2: Collect evidence

Follow `references/collection-guide.md` exactly: verify session → company
page top card (`extract_company.js`, member view — `?viewAsMember=true` if
the user admins the page) → About tab (same script) → posts feed
(`extract_activity.js`; reposts of employee content are amplification
evidence, keep them) → optional exec skim → website (homepage + offer page +
case studies + resources) → assemble `evidence.json` per
`assets/example-evidence.json` with honest `collection_notes`.

Sanity-check before moving on; fall back to manual page reading on DOM
drift — never proceed on silently bad data.

### Step 3: Compute metrics

```
python3 <skill-dir>/scripts/compute_metrics.py <output-dir>
```

These numbers are now facts. Zero posts in the window is reported honestly
and the plan becomes the page's restart plan.

### Step 4: Review synthesis (report.md, part 1)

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

### Step 6: Design and GENERATE the 4 phase flagships

Per `references/artifact-system.md`. One flagship per phase — reposition
(worldview standard) → prove (calculator/benchmark, bridging to the offer) →
productize (audit/template) → activate (the playbook, one rung below the
offer). Reuse assets that already exist on the website. **Write each as a
real file** in `artifacts/phase-N-<slug>.md` — opinionated thresholds,
complete checks, worked examples, substantial enough to anchor a fortnight.
Field-pattern claims get `proof_required` flags unless the evidence contains
the numbers.

### Step 7: 60-day content plan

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

Write `blueprint.json` covering every section of
`assets/blueprint-schema.json`, then:

```
python3 <skill-dir>/scripts/validate_blueprint.py <output-dir>
```

Fix every ERROR and re-run until exit 0. Review warnings deliberately; the
text-style warnings are house rules — fix them.

### Step 9: Close-out

Tell the user, briefly: the page score with the bottom line · top 3 revenue
leaks · the recommended tagline · the 4 flagships and the offer they ladder
to · the weekly mix and format spread · which rows await named operators or
event details (`scheduled` / `needs_review`) · where everything lives · what
was deliberately NOT done (no posting, no page edits) · the flagship hosting
decision needed before day 9.

## Safety boundaries

- Use only the user's own logged-in session, viewing only what it can
  already view. No credential handling, no access workarounds.
- Read-only on LinkedIn — navigation and scrolling only.
- Human pacing; respect scroll caps; stop on any checkpoint interstitial.
- Collected data stays in the local output directory.

## Failure handling

- **No browser tool**: stop after Step 0; offer to proceed from user-supplied
  page export/screenshots with `collection_notes.method: "manual"`.
- **Extractors return junk**: DOM drift — extract manually from page text,
  note it, continue.
- **Admin view trap**: force member view with `?viewAsMember=true`.
- **No named operators**: operator rows ship role-generic with
  `needs_review` flags; say so at close-out.
- **Zero page activity**: proceed honestly; the plan is the restart plan.
- **Mid-run interruption**: everything written so far is valid; rerunning
  resumes from the evidence reuse check in Step 1.
