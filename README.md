# LinkedIn Company Branding

Audit a LinkedIn company page against an ICP using available Audienti or connected readers. Score the page, analyze page activity and employee amplification, rewrite taglines, About and CTAs, and design three buyer resources. A full company branding kit adds four flagships and a 60-day multi-voice, seven-format plan. The URL and ICP are sufficient for an audit.

## Run an audit

Give your agent the target LinkedIn URL and the buyer you want to reach. For example, “Audit this company page for plant managers who own shift changeovers. Show what the buyer sees now and give me copy I can use.”

The audit delivers a source log, deterministic activity metrics, a five-dimension scorecard, commercial strategy, a full rewrite and three buyer-resource concepts. Open report.md for the recommendations and blueprint.json for structured results. A full branding request also produces the campaign below.

Use [the standalone skill](skills/linkedin-company-branding/SKILL.md) with any compatible agent. Audienti-connected agents can retrieve the entry with `audienti skills show linkedin-company-branding --json`. Codex, Claude Code and Grok users can install `linkedin-company-branding@audienti` from [the Audienti marketplace](https://github.com/audienti/plugins).

In Claude Code, install directly from the public catalog.

```text
/plugin install linkedin-company-branding --marketplace audienti/plugins
```

## Data access

Start with the agent's available Audienti tools or its own connected profile readers. Combine sources for missing fields. Browser access and exports are alternatives. Each finding is limited to what the agent can verify. See [reader routing](skills/linkedin-company-branding/references/reader-routing.md) for tool IDs and evidence mapping.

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

## Full branding kit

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

## Validation

Use Python 3 to run `scripts/compute_metrics.py <output-directory>` and `scripts/validate_blueprint.py <output-directory>` from the [skill directory](skills/linkedin-company-branding/). The bundled fixture in assets/example-evidence.json can be copied into a temporary directory as evidence.json for a metrics smoke test.
