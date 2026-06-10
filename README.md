# LinkedIn Company Branding

Codex and Claude Code plugin that reviews a LinkedIn **company page** through
**your own logged-in browser** and produces a complete company branding kit —
no third-party scraping APIs. The corporate sibling of
[linkedin-personal-branding](https://github.com/audienti/linkedin-personal-branding),
built on a different spine: a company motion is an orchestrated program, not
one person's feed.

## What makes it the company playbook

- **Audited against LinkedIn Pages best practices** — page completeness, the
  3-2-1 content mix, native format variety, employee amplification.
- **The 3-2-1(+1) weekly mix as law**: every plan week ships 3 Educational
  ("Good to Know") + 2 Humanizing ("Good to Feel") + 1 Promotional ("Good to
  Buy") + 1 Amplification slot — the employee-reshare choreography where a
  named operator posts @mentioning the org and the page reshares it.
- **Seven native formats** to avoid text-only fatigue: text posts, carousels,
  **polls**, **newsletter articles**, **short-video recording briefs**,
  **live events**, and **employee reshares** — each with its own complete
  brief structure.
- **Multi-voice publishing**: every row names its publisher — the page or a
  named operator (founder/exec/SME). Bold opinions and reshares route to
  humans; proof, resources, and announcements to the page. People outrank
  pages in the feed; the plan is built around that fact.
- **Four phase flagships** instead of weekly drops — one substantial generated
  asset per 2-week phase (reposition → prove → productize → activate),
  dropped as a newsletter article and promoted by a 6-row wave woven through
  the weekly cadence, laddering to your offer.
- **The buyer-awareness ladder** (from Audienti v10's brand content plan):
  problem-unaware → problem-aware → problem-quantified → why-now →
  solution-aware → product-aware, fixed by day. Early rows never pitch.
- **Scheduled slots**: event-tied promotional rows lock cadence, brief, and
  timing now and defer final copy until the event nears.

## What it produces

One run yields `company-review/<slug>-<date>/`:

| File | Contents |
| --- | --- |
| `report.md` | Page score (5-dimension rubric incl. observed 3-2-1 mix), findings, activity + amplification review, strategy with campaign thesis and concrete content pillars, full page rewrite (3 taglines + overview), the offer ladder |
| `artifacts/phase-1…4-*.md` | **Four generated flagship assets** — benchmarks, calculators, audits, playbooks extracted from the company's real method |
| `content-plan.md` | 60-day overview: weekly 3-2-1-1 grid, format spread, publisher split, awareness ladder |
| `rows/day-01.md` … `day-60.md` | Execution-ready rows: publish-ready posts, slide-by-slide carousel packages, poll setups, newsletter outlines, recording briefs (5 interview questions + repurposing plan), live-event briefs, reshare choreography |
| `evidence.json` | Everything collected: page, posts, amplification notes, website, operators |
| `metrics.json` | Deterministic page-activity metrics |
| `blueprint.json` | The full machine-readable deliverable, schema-validated |

## How it works

1. **Collect** — drives your browser to read the company page (member view),
   its About tab, its posts feed, and your website using your existing
   LinkedIn session.
2. **Measure** — `compute_metrics.py` turns the page's feed into
   deterministic facts.
3. **Score** — five dimensions: page optimization, content presence (incl.
   the observed 3-2-1 mix), amplification systems, inbound infrastructure,
   social proof.
4. **Rewrite** — taglines, About/overview, banner and CTA-button notes, voice
   guide covering the page register and each operator's register.
5. **Build** — four flagship artifacts laddering to your offer, generated as
   real files.
6. **Plan** — the 60-day grid, validated end-to-end: weekly mix, formats,
   publishers, wave slots, awareness ladder, per-format briefs, house style.

**Read-only by design (v1):** it never posts, edits, follows, or messages on
LinkedIn. Publishing the plan is yours to do.

## Requirements

- A browser automation tool connected to your real browser with LinkedIn
  logged in:
  - Claude Code: [Claude in Chrome](https://www.anthropic.com/chrome) or a
    chrome-devtools MCP server
  - Codex: a chrome-devtools or Playwright MCP server attached to your Chrome
    profile
- `python3` (stdlib only — no packages to install)

## Usage

> Review our LinkedIn company page and build our company branding blueprint.

> Run a company branding review for linkedin.com/company/acme — our ICP is
> heads of security at mid-market SaaS, the offer is the platform demo, and
> our operators are Jane (CEO) and Priya (Head of CS).

> Build our 60-day brand content plan from our company page and website.

The skill asks once for the offer, the ICP, the named operators (who publish
the bold-opinion rows, appear in videos, and run the weekly reshare slot),
and optional campaign context / third-party signals.

## Repository layout

```text
.claude-plugin/plugin.json
.codex-plugin/plugin.json
skills/linkedin-company-branding/SKILL.md
skills/linkedin-company-branding/references/scoring-rubric.md
skills/linkedin-company-branding/references/post-taxonomy.md
skills/linkedin-company-branding/references/post-system.md
skills/linkedin-company-branding/references/artifact-system.md
skills/linkedin-company-branding/references/formats.md
skills/linkedin-company-branding/references/collection-guide.md
skills/linkedin-company-branding/references/report-format.md
skills/linkedin-company-branding/scripts/extract_company.js
skills/linkedin-company-branding/scripts/extract_activity.js
skills/linkedin-company-branding/scripts/compute_metrics.py
skills/linkedin-company-branding/scripts/validate_blueprint.py
skills/linkedin-company-branding/assets/blueprint-schema.json
skills/linkedin-company-branding/assets/example-evidence.json
```

## Marketplace metadata

```json
{
  "name": "linkedin-company-branding",
  "source": {
    "source": "url",
    "url": "https://github.com/audienti/linkedin-company-branding.git"
  },
  "policy": {
    "installation": "AVAILABLE",
    "authentication": "ON_INSTALL"
  },
  "category": "Marketing"
}
```

## Validation

```bash
python3 skills/linkedin-company-branding/scripts/compute_metrics.py skills/linkedin-company-branding/assets/example-evidence.json
node --check skills/linkedin-company-branding/scripts/extract_company.js
node --check skills/linkedin-company-branding/scripts/extract_activity.js
```

(`compute_metrics.py` writes a `metrics.json` next to the evidence file; safe
to delete.)

## Privacy & conduct

- Uses only your own logged-in session and views only what it can already view.
- Human pacing and scroll caps during collection; stops immediately on any
  LinkedIn checkpoint.
- Everything collected stays in local files in the output directory.

## Lineage

Fuses Audienti v10's `brand_content_plan_report` (awareness-stage ladder,
campaign phases, multi-format briefs, source modes) with LinkedIn Pages best
practices (the 3-2-1 mix, native format variety, employee amplification) and
the flagship/offer-ladder engine from `linkedin-personal-branding`.
