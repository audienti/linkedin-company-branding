#!/usr/bin/env python3
"""Validate blueprint.json structure and campaign quality rules.

Usage:
    python3 validate_blueprint.py <blueprint.json | output-dir>

Exit 0 when there are no errors (warnings allowed), 1 otherwise.

The 60-day plan is grid-deterministic: weekly 3-2-1(+1) content mix, fixed
day-of-week formats and publishers, fixed awareness ladder, fixed flagship
wave slots. This validator enforces the grid, the per-format briefs, and the
quality rules. When given the output DIRECTORY (recommended), also verifies
that each flagship artifact's file exists under it.
"""

import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

DIMENSION_KEYS = ["page_optimization", "content_presence", "amplification_systems", "inbound_infrastructure", "social_proof"]
DIMENSION_WEIGHTS = {"page_optimization": 0.22, "content_presence": 0.22, "amplification_systems": 0.18, "inbound_infrastructure": 0.18, "social_proof": 0.20}
ARCHETYPES = ["tactical_blueprint", "contrarian_pov", "results_case_study", "diagnostic_framework", "resource_guide", "audience_activation", "founder_story", "feature_announcement", "community_milestone"]
RECOMMENDED_ARCHETYPE_MIX = {
    "founder_story": 12, "contrarian_pov": 8, "community_milestone": 8,
    "diagnostic_framework": 7, "audience_activation": 7, "results_case_study": 7,
    "tactical_blueprint": 5, "resource_guide": 4, "feature_announcement": 2,
}
PRIMARY_GOALS = ["awareness", "category_education", "authority", "proof", "engagement", "lead_gen", "product_education", "conversion"]
CTA_TYPES = ["comment_keyword", "comment_prompt", "dm_me", "visit_link", "follow_for_more", "repost", "soft_reflection"]
CATEGORIES = ["educational", "humanizing", "promotional", "amplification"]
FORMATS = ["text_post", "carousel", "poll", "newsletter_article", "video", "live_event", "employee_reshare"]
PUBLISHERS = ["company_page", "operator"]
WAVE_ROLES = ["agitation", "tactical", "contrarian", "drop", "proof", "activation", "recap", "none"]
ARTIFACT_TYPES = ["Guide", "Template", "Checklist", "Calculator", "Audit", "Framework", "Teardown", "Worksheet", "Playbook", "Benchmark", "Swipe File"]
PHASE_NAMES = {1: "reposition", 2: "prove", 3: "productize", 4: "activate"}
EVENT_FORMATS = ["live_audio", "live_video", "webinar"]
AWARENESS_STAGES = ["problem_unaware", "problem_aware", "problem_quantified", "why_now", "solution_aware", "product_aware"]
STAGE_BY_DAY = (["problem_unaware"] * 12 + ["problem_aware"] * 14 + ["problem_quantified"] * 12 + ["why_now"] * 10 + ["solution_aware"] * 6 + ["product_aware"] * 6)
SOURCE_MODES = ["original_insight", "proof_case", "offer_education", "third_party_reaction", "third_party_synthesis"]
CAMPAIGN_PHASES = {1: "reposition", 2: "reposition", 3: "prove", 4: "prove", 5: "productize", 6: "productize"}
REVIEW_STATUSES = ["ready", "needs_review", "needs_revision", "scheduled"]
TAGLINE_STYLE_BY_LABEL = {"A": "outcome", "B": "authority", "C": "hybrid"}
WHATS_WORKING_TAGS = ["credibility_stack", "offer_clarity", "category_positioning", "proof_marker", "distribution_asset", "community_asset", "differentiated_narrative", "funnel_readiness"]
REVENUE_LEAK_TAGS = ["generic_content", "weak_founder_voice", "missing_pov", "invisible_social_proof", "poor_cta_design", "weak_featured_section", "profile_feed_mismatch", "content_strategy_gap", "proof_distribution_gap"]
PLACEHOLDER_RE = re.compile(r"\[(insert|your|add|company name|client name|placeholder)[^\]]*\]|\bTODO\b|\bTBD\b|lorem ipsum|\bXXX\b", re.IGNORECASE)
AUDIENCE_CALLOUT_RE = re.compile(r"^(if you'?re|for [a-z]+s\b|attention\b|dear\b|calling all\b)", re.IGNORECASE)

