# Format Specifications

Seven native LinkedIn formats — the variety is deliberate ("avoid text-only
fatigue"). Each has its own brief structure inside the row's `asset_brief`
and its own writing rules. Unused fields for a format are `null` / `[]` —
never omitted.

## text_post

`post_content` IS the publishable post. `asset_brief` carries only
`support_asset_guidance` (optional note on a supporting image, or null).
`estimated_output_posts: 1`.

House style (checked in review): active voice; short paragraphs with blank
lines; vary rhythm; no hashtags, markdown, em dashes, or semicolons; no URL
in the body (sources → first comment); never open by labeling the audience
("If you're a…"); exactly one closing move matching `cta_type`; 500–3,000
characters (sweet spot 900–1,800).

## carousel

A native document post. `post_content` is the publishable caption (it must
stand alone — most viewers never open the document). `asset_brief`:

- `carousel_type`: `checklist` | `framework_walkthrough` |
  `before_after_teardown` | `data_story` | `step_by_step` |
  `myth_vs_reality`
- `slide_outline`: 5–8 slides, each `{position, heading, body,
  visual_direction}` — heading ≤10 words readable at thumbnail size; body
  ≤45 words; per-slide visual direction a designer or generator can follow
- `visual_direction` (brief level): overall design direction
- `source_materials_needed`: what production needs from the company

Slide 1 = the hook restated visually; final slide = recap + the single CTA.
`estimated_output_posts: 1`.

## poll

Engagement-native discussion starter. `post_content` is the short setup copy
above the poll (2–4 sentences framing why the question matters — substance,
not bait). `asset_brief`:

- `poll_question`: the question as it appears in the poll widget (≤140 chars)
- `poll_options`: 2–4 options, each ≤30 chars, mutually exclusive, with one
  option that sparks disagreement
- `follow_up_comment`: the first comment the page posts — the operator's own
  answer with the reasoning, dropped after early votes arrive

The poll's job is the comment section, not the vote count. `cta_type:
comment_prompt`. `estimated_output_posts: 1`.

## newsletter_article

Long-form authority — LinkedIn newsletter/article. Used for the four
flagship drops. `post_content` is the announcement post that accompanies the
article. `asset_brief`:

- `article_title`: the newsletter headline
- `article_outline`: 4–8 H2-level sections, each `{heading, summary}` — the
  article body is generated from the flagship artifact file, so the outline
  maps its sections
- `attached_artifact_slug`: the flagship this article publishes (must exist
  in `flagship_artifacts`)

`estimated_output_posts: 1` (article + announcement count as one row).

## video

Short-form native video built from a recording session with real people —
the humanizing engine. `post_content` is the draft caption for the clip.
`asset_brief`:

- `recording_theme`: what this session captures (a spotlight, a
  behind-the-scenes, a milestone moment, a build story)
- `target_outcome`: what the viewer should feel or believe
- `featured_people`: who's on camera (named, with role)
- `interview_questions`: **exactly 5**, ordered to build — opener that can't
  be answered generically, two that pull lived specifics, one pressure
  question, one closer
- `repurposing_plan`: `{primary_video_post, derivative_post_angles
  (exactly 2), carousel_extraction_angle}`
- `estimated_output_posts`: **≥3**

Rows of this format always carry at least one `action_items` entry (the
recording task). 30–90 seconds per clip; captions burned in.

## live_event

A LinkedIn Live or Event. `post_content` is the event announcement post.
`asset_brief`:

- `event_title` and `event_format` (`live_audio` | `live_video` | `webinar`)
- `event_premise`: the one-sentence reason to attend — "tease live wisdom,"
  not a webinar pitch
- `proposed_timing`: when in the campaign it runs (e.g., "end of week 4")
- `host_and_guests`: named people
- `promo_plan`: 2–3 one-line promo touches in the surrounding days (these
  ride existing rows, not new ones)
- `event_outline`: 3–5 segments

Event-tied rows are commonly `review_status: scheduled` — brief and timing
locked, final copy written closer to the date. `estimated_output_posts: 1`
(the event itself yields repurposing upside, noted in the outline).

## employee_reshare

The weekly amplification slot — how the page borrows human reach.
`post_content` is the **page's reshare comment** (1–3 sentences adding a
point, never "Great post from our team!"). `asset_brief`:

- `operator`: the named human who posts first
- `operator_post_angle`: the brief for THEIR post, in their voice, which
  **@mentions the organization** naturally (the mention is what makes the
  page reshare native)
- `reshare_timing`: when the page reshares (e.g., "2–4 hours after the
  operator's post, once early comments land")

The operator's post follows the text_post house style. `cta_type:
soft_reflection` on the reshare; the operator's post carries its own single
ask. `estimated_output_posts: 2` (operator post + page reshare).

## Format-agnostic rules

- Every row carries `hook` (its sharpest one-line expression) and
  `first_sentence` (the literal opening of `post_content`).
- The three angle fields are the strategic brief: `problem_angle`,
  `quantification_angle` (may be "none yet" before day 27), `urgency_angle`
  (may be "none yet" before day 39).
- No invented proof, customers, or reception claims in any format. Composite
  examples are labeled composite. Real-customer claims require evidence or
  `proof_required` + `needs_review`.
