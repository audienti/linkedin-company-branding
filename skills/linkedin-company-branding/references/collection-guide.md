# LinkedIn Company Page Collection Guide

How to collect company-page and website evidence through the user's own
logged-in browser. No third-party scraping API (Harvest, Unipile, etc.) is
used or needed.

## Browser tooling

Use whichever browser automation is connected in this session, in order of
preference:

1. **Claude in Chrome** (`navigate`, `javascript_tool`, `get_page_text`, `read_page`)
2. **chrome-devtools MCP** (`new_page`/`navigate_page`, `evaluate_script`, `take_snapshot`)
3. **Playwright MCP or similar** — anything that can navigate, scroll, and
   evaluate JavaScript in the page works.

If no browser automation is available, stop and tell the user what to
connect. Do not fall back to fetching LinkedIn over HTTP — logged-out fetches
get walled.

### Running the extraction scripts

Each extractor in `scripts/` is a single **arrow function expression** —
`() => { ... }` — that returns a JSON string.

- **chrome-devtools MCP**: pass the file contents as the `function` argument
  of `evaluate_script`, unmodified.
- **Claude in Chrome / raw JS eval tools**: wrap the file contents in an
  invocation: `(<file contents>)()` and evaluate that expression.

### Tool limits (learned from live runs)

- **Keep each JS evaluation under ~30 seconds.** Browser tools time out and
  long scroll loops can wedge the renderer. Do 3–4 scroll steps per call,
  return, call again. Install heavy logic once on `window` and keep
  subsequent calls tiny.
- **Tool results truncate** (~1.5KB in Claude in Chrome). Export collected
  data in chunks (2–4 items per call).
- **Data-loss filters can block exports.** The extractors strip query strings
  from captured links; do the same in ad-hoc export expressions.
- **Promises are awaited** (async IIFE as the final expression works); the
  bare `await` keyword at the top level may not.

### Session and view check

Navigate to `https://www.linkedin.com/feed/` and confirm the user is logged
in. **Admin trap**: if the user administers this company page, LinkedIn may
route them to the admin view, whose DOM differs completely. Force the member
view with `https://www.linkedin.com/company/<slug>/?viewAsMember=true` — and
note in `collection_notes` which view was captured.

## Conduct rules

- Read-only. Never follow, react, comment, post, or edit the page. Navigation
  and scrolling only.
- Human pacing: 1–2 seconds between scrolls and navigations; stop after ~30
  scroll rounds per page and record truncation.
- Everything collected stays in local files in the output directory.
- Stop immediately on any checkpoint/captcha interstitial.

## Step 1: Company page top card

Navigate to `https://www.linkedin.com/company/<slug>/` (member view). Run
`scripts/extract_company.js` — it returns name, tagline, follower count,
industry line, CTA button label, logo/banner URLs, plus a `warnings` array.
For each warned field, read the page text and fill the gap manually.

LinkedIn is mid-DOM-migration: if the script returns `{"new_dom": true}`,
extract from page text (`get_page_text` gives the full top card readably).

## Step 2: The About tab

Navigate to `https://www.linkedin.com/company/<slug>/about/` and run the same
script — on the about page it returns the `about` object: overview text,
website, industry, company size ("51–200 employees"), headquarters,
founded, specialties. The about page renders as clean definition pairs in
page text, so the manual fallback is cheap.

Also capture from the top card area: "X employees on LinkedIn" (the
associated-members count) — useful for amplification scoring.

## Step 3: Page posts

Navigate to `https://www.linkedin.com/company/<slug>/posts/`. The posts feed
uses the same legacy feed DOM as personal activity pages
(`feed-shared-update-v2[data-urn]`), so `scripts/extract_activity.js` works
unchanged — same scroll loop, same `window.__lipbActivityCache` accumulation,
same snowflake-timestamp decoding.

Loop: run extractor → scroll 600px → dwell 1.5s → repeat, in ≤4-step calls,
until the analysis window is covered, `new_count` is 0 twice, or the cap.

Classification notes for company feeds:

- `kind: "post"` = the page's own posts. `kind: "repost"` = the page
  resharing (often an employee's post — capture `author_name`; this is
  amplification evidence, keep it).
- Posts where `author_name` is a person, surfaced via the page reshare, are
  **employee-advocacy signals** — record them; they feed the
  amplification_systems score.

## Step 4: Amplification sample (optional but valuable)

If the user names 1–3 executives/founders, open each profile briefly and note
from page text: do they post about the company's topics? Recent cadence?
This is a skim for the amplification score, not a full personal review (run
the linkedin-personal-branding skill for that). Record what was checked in
`collection_notes`.

## Step 5: Website evidence

Fetch the company website (from the About tab) — homepage plus, when linked:
one product/offer page, one case-study/customers page, one resources page.
Capture into `evidence.website`:

- `url`, `markdown_excerpt` (readable text, first ~6,000 chars of the
  homepage), `links` (up to 40 `{url, label}`)
- `booking_links`: URL/label matching `book|demo|trial|call|consult|contact|schedule|calendly|pricing` (max 6)
- `resource_links`: matching `guide|template|checklist|audit|framework|resource|newsletter|ebook|playbook|report|benchmark|webinar|pdf|tool` (max 8)
- `case_study_links`: matching `case|customer|story|results` (max 8)
- `proof_snippets`: lines matching `\b(\d+[%x+]|clients?|customers?|case study|results?|revenue|pipeline|ROI|saved|reduced|increased)\b` (max 10)

## Step 6: Assemble evidence.json

Write one file matching `assets/example-evidence.json`: `collected_at`,
`analysis_window_days`, `company_url`, `company_slug`, `page` (steps 1–2),
`posts` (step 3), `amplification` (step 4 notes), `website` (step 5),
`target_icp`, `offer` (confirmed in Step 0), `campaign_context` (user notes,
or null), `third_party_signals` (user-provided links/notes, or []),
`collection_notes` (view used, method, truncation, manual fields).

## Fallbacks

- **Extractor returns junk**: DOM drift — extract from page text, note
  `"method": "manual"`.
- **Page has no posts**: proceed — metrics will be zeros, the review says so
  honestly, and the plan becomes the page's restart plan.
- **No website**: inbound_infrastructure scores from the page alone, capped
  per the rubric.
- **Private/inaccessible page**: report it; never work around access.