# The deterministic weekly grid (weeks 1-8). dow -> (category, format(s) by week, publisher).
POLL_WEEKS = {1, 2, 3, 5, 6, 7}
def grid_expectation(day):
    """Return (category, format, publisher, wave_role) for days 1-56."""
    week = math.ceil(day / 7)
    dow = (day - 1) % 7 + 1
    odd = week % 2 == 1
    if dow == 1:
        return ("educational", "text_post", "company_page", "agitation" if odd else "none")
    if dow == 2:
        return ("educational", "carousel" if odd else "newsletter_article", "company_page", "tactical" if odd else "drop")
    if dow == 3:
        return ("humanizing", "text_post", "operator", "contrarian" if odd else "none")
    if dow == 4:
        return ("educational", "poll" if week in POLL_WEEKS else "carousel", "company_page", "none" if odd else "activation")
    if dow == 5:
        return ("humanizing", "video", "company_page", "none")
    if dow == 6:
        return ("promotional", "carousel" if week in POLL_WEEKS else "live_event", "company_page", "none" if odd else "proof")
    return ("amplification", "employee_reshare", "operator", "none")

OFFER_WEEK_GRID = {
    57: ("promotional", "text_post", "company_page"),
    58: ("educational", "carousel", "company_page"),
    59: ("educational", "text_post", "company_page"),
    60: ("promotional", "text_post", "company_page"),
}
FLAGSHIP_DROP_DAYS = {1: 9, 2: 23, 3: 37, 4: 51}

CONTENT_ROW_REQUIRED = [
    "day_number", "week_number", "title", "content_category", "format", "publisher", "archetype",
    "buyer_awareness_stage", "campaign_phase", "source_mode", "primary_goal", "target_persona",
    "problem_angle", "quantification_angle", "urgency_angle", "hook", "post_content", "first_sentence",
    "cta_type", "content_offer", "linked_source_refs", "estimated_output_posts", "asset_brief",
    "flagship_phase", "wave_role", "proof_required", "review_status", "post_ready",
    "items_to_verify", "to_fix", "action_items", "finalized_content",
]

