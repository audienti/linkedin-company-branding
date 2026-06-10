# LinkedIn Company Page Scoring Rubric

## Goal

Score the company page with deterministic criteria first, then use generation
only for summary and synthesis. Where `metrics.json` provides a deterministic
number (cadence, mix, engagement), that number is the fact — score against
it, never against an impression.

## 1. Page Optimization

Score out of 10 using:

- tagline clarity (named buyer + named outcome, not category jargon)
- ICP clarity
- offer clarity
- CTA button presence and fit (Visit website / Contact us / Sign up)
- about/overview structure (problem → method → proof → ask)
- proof density in page copy
- completeness (industry, size, specialties, locations filled)
- banner support (does the cover image state the promise?)

## 2. Content Presence

Score out of 10 using:

- post recency (`metrics.summary`, newest post date in evidence)
- posting cadence (`metrics.cadence.posts_per_week`)
- **3-2-1 mix adherence**: classify the observed posts into
  educational/humanizing/promotional and compare against LinkedIn's
  recommended 3:2:1 ratio — pages drift toward all-promotional (sales
  pitch) or all-announcement (ghost town), and either pattern scores low
- topic coherence (pillars visible across posts)
- originality vs reshare/announcement ratio (`metrics.content_mix`)
- **native format variety**: text, documents/carousels, polls, video,
  newsletters, live events — a text-only or announcement-only feed fatigues
- practitioner voice strength (operators talking vs brand megaphone)

Cadence anchors: 3+ posts/week is strong, 1–3 is workable, under 1 is weak,
zero posts in the window caps this dimension at 3.

## 3. Amplification Systems

Score out of 10 using:

- **employee-reshare motion**: does the page reshare posts where executives
  or employees @mention the organization? (The single highest-leverage
  amplification play in LinkedIn's own best practices)
- employee/exec advocacy visible (named humans resharing, commenting, posting
  about the company's topics)
- founder/leadership presence (do executives carry the thesis publicly?)
- engagement reciprocity (does the page converse in comments or broadcast?)
- community or newsletter infrastructure (a LinkedIn newsletter is both a
  format and a subscription asset)
- evidence of a repeatable distribution motion (consistent first-comment
  sources, tagging discipline, recognizable series)

A company page without human amplification is a billboard on a side street:
LinkedIn's distribution favors people over pages, and the rubric weights
accordingly.

## 4. Inbound Infrastructure

Score out of 10 using:

- website clarity (named ICP, named enemy, visible method)
- resource/lead magnet presence
- booking or demo CTA presence (website `booking_links`)
- case-study depth (named customers, numbers, before/after)
- opt-in / nurture evidence
- offer page quality

If no website was found, score from the page alone, cap at 5, and lower
confidence.

## 5. Social Proof

Score out of 10 using:

- customer logos and named case studies
- quantified outcomes
- testimonials (text, video, or screenshot)
- follower mass relative to engagement (10k followers with 3 reactions/post
  is negative proof)
- third-party validation (reviews, awards, analyst mentions — only as
  supporting evidence, never the lead)
- founder/operator credibility visible from the page

## Authority Score

Compute as weighted sum of the five dimension scores.

Recommended starting weights:

- page_optimization: 0.22
- content_presence: 0.22
- amplification_systems: 0.18
- inbound_infrastructure: 0.18
- social_proof: 0.20

Convert the weighted 10-point composite to a 100-point score.

Each dimension also carries:

- `confidence` (0.0–1.0): how much evidence backed the score. Thin or missing
  evidence means low confidence, stated plainly in the dimension evidence list.
- `evidence`: short concrete observations (quote or describe the actual
  artifact), never generic statements.
- `subscores`: one entry per criterion above, scored 0–10.

## Findings Tags

### `whats_working`

- `credibility_stack`
- `offer_clarity`
- `category_positioning`
- `proof_marker`
- `distribution_asset`
- `community_asset`
- `differentiated_narrative`
- `funnel_readiness`

### `revenue_leaks`

- `generic_content`
- `weak_founder_voice`
- `missing_pov`
- `invisible_social_proof`
- `poor_cta_design`
- `weak_featured_section`
- `profile_feed_mismatch`
- `content_strategy_gap`
- `proof_distribution_gap`

## Page Rewrite Constraints

### Tagline styles

- `A`: outcome
- `B`: authority
- `C`: hybrid

### About/overview structure

1. the buyer's painful present state
2. why current approaches fail
3. who we are (operator identity, not corporate boilerplate)
4. the method, named
5. proof (numbers, named customers where permitted)
6. what working with us looks like
7. CTA
8. disqualifier (who we're NOT for)

## Post Review Checks

Each generated row should be reviewed for:

- unsupported metrics
- placeholders
- vague CTA
- ungrounded proof claims
- weak practitioner grounding (reads like a brand megaphone)
- product capability overclaims
- audience-callout hooks ("If you're a CRO…") — banned per the text rules

A row that fails any check gets `review_status: "needs_review"` (or
`"needs_revision"` when the fix is known) and `post_ready: false`, with the
problem named in `items_to_verify` or `to_fix`.