errors = []
warnings = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def is_num(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def filled(value):
    return isinstance(value, str) and value.strip() != ""


def squish(text):
    return re.sub(r"\s+", " ", str(text or "")).strip().lower()


def empty_or_none(value):
    return value is None or value == [] or value == ""


def check_offer(offer):
    if not isinstance(offer, dict):
        return err("offer: missing or not an object")
    for key in ("name", "primary_url", "cta_keyword", "description"):
        if not filled(offer.get(key)):
            err(f"offer.{key}: required")


def check_scores(scores):
    if not isinstance(scores, dict):
        return err("scores: missing or not an object")
    total = scores.get("authority_score")
    if "authority_score" not in scores or (total is not None and not (is_num(total) and 0 <= total <= 100)):
        err("scores.authority_score: use 0-100 or null for incomplete coverage")
    if not filled(scores.get("summary")):
        err("scores.summary: required")
    dims = scores.get("dimensions") or []
    keys = [d.get("key") for d in dims if isinstance(d, dict)]
    if sorted(keys) != sorted(DIMENSION_KEYS):
        err(f"scores.dimensions: need exactly the 5 keys {DIMENSION_KEYS}, got {keys}")
        return
    weighted = 0.0
    for dim in dims:
        key = dim.get("key")
        if "score" in dim and dim["score"] is None:
            if total is not None or dim.get("confidence") != 0 or not dim.get("evidence") or dim.get("subscores") != []:
                err(f"scores.dimensions[{key}]: an unassessed dimension needs a coverage reason, zero confidence, empty subscores and null composite")
            continue
        if not (is_num(dim.get("score")) and 0 <= dim["score"] <= 10):
            err(f"scores.dimensions[{key}].score: must be 0-10")
            continue
        if not (is_num(dim.get("confidence")) and 0 <= dim["confidence"] <= 1):
            err(f"scores.dimensions[{key}].confidence: must be 0-1")
        if not (isinstance(dim.get("evidence"), list) and dim["evidence"]):
            err(f"scores.dimensions[{key}].evidence: non-empty list required")
        subs = dim.get("subscores")
        if not (isinstance(subs, list) and subs):
            err(f"scores.dimensions[{key}].subscores: non-empty list required")
        weighted += dim["score"] * DIMENSION_WEIGHTS[key]
    if total is None and all(dim.get("score") is not None for dim in dims):
        err("scores.authority_score: compute the weighted score when all dimensions are assessed")
    expected = weighted * 10
    if is_num(scores.get("authority_score")) and abs(scores["authority_score"] - expected) > 5:
        warn(f"scores.authority_score {scores['authority_score']} differs from weighted composite {expected:.1f} by more than 5")


def check_findings(findings, allow_empty=False):
    if not isinstance(findings, dict):
        return err("findings: missing or not an object")
    for group, known in (("whats_working", WHATS_WORKING_TAGS), ("revenue_leaks", REVENUE_LEAK_TAGS)):
        items = findings.get(group)
        if not isinstance(items, list) or (not items and not allow_empty):
            err(f"findings.{group}: non-empty list required")
            continue
        for item in items:
            if not (isinstance(item, dict) and filled(item.get("tag")) and filled(item.get("title")) and filled(item.get("description"))):
                err(f"findings.{group}: each item needs tag, title, description")
                break
            if item["tag"] not in known:
                warn(f"findings.{group}: unknown tag '{item['tag']}'")
    if not filled(findings.get("bottom_line")):
        err("findings.bottom_line: required")


def check_strategy(strategy):
    if not isinstance(strategy, dict):
        return err("strategy: missing or not an object")
    for key in ("buyer_persona", "strategic_gap", "strategic_opportunity", "fit_assessment", "campaign_thesis", "audience_angle"):
        if not filled(strategy.get(key)):
            err(f"strategy.{key}: required")
    if not (is_num(strategy.get("fit_score")) and 0 <= strategy["fit_score"] <= 100):
        err("strategy.fit_score: must be a number 0-100")
    pillars = strategy.get("content_pillars")
    if not (isinstance(pillars, list) and 3 <= len(pillars) <= 5):
        err(f"strategy.content_pillars: 3-5 pillar objects required, got {len(pillars) if isinstance(pillars, list) else 'none'}")
    else:
        for p in pillars:
            if not isinstance(p, dict):
                err("strategy.content_pillars: each pillar must be an object")
                break
            for key in ("name", "definition", "icp_pain"):
                if not filled(p.get(key)):
                    err(f"strategy.content_pillars[{p.get('name', '?')}].{key}: required — pillars must be concretely defined")
            topics = p.get("example_topics")
            if not (isinstance(topics, list) and len(topics) >= 3 and all(filled(t) for t in topics)):
                err(f"strategy.content_pillars[{p.get('name', '?')}]: at least 3 example_topics required")
            if p.get("category_affinity") not in ("educational", "humanizing", "promotional", "mixed"):
                err(f"strategy.content_pillars[{p.get('name', '?')}]: category_affinity must be educational/humanizing/promotional/mixed")
    if not isinstance(strategy.get("publishing_notes"), list):
        err("strategy.publishing_notes: list required")
    if not (isinstance(strategy.get("next_steps"), list) and strategy["next_steps"]):
        err("strategy.next_steps: non-empty list required")


def check_page_rewrite(rewrite):
    if not isinstance(rewrite, dict):
        return err("page_rewrite: missing or not an object")
    taglines = rewrite.get("taglines") or []
    if len(taglines) != 3:
        err(f"page_rewrite.taglines: exactly 3 required, got {len(taglines)}")
    else:
        labels = sorted(t.get("label") for t in taglines if isinstance(t, dict))
        if labels != ["A", "B", "C"]:
            err(f"page_rewrite.taglines: labels must be A, B, C — got {labels}")
        for t in taglines:
            expected = TAGLINE_STYLE_BY_LABEL.get(t.get("label"))
            if expected and t.get("style") != expected:
                err(f"page_rewrite.taglines[{t.get('label')}]: style must be '{expected}'")
            if not filled(t.get("text")):
                err(f"page_rewrite.taglines[{t.get('label')}]: text required")
    if rewrite.get("recommended_style") not in ("A", "B", "C"):
        err("page_rewrite.recommended_style: must be A, B, or C")
    for key in ("recommended_tagline", "recommended_reason", "recommended_about", "page_analysis", "page_rewrite"):
        if not filled(rewrite.get(key)):
            err(f"page_rewrite.{key}: required")
    guide = rewrite.get("voice_style_guide")
    if not isinstance(guide, dict):
        err("page_rewrite.voice_style_guide: required object")
    else:
        for key in ("structure_habits", "cta_habits", "proof_usage", "avoid", "operator_registers"):
            if not isinstance(guide.get(key), list):
                err(f"page_rewrite.voice_style_guide.{key}: list required")
    if not isinstance(rewrite.get("improvement_suggestions"), list):
        err("page_rewrite.improvement_suggestions: list required")


def check_flagships(artifacts, out_dir):
    if not isinstance(artifacts, list) or len(artifacts) != 4:
        return err(f"flagship_artifacts: exactly 4 required (one per phase), got {len(artifacts) if isinstance(artifacts, list) else 'none'}")
    phases = sorted(a.get("phase") for a in artifacts if isinstance(a, dict))
    if phases != [1, 2, 3, 4]:
        err(f"flagship_artifacts: phases must be exactly 1..4 — got {phases}")
    keywords = Counter()
    for a in artifacts:
        phase = a.get("phase")
        tag = f"flagship_artifacts[phase {phase}]"
        if a.get("phase_name") != PHASE_NAMES.get(phase):
            err(f"{tag}: phase_name must be '{PHASE_NAMES.get(phase)}'")
        if a.get("artifact_type") not in ARTIFACT_TYPES:
            err(f"{tag}: artifact_type must be one of {ARTIFACT_TYPES}")
        for key in ("slug", "title", "file", "summary", "offer_bridge", "cta_keyword"):
            if not filled(a.get(key)):
                err(f"{tag}.{key}: required")
        if is_num(phase) and a.get("drop_day") != FLAGSHIP_DROP_DAYS.get(phase):
            err(f"{tag}: drop_day must be {FLAGSHIP_DROP_DAYS.get(phase)} (the phase's second Tuesday)")
        if filled(a.get("cta_keyword")):
            keywords[a["cta_keyword"].upper()] += 1
        if out_dir is not None and filled(a.get("file")):
            if not (out_dir / a["file"]).exists():
                err(f"{tag}: artifact file does not exist: {a['file']} (flagships must be GENERATED, not described)")
    for kw, count in keywords.items():
        if count > 1:
            err(f"flagship_artifacts: cta_keyword '{kw}' reused across {count} flagships")


def check_activity_review(review):
    if not isinstance(review, dict):
        return err("activity_review: missing or not an object")
    pc = review.get("post_classification")
    if not isinstance(pc, dict):
        err("activity_review.post_classification: required object")
    else:
        for key, known in (
            ("archetype_distribution", ARCHETYPES),
            ("category_distribution", CATEGORIES + ["other"]),
            ("cta_distribution", CTA_TYPES),
        ):
            dist = pc.get(key)
            if not isinstance(dist, list):
                err(f"activity_review.post_classification.{key}: list required")
                continue
            for entry in dist:
                if entry.get("label") not in known:
                    warn(f"activity_review.post_classification.{key}: label '{entry.get('label')}' not in taxonomy")
    for key in ("themes", "tone_patterns", "hook_patterns", "proof_patterns", "amplification_observations", "posting_guidance"):
        if not isinstance(review.get(key), list):
            err(f"activity_review.{key}: list required")
    if not filled(review.get("whats_working_summary")):
        err("activity_review.whats_working_summary: required")


def check_asset_brief(row, tag, flagship_slugs, operator_names):
    fmt = row.get("format")
    brief = row.get("asset_brief")
    if not isinstance(brief, dict):
        return err(f"{tag}: asset_brief object required")
    eop = row.get("estimated_output_posts")

    carousel_fields = ["carousel_type", "visual_direction"]
    poll_fields = ["poll_question", "follow_up_comment"]
    article_fields = ["article_title", "attached_artifact_slug"]
    video_fields = ["recording_theme", "target_outcome"]
    event_fields = ["event_title", "event_format", "event_premise", "proposed_timing"]
    reshare_fields = ["operator", "operator_post_angle", "reshare_timing"]

    def assert_unused(field_names, list_names):
        for f in field_names:
            if not empty_or_none(brief.get(f)):
                err(f"{tag}: {fmt} asset_brief.{f} must be null")
        for f in list_names:
            if not empty_or_none(brief.get(f)):
                err(f"{tag}: {fmt} asset_brief.{f} must be empty")

    if fmt == "text_post":
        if eop != 1:
            err(f"{tag}: text_post estimated_output_posts must be 1")
        assert_unused(carousel_fields + poll_fields + article_fields + video_fields + event_fields + reshare_fields,
                      ["slide_outline", "poll_options", "article_outline", "featured_people", "interview_questions", "host_and_guests", "promo_plan", "event_outline"])
        if not empty_or_none(brief.get("repurposing_plan")):
            err(f"{tag}: text_post asset_brief.repurposing_plan must be null")
    elif fmt == "carousel":
        if eop != 1:
            err(f"{tag}: carousel estimated_output_posts must be 1")
        if not filled(brief.get("carousel_type")):
            err(f"{tag}: carousel asset_brief.carousel_type required")
        if not filled(brief.get("visual_direction")):
            err(f"{tag}: carousel asset_brief.visual_direction required")
        slides = brief.get("slide_outline")
        if not (isinstance(slides, list) and 5 <= len(slides) <= 8):
            err(f"{tag}: carousel slide_outline must have 5-8 slides")
        else:
            for i, slide in enumerate(slides):
                if not isinstance(slide, dict) or slide.get("position") != i + 1:
                    err(f"{tag}: slide {i + 1} position must be sequential from 1")
                    break
                for key in ("heading", "body", "visual_direction"):
                    if not filled(slide.get(key)):
                        err(f"{tag}: slide {i + 1}.{key} required")
        assert_unused(poll_fields + article_fields + video_fields + event_fields + reshare_fields,
                      ["poll_options", "article_outline", "featured_people", "interview_questions", "host_and_guests", "promo_plan", "event_outline"])
    elif fmt == "poll":
        if eop != 1:
            err(f"{tag}: poll estimated_output_posts must be 1")
        pq = brief.get("poll_question")
        if not filled(pq):
            err(f"{tag}: poll asset_brief.poll_question required")
        elif len(pq) > 140:
            err(f"{tag}: poll_question over 140 chars ({len(pq)})")
        opts = brief.get("poll_options")
        if not (isinstance(opts, list) and 2 <= len(opts) <= 4 and all(filled(o) for o in opts)):
            err(f"{tag}: poll_options must be 2-4 non-empty options")
        elif any(len(o) > 30 for o in opts):
            err(f"{tag}: poll options must be ≤30 chars each")
        if not filled(brief.get("follow_up_comment")):
            err(f"{tag}: poll asset_brief.follow_up_comment required")
        assert_unused(carousel_fields + article_fields + video_fields + event_fields + reshare_fields,
                      ["slide_outline", "article_outline", "featured_people", "interview_questions", "host_and_guests", "promo_plan", "event_outline"])
    elif fmt == "newsletter_article":
        if eop != 1:
            err(f"{tag}: newsletter_article estimated_output_posts must be 1")
        if not filled(brief.get("article_title")):
            err(f"{tag}: newsletter asset_brief.article_title required")
        outline = brief.get("article_outline")
        if not (isinstance(outline, list) and 4 <= len(outline) <= 8 and all(isinstance(s, dict) and filled(s.get("heading")) and filled(s.get("summary")) for s in outline)):
            err(f"{tag}: newsletter article_outline must be 4-8 sections with heading + summary")
        if brief.get("attached_artifact_slug") not in flagship_slugs:
            err(f"{tag}: newsletter attached_artifact_slug must reference a flagship")
        assert_unused(carousel_fields + poll_fields + video_fields + event_fields + reshare_fields,
                      ["slide_outline", "poll_options", "featured_people", "interview_questions", "host_and_guests", "promo_plan", "event_outline"])
    elif fmt == "video":
        if not (is_num(eop) and eop >= 3):
            err(f"{tag}: video estimated_output_posts must be ≥3")
        for key in video_fields:
            if not filled(brief.get(key)):
                err(f"{tag}: video asset_brief.{key} required")
        people = brief.get("featured_people")
        if not (isinstance(people, list) and people and all(filled(p) for p in people)):
            err(f"{tag}: video featured_people must name at least one real person")
        questions = brief.get("interview_questions")
        if not (isinstance(questions, list) and len(questions) == 5 and all(filled(q) for q in questions)):
            err(f"{tag}: video interview_questions must be exactly 5")
        rp = brief.get("repurposing_plan")
        if not isinstance(rp, dict):
            err(f"{tag}: video repurposing_plan required")
        else:
            if not filled(rp.get("primary_video_post")):
                err(f"{tag}: repurposing_plan.primary_video_post required")
            angles = rp.get("derivative_post_angles")
            if not (isinstance(angles, list) and len(angles) == 2 and all(filled(a) for a in angles)):
                err(f"{tag}: repurposing_plan.derivative_post_angles must be exactly 2")
            if not filled(rp.get("carousel_extraction_angle")):
                err(f"{tag}: repurposing_plan.carousel_extraction_angle required")
        if not (isinstance(row.get("action_items"), list) and row["action_items"]):
            err(f"{tag}: video rows need at least one action_item (the recording task)")
        assert_unused(carousel_fields + poll_fields + article_fields + event_fields + reshare_fields,
                      ["slide_outline", "poll_options", "article_outline", "host_and_guests", "promo_plan", "event_outline"])
    elif fmt == "live_event":
        for key in event_fields:
            if not filled(brief.get(key)):
                err(f"{tag}: live_event asset_brief.{key} required")
        if brief.get("event_format") not in EVENT_FORMATS:
            err(f"{tag}: event_format must be one of {EVENT_FORMATS}")
        hosts = brief.get("host_and_guests")
        if not (isinstance(hosts, list) and hosts and all(filled(h) for h in hosts)):
            err(f"{tag}: live_event host_and_guests must name at least one person")
        outline = brief.get("event_outline")
        if not (isinstance(outline, list) and 3 <= len(outline) <= 5):
            err(f"{tag}: live_event event_outline must have 3-5 segments")
        promo = brief.get("promo_plan")
        if not (isinstance(promo, list) and 2 <= len(promo) <= 3):
            err(f"{tag}: live_event promo_plan must have 2-3 touches")
        assert_unused(carousel_fields + poll_fields + article_fields + video_fields + reshare_fields,
                      ["slide_outline", "poll_options", "article_outline", "featured_people", "interview_questions"])
    elif fmt == "employee_reshare":
        if eop != 2:
            err(f"{tag}: employee_reshare estimated_output_posts must be 2 (operator post + page reshare)")
        for key in reshare_fields:
            if not filled(brief.get(key)):
                err(f"{tag}: employee_reshare asset_brief.{key} required")
        if operator_names and filled(brief.get("operator")) and brief["operator"] not in operator_names:
            err(f"{tag}: employee_reshare operator '{brief['operator']}' not in meta.operators")
        angle = str(brief.get("operator_post_angle") or "")
        if angle and "@" not in angle and "mention" not in angle.lower():
            warn(f"{tag}: operator_post_angle should specify the @mention of the organization")
        assert_unused(carousel_fields + poll_fields + article_fields + video_fields + event_fields,
                      ["slide_outline", "poll_options", "article_outline", "featured_people", "interview_questions", "host_and_guests", "promo_plan", "event_outline"])


def check_text_style(row, tag):
    if row.get("format") not in ("text_post", "employee_reshare"):
        return
    content = str(row.get("post_content") or "")
    if row.get("format") == "text_post" and not 500 <= len(content) <= 3000:
        warn(f"{tag}: text_post length {len(content)} chars (house range 500-3000)")
    if "—" in content:
        warn(f"{tag}: em dash (house style bans them)")
    if ";" in content:
        warn(f"{tag}: semicolon (house style bans them)")
    if re.search(r"(^|\s)#\w", content):
        warn(f"{tag}: hashtag (house style bans them)")
    if re.search(r"https?://", content):
        warn(f"{tag}: URL in body (links go in the first comment)")
    if AUDIENCE_CALLOUT_RE.search(str(row.get("first_sentence") or "")):
        warn(f"{tag}: audience-callout hook (banned opener)")


def check_content_plan(plan, flagships, operators):
    if not isinstance(plan, list) or len(plan) != 60:
        return err(f"content_plan: exactly 60 rows required, got {len(plan) if isinstance(plan, list) else 'none'}")

    days = [row.get("day_number") for row in plan]
    if sorted(days) != list(range(1, 61)):
        err("content_plan: day_number must be exactly 1..60, each once")

    plan = sorted(plan, key=lambda r: (r.get("day_number") or 0))
    flagship_slugs = {a.get("slug") for a in (flagships or []) if isinstance(a, dict)}
    drop_day_to_slug = {a.get("drop_day"): a.get("slug") for a in (flagships or []) if isinstance(a, dict)}
    operator_names = {o.get("name") for o in (operators or []) if isinstance(o, dict)}
    hooks = Counter()

    for row in plan:
        day = row.get("day_number")
        tag = f"content_plan[day {day}]"
        for key in CONTENT_ROW_REQUIRED:
            if key not in row:
                err(f"{tag}: missing field '{key}'")
        week = math.ceil(day / 7) if is_num(day) else None
        if is_num(row.get("week_number")) and week and row["week_number"] != week:
            err(f"{tag}: week_number must be {week}")
        for field, known in (("archetype", ARCHETYPES), ("primary_goal", PRIMARY_GOALS), ("cta_type", CTA_TYPES),
                             ("content_category", CATEGORIES), ("format", FORMATS), ("publisher", PUBLISHERS),
                             ("wave_role", WAVE_ROLES), ("source_mode", SOURCE_MODES), ("review_status", REVIEW_STATUSES)):
            if row.get(field) not in known:
                err(f"{tag}: invalid {field} '{row.get(field)}'")
        for key in ("title", "post_content", "first_sentence", "hook", "problem_angle"):
            if not filled(row.get(key)):
                err(f"{tag}: {key} required")

        # The deterministic grid.
        if is_num(day) and day <= 56:
            cat, fmt, pub, wave = grid_expectation(day)
            if row.get("content_category") != cat:
                err(f"{tag}: content_category must be '{cat}' (the 3-2-1-1 weekly grid)")
            if row.get("format") != fmt:
                err(f"{tag}: format must be '{fmt}' per the weekly grid")
            if row.get("publisher") != pub:
                err(f"{tag}: publisher must be '{pub}' per the weekly grid")
            if row.get("wave_role") != wave:
                err(f"{tag}: wave_role must be '{wave}' per the fortnight wave slots")
            expected_flagship = math.ceil(week / 2)
            if row.get("flagship_phase") != expected_flagship:
                err(f"{tag}: flagship_phase must be {expected_flagship}")
        elif is_num(day):
            cat, fmt, pub = OFFER_WEEK_GRID[day]
            if row.get("content_category") != cat or row.get("format") != fmt or row.get("publisher") != pub:
                err(f"{tag}: offer week canon is {cat}/{fmt}/{pub}")
            if row.get("wave_role") != "recap":
                err(f"{tag}: offer-week rows use wave_role 'recap'")
            if row.get("flagship_phase") is not None:
                err(f"{tag}: offer-week rows have flagship_phase null")

        # Awareness ladder and campaign phase are deterministic.
        if is_num(day) and 1 <= day <= 60 and row.get("buyer_awareness_stage") != STAGE_BY_DAY[day - 1]:
            err(f"{tag}: buyer_awareness_stage must be '{STAGE_BY_DAY[day - 1]}'")
        expected_phase = CAMPAIGN_PHASES.get(week, "activate")
        if row.get("campaign_phase") != expected_phase:
            err(f"{tag}: campaign_phase must be '{expected_phase}'")

        # Drops publish their flagship.
        if row.get("wave_role") == "drop":
            if row.get("cta_type") not in ("comment_keyword", "visit_link"):
                err(f"{tag}: drop rows must use cta comment_keyword or visit_link")
            slug = drop_day_to_slug.get(day)
            offer = row.get("content_offer") or {}
            if slug and (offer.get("mode") != "artifact" or offer.get("artifact_slug") != slug):
                err(f"{tag}: drop row content_offer must reference flagship '{slug}'")
            brief = row.get("asset_brief") or {}
            if slug and brief.get("attached_artifact_slug") != slug:
                err(f"{tag}: drop newsletter must attach flagship '{slug}'")

        if row.get("cta_type") == "dm_me" and is_num(day) and day < 39:
            err(f"{tag}: dm_me CTA before day 39 — early-ladder rows close soft")

        offer = row.get("content_offer")
        if not isinstance(offer, dict) or offer.get("mode") not in ("none", "artifact"):
            err(f"{tag}: content_offer.mode must be 'none' or 'artifact'")
        elif offer["mode"] == "none" and offer.get("artifact_slug") is not None:
            err(f"{tag}: content_offer mode none requires artifact_slug null")
        elif offer["mode"] == "artifact" and offer.get("artifact_slug") not in flagship_slugs:
            err(f"{tag}: content_offer.artifact_slug not in flagship_artifacts")

        if row.get("source_mode") in ("third_party_reaction", "third_party_synthesis"):
            refs = row.get("linked_source_refs")
            if not (isinstance(refs, list) and refs and all(isinstance(r, dict) and filled(r.get("source_ref")) and filled(r.get("url")) for r in refs)):
                err(f"{tag}: source_mode '{row.get('source_mode')}' requires linked_source_refs")

        # Scheduled rows: promotional/live_event only; brief complete, copy deferred.
        if row.get("review_status") == "scheduled":
            if row.get("content_category") != "promotional" and row.get("format") != "live_event":
                err(f"{tag}: 'scheduled' is for event-tied promotional or live_event rows only")
            if row.get("post_ready") is True:
                err(f"{tag}: scheduled rows cannot be post_ready")
            if not (isinstance(row.get("items_to_verify"), list) and row["items_to_verify"]):
                err(f"{tag}: scheduled rows must state what's awaited in items_to_verify")

        check_asset_brief(row, tag, flagship_slugs, operator_names)
        check_text_style(row, tag)

        if row.get("post_ready") is True and not filled(row.get("finalized_content")):
            err(f"{tag}: post_ready true requires finalized_content")
        content = str(row.get("post_content") or "")
        if PLACEHOLDER_RE.search(content):
            err(f"{tag}: post_content contains a placeholder ({PLACEHOLDER_RE.search(content).group(0)!r})")
        if filled(row.get("first_sentence")) and not squish(content).startswith(squish(row["first_sentence"])[:40]):
            warn(f"{tag}: first_sentence is not the opening of post_content")
        hooks[squish(row.get("hook"))] += 1

    for hook, count in hooks.items():
        if hook and count > 1:
            warn(f"content_plan: hook reused {count} times: \"{hook[:60]}\"")

    # No more than 2 consecutive rows with the same archetype.
    run_value, run_length = None, 0
    for row in plan:
        value = row.get("archetype")
        if value == run_value:
            run_length += 1
            if run_length == 3:
                err(f"content_plan: more than 2 consecutive '{value}' archetypes around day {row.get('day_number')}")
        else:
            run_value, run_length = value, 1

    mix = Counter(row.get("archetype") for row in plan)
    for archetype, target in RECOMMENDED_ARCHETYPE_MIX.items():
        if abs(mix.get(archetype, 0) - target) > 2:
            warn(f"content_plan: {archetype} count {mix.get(archetype, 0)} drifts from recommended {target} by more than 2")

    not_ready = sum(1 for r in plan if r.get("post_ready") is not True and r.get("review_status") != "scheduled")
    if not_ready > 10:
        warn(f"content_plan: {not_ready} of 60 rows are needs_review/needs_revision (scheduled rows excluded)")


def check_review(bp):
    """Check the new report sections in explicit audit and full deliveries."""
    log = bp.get("evidence_log")
    if not isinstance(log, list) or not log or not all(
        isinstance(row, dict) and all(filled(row.get(k)) for k in ("source", "method", "coverage")) for row in log
    ):
        err("evidence_log: record at least one source, collection method and coverage")
    magnets = bp.get("lead_magnets")
    if not isinstance(magnets, list) or len(magnets) != 3 or not all(isinstance(m, dict) for m in magnets):
        err("lead_magnets: three resource concepts required")
    else:
        if {m.get("slot") for m in magnets} != {1, 2, 3}:
            err("lead_magnets: use each of slots 1, 2 and 3 once")
        for m in magnets:
            if not all(filled(m.get(k)) for k in ("content_type", "headline", "subheadline", "description", "promo_post",
                                                  "featured_slot_recommendation", "estimated_hours", "match_reason")):
                err("lead_magnets: include the actual resource, pitch, rationale and placement")
            if m.get("readiness") not in ("proposed", "existing") or not is_num(m.get("match_score")) or not 0 <= m["match_score"] <= 100:
                err("lead_magnets: invalid readiness or fit score")
    review = bp.get("strategy_review")
    if not isinstance(review, dict):
        return err("strategy_review: commercial activity analysis required")
    for k in ("messaging_summary", "promotion_pressure", "comment_strategy", "comment_post_alignment", "conversion_timing", "link_strategy"):
        if not filled(review.get(k)):
            err(f"strategy_review.{k}: describe the observation or evidence limit")
    for key, fields in (("value_axes", ("tension", "source_urls")), ("examples", ("source_url", "observation", "buyer_implication"))):
        rows = review.get(key)
        if not isinstance(rows, list) or not all(isinstance(row, dict) and all(row.get(f) for f in fields) for row in rows):
            err(f"strategy_review.{key}: source the analysis")
    posts = review.get("authored_posts")
    if not isinstance(posts, list) or not all(isinstance(row, dict) and filled(row.get("url"))
            and row.get("archetype") in ARCHETYPES and row.get("primary_goal") in PRIMARY_GOALS
            and row.get("cta") in CTA_TYPES for row in posts):
        err("strategy_review.authored_posts: identify and classify each authored original")
    elif len({row["url"] for row in posts}) != len(posts):
        err("strategy_review.authored_posts: duplicate original post")
    guidance = review.get("guidance")
    if not isinstance(guidance, dict) or not all(isinstance(guidance.get(k), list) for k in ("working", "copy", "avoid", "next_experiments")):
        err("strategy_review.guidance: give copy, avoid and experiment guidance")


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    path = Path(argv[0])
    if path.is_dir():
        blueprint_path = path / "blueprint.json"
        out_dir = path
    else:
        blueprint_path = path
        out_dir = path.parent if (path.parent / "artifacts").exists() else None
    if not blueprint_path.exists():
        print(f"error: {blueprint_path} not found")
        return 1
    try:
        blueprint = json.loads(blueprint_path.read_text())
    except json.JSONDecodeError as exc:
        print(f"ERROR: blueprint.json is not valid JSON: {exc}")
        return 1

    meta = blueprint.get("meta") or {}
    for key in ("company_url", "company_slug", "generated_at", "analysis_window_days"):
        if not meta.get(key):
            err(f"meta.{key}: required")
    if not isinstance(meta.get("operators"), list):
        err("meta.operators: list required (may be empty, but operator rows then need review flags)")

    mode = meta.get("mode", "full")
    if mode not in ("audit", "full"):
        err("meta.mode: expected audit or full")
    if "mode" in meta:
        check_review(blueprint)
    for key in ('meta', 'observed_page', 'scores', 'findings', 'activity_review', 'strategy', 'page_rewrite'):
        if key not in blueprint:
            err(f"top-level key missing: {key}")
    check_scores(blueprint.get("scores"))
    check_findings(blueprint.get("findings"), allow_empty=mode == "audit")
    check_strategy(blueprint.get("strategy"))
    check_page_rewrite(blueprint.get("page_rewrite"))
    check_activity_review(blueprint.get("activity_review"))
    if mode == "full":
        check_offer(blueprint.get("offer"))
        check_flagships(blueprint.get("flagship_artifacts"), out_dir)
        check_content_plan(blueprint.get("content_plan"), blueprint.get("flagship_artifacts"), meta.get("operators"))

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"warn:  {message}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s) — {blueprint_path}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
