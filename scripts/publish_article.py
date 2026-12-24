#!/usr/bin/env python3
"""Two-stage DeepSeek anti-AI-slop generator & hard quality gate for emcpretest.online."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
TOPICS_PATH = ROOT / "topics.json"
WHITELIST_PATH = ROOT / "standards_whitelist.json"
CONTENT_DIR = ROOT / "src" / "content" / "notes"
CHARTS_DATA_DIR = ROOT / "data" / "charts"
CHARTS_OUT_DIR = ROOT / "public" / "charts"

SITE_DOMAIN = "emcpretest.online"
SITE_TRACK = "track_static_emc_pretest"
REGISTRY_PATH = ROOT / "data" / "shared_topics_registry.json"
TABLE_WRAP_CLASS = "emc-data-wrap"
SCROLL_HINT_CLASS = "emc-scroll-hint"
URL_PREFIX = "/notes/"
AUTHORS = ["rf-bench-desk", "conducted-emc-desk", "shielding-physics-desk"]

TEMPLATES = [
    ("bench_comparison", "Bench Measurement Comparison: compare two or more physical mitigation options across measured frequency bands with quantitative dB deltas."),
    ("failure_postmortem", "Failure Postmortem: walk through a realistic lab emission or immunity failure symptom, probe localization steps, root-cause mechanism, and verified fix."),
    ("standard_clause_breakdown", "Standard Clause Breakdown: dissect exact limit lines, detector bandwidths, coupling setups, and common pretest misinterpretations."),
    ("process_quick_reference", "Lab Quick-Reference Protocol: structured setup checklist, probe standoff rules, impedance/resonance formulas, and verification thresholds."),
]

BANNED_AI_WORDS = [
    "delve", "tapestry", "crucial", "in conclusion", "landscape", "game-changer",
    "game changer", "testament to", "seamless", "seamlessly", "revolutionize",
    "pivotal", "vibrant", "multifaceted", "ever-evolving", "cutting-edge",
    "paramount", "unleash", "furthermore", "moreover", "underscore the importance",
    "asq cqe", "iatf 16949 lead auditor", "six sigma black belt", "ph.d", "phd",
    "certified quality engineer", "accredited lab", "pe licensed",
]

FORBIDDEN_FOOTPRINTS = [
    "yezhixing", "shenzhen", "dongguan", "whatsapp", "+86", "vape",
    "alloygauge.site", "stampinggdt.info", "dddzyw.com", "gtag", "googletagmanager",
]


def deepseek_chat(api_key: str, messages: list[dict[str, str]], temperature: float = 0.4) -> str:
    resp = requests.post(
        "https://api.deepseek.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": "deepseek-chat",
            "messages": messages,
            "temperature": temperature,
            "response_format": {"type": "json_object"},
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def extract_ngrams(text: str, n: int = 6) -> set[tuple[str, ...]]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    if len(words) < n:
        return set()
    return {tuple(words[i : i + n]) for i in range(len(words) - n + 1)}


def strip_markup(text: str) -> str:
    no_html = re.sub(r"<[^>]+>", " ", text)
    no_md = re.sub(r"[#*_`>|[\]()]", " ", no_html)
    return re.sub(r"\s+", " ", no_md).strip()


STOP_TOKENS = {"the", "and", "for", "with", "from", "into", "that", "this", "over", "under", "near", "using", "based", "test", "guide", "notes", "data", "study", "part", "class", "level", "sheet", "metal", "shield", "emi", "shielding"}


def _topic_tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) >= 3 and w not in STOP_TOKENS}


def find_semantic_siblings(topic: dict, topics_data: dict, top_k: int = 3) -> list[dict]:
    """Match 2-4 high-relevance existing same-site articles for zero-orphan internal linking."""
    target_toks = _topic_tokens(f"{topic.get('title', '')} {topic.get('target_standard', '')} {topic.get('core_parameters', '')}")
    title_by_slug = {t["slug"]: t for t in topics_data.get("topics", []) if t.get("slug")}
    scored: list[tuple[float, dict]] = []
    for md_file in sorted(CONTENT_DIR.glob("*.md")):
        slug = md_file.stem
        if slug == topic.get("slug"):
            continue
        raw = md_file.read_text(encoding="utf-8")
        meta_title = title_by_slug.get(slug, {}).get("title") or slug.replace("-", " ").title()
        cand_toks = _topic_tokens(f"{meta_title} {raw[:600]}")
        inter = len(target_toks & cand_toks)
        union = max(1, len(target_toks | cand_toks))
        scored.append((inter / union + 0.05 * inter, {"slug": slug, "title": meta_title}))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored[:max(2, top_k)]]


def check_cross_site_dedup(title: str) -> list[str]:
    """Check read-only 6-site shared registry to avoid cross-site cannibalization (zero cross-links)."""
    if not REGISTRY_PATH.exists():
        return []
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    cand = _topic_tokens(title)
    hits: list[str] = []
    for entry in reg.get("entries", []):
        if entry.get("track") == SITE_TRACK or entry.get("status") != "published":
            continue
        other = set(entry.get("tokens", []))
        if cand and other:
            inter = cand & other
            jacc = len(inter) / max(1, len(cand | other))
            if jacc >= 0.55 or len(inter) >= 5:
                hits.append(f"Cross-site topic overlap ({jacc:.2f}, shared={sorted(inter)[:5]}) vs {entry.get('track')}:{entry.get('slug')}")
    return hits


def validate_quality_gate(payload: dict, whitelist_urls: set[str]) -> list[str]:
    errors: list[str] = []
    title = str(payload.get("title", "")).strip()
    if not (48 <= len(title) <= 68):
        errors.append(f"H1 title length {len(title)} outside 48-68 range")

    seo_title = str(payload.get("seo_title", "")).strip()
    if not (30 <= len(seo_title) <= 60):
        errors.append(f"seo_title length {len(seo_title)} exceeds hard cap <= 60")

    desc = str(payload.get("description", "")).strip()
    if not (120 <= len(desc) <= 158):
        errors.append(f"description length {len(desc)} outside 120-158 char range")

    takeaway = str(payload.get("takeaway", "")).strip()
    tk_words = len(takeaway.split())
    if not (40 <= tk_words <= 65):
        errors.append(f"Takeaway word count {tk_words} outside 40-65 window")

    body = str(payload.get("body_markdown", "")).strip()
    plain = strip_markup(body)
    wc = len(plain.split())
    if wc < 850:
        errors.append(f"Body word count {wc} < 850 minimum")

    if f'class="{TABLE_WRAP_CLASS}"' not in body or "<table" not in body or '<th scope="col">' not in body or "<caption>" not in body:
        errors.append("Missing native <table> with <caption>, <th scope='col'>, and scroll wrapper")

    combined_text = f"{title} {takeaway} {body}".lower()
    if re.search(r"[\u4e00-\u9fff]", combined_text):
        errors.append("Chinese characters detected in generated output")

    for w in BANNED_AI_WORDS:
        if re.search(rf"\b{re.escape(w)}\b", combined_text):
            errors.append(f"Banned AI cliché detected: '{w}'")

    for f in FORBIDDEN_FOOTPRINTS:
        if f in combined_text:
            errors.append(f"Forbidden footprint string detected: '{f}'")

    # Engineering sanity check: block unrealistic >120 dB shielding claims without boundary qualifier
    for m in re.finditer(r"(\d{3,4}(?:\.\d+)?)\s*dB", f"{takeaway} {body}", re.I):
        val = float(m.group(1))
        if val > 120.0:
            ctx = f"{takeaway} {body}"[max(0, m.start() - 120):min(len(f"{takeaway} {body}"), m.end() + 120)].lower()
            if val > 150.0 or not any(k in ctx for k in ("seam", "aperture", "theoretical", "cap", "limit")):
                errors.append(f"Unrealistic shielding figure {val} dB without practical seam/cap boundary")

    # 6-gram overlap check against existing notes
    new_grams = extract_ngrams(plain, 6)
    if new_grams:
        for existing_file in CONTENT_DIR.glob("*.md"):
            raw = existing_file.read_text(encoding="utf-8")
            parts = raw.split("---", 2)
            ex_body = parts[2] if len(parts) >= 3 else raw
            ex_grams = extract_ngrams(strip_markup(ex_body), 6)
            overlap = len(new_grams & ex_grams) / max(1, len(new_grams))
            if overlap >= 0.05:
                errors.append(f"6-gram overlap {overlap:.2%} >= 5% vs {existing_file.name}")

    # Verify citations are in whitelist AND return HTTP 200
    citations = payload.get("citations", [])
    if not citations:
        errors.append("No whitelist citations provided")
    outbound_urls = re.findall(r'href="(https?://[^"]+)"', body)
    if not outbound_urls:
        errors.append("No outbound standard links found in article body")
    for u in outbound_urls:
        if u not in whitelist_urls:
            errors.append(f"Non-whitelist outbound URL in body: {u}")
    for c in citations:
        cu = c.get("url", "")
        if cu not in whitelist_urls:
            errors.append(f"Citation URL not in whitelist: {cu}")
        else:
            try:
                r = requests.get(cu, headers={"User-Agent": "Mozilla/5.0"}, timeout=12, allow_redirects=True)
                if r.status_code != 200:
                    errors.append(f"Whitelist URL returned HTTP {r.status_code}: {cu}")
            except Exception as exc:
                errors.append(f"Whitelist URL request error ({cu}): {exc}")

    question_h2s = sum(1 for h in re.findall(r"^## .+", body, re.M) if h.strip().endswith("?"))
    if question_h2s < 2:
        errors.append(f"Expected >= 2 question-style H2 headings ending in '?' (found {question_h2s})")

    # Year hallucination guard (block framing 2025 as current/latest when >= 2026)
    if dt.datetime.now(dt.timezone.utc).year >= 2026:
        if re.search(r"\b(?:latest|current|upcoming|new|as of|in)\s+2025\b", combined_text, re.I):
            errors.append("Year hallucination detected: framing 2025 as current/latest in >= 2026")

    # Verify 2-4 valid same-site semantic internal links (no cross-site/broken internal links)
    existing_slugs = {p.stem for p in CONTENT_DIR.glob("*.md")}
    internal_hrefs = re.findall(rf'href="{re.escape(URL_PREFIX)}([a-z0-9-]+)/?"', body)
    valid_internal = {s for s in internal_hrefs if s in existing_slugs}
    for s in internal_hrefs:
        if s not in existing_slugs:
            errors.append(f"Broken intra-site internal link target: {URL_PREFIX}{s}/")
    if existing_slugs and len(valid_internal) < min(2, len(existing_slugs)):
        errors.append(f"Expected >= 2 verified same-site internal links (found {len(valid_internal)})")

    errors.extend(check_cross_site_dedup(title))

    faqs = payload.get("faqs", [])
    if not (2 <= len(faqs) <= 5):
        errors.append(f"FAQ count {len(faqs)} outside 2-5 range")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scheduled", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--max-jitter-minutes", type=int, default=25)
    args = parser.parse_args()

    if args.scheduled and not args.force:
        if random.random() > 0.72:
            print("Probabilistic cadence skip triggered (maintaining irregular 1-2 posts/week).")
            return 0
        delay_sec = random.randint(0, max(1, args.max_jitter_minutes) * 60)
        print(f"Applying anti-fingerprint jitter delay: {delay_sec}s")
        time.sleep(delay_sec)

    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        print("ERROR: DEEPSEEK_API_KEY environment variable not set.", file=sys.stderr)
        return 1

    topics_data = json.loads(TOPICS_PATH.read_text(encoding="utf-8"))
    whitelist_data = json.loads(WHITELIST_PATH.read_text(encoding="utf-8"))
    whitelist = whitelist_data["standards"]
    whitelist_urls = {s["url"] for s in whitelist}

    pending = [t for t in topics_data["topics"] if t.get("status") == "pending"]
    if not pending:
        print("All topics in topics.json are already published.")
        return 0

    topic = pending[0]
    published_siblings = find_semantic_siblings(topic, topics_data, top_k=4)
    template_id, template_desc = random.choice(TEMPLATES)
    faq_count = random.choice([2, 3, 4, 5])
    author_id = random.choice(AUTHORS)

    stage1_prompt = f"""Write an authoritative, practical engineering lab note in English for {SITE_DOMAIN}.
Topic title: {topic['title']}
Slug: {topic['slug']}
Target standard hint: {topic['target_standard']}
Core physical parameters: {topic['core_parameters']}
Structure template ({template_id}): {template_desc}

STRICT CONSTRAINTS:
1. Return valid JSON ONLY with keys:
   title (50-68 chars H1), seo_title (strictly <= 60 chars for HTML <title>), description (125-155 chars), category (short 2-3 words),
   takeaway (45-60 words with concrete numerical values),
   body_markdown (950-1200 words, H2/H3 sections, short 25-45 word paragraphs; make 2-3 core troubleshooting/decision H2 headings natural questions ending in '?' while keeping formula/data table H2s crisp),
   faqs (exact array of {faq_count} objects with keys q and a),
   citations (1-3 items picked verbatim from WHITELIST below),
   chart_spec (object with chart_type: "line" or "bar", chart_title, x_label, y_label, x_log: boolean, x_values: array, series: [{{name, values}}], og_metric, figcaption, chart_alt).
2. Inside body_markdown, include:
   - One native HTML table wrapped as:
     <div class="{TABLE_WRAP_CLASS}"><table><caption>...</caption><thead><tr><th scope="col">...</th></tr></thead><tbody>...</tbody></table></div><p class="{SCROLL_HINT_CLASS}" data-nosnippet>Scroll laterally for full sweep columns.</p>
   - Outbound <a href="..." rel="noopener noreferrer"> links matching ONLY the exact URLs in your chosen citations from WHITELIST.
   - 2 internal links to sibling notes on {SITE_DOMAIN} using exact paths from SIBLING_NOTES below (format: <a href="{URL_PREFIX}slug/">...</a>).
3. NEVER use AI clichés (delve, tapestry, crucial, in conclusion, landscape, game-changer, seamless, revolutionize, pivotal, vibrant, multifaceted, furthermore, moreover).
4. NEVER fabricate Ph.D. titles, testing labs, or non-whitelist URLs.

WHITELIST:
{json.dumps(whitelist, indent=2)}

SIBLING_NOTES:
{json.dumps([{"slug": s["slug"], "title": s["title"]} for s in published_siblings], indent=2)}
"""

    print(f"Stage 1 generating '{topic['slug']}' using template '{template_id}'...")
    raw_s1 = deepseek_chat(
        api_key,
        [
            {"role": "system", "content": "You are a senior EMC pre-compliance engineer writing concise lab notes in JSON."},
            {"role": "user", "content": stage1_prompt},
        ],
        temperature=0.45,
    )

    stage2_prompt = f"""Act as a skeptical Principal EMC Test Engineer reviewing the draft JSON below before publication.
Edit ONLY for style, rigor, and rule compliance while preserving the exact JSON schema and valid whitelist URLs:
1. Eliminate every generic AI phrase, throat-clearing intro, or banned word (delve, tapestry, crucial, in conclusion, landscape, game-changer, seamless, revolutionize, pivotal, vibrant, multifaceted, furthermore, moreover).
2. Enforce crisp 25-45 word paragraphs throughout body_markdown while keeping total body length between 950 and 1200 words.
3. Ensure title is 50-68 characters and takeaway is 45-60 words with concrete numerical figures.
4. Keep the native <div class="{TABLE_WRAP_CLASS}"><table>...</table></div> intact with <caption> and <th scope="col">.
5. Output valid JSON ONLY.

DRAFT_JSON:
{raw_s1}
"""

    print("Stage 2 Principal Engineer de-AI-ification pass...")
    raw_s2 = deepseek_chat(
        api_key,
        [
            {"role": "system", "content": "You are a strict engineering editor purging AI clichés and tightening technical prose. Output JSON only."},
            {"role": "user", "content": stage2_prompt},
        ],
        temperature=0.25,
    )

    payload = json.loads(raw_s2)
    gate_errors = validate_quality_gate(payload, whitelist_urls)
    if gate_errors:
        print("QUALITY GATE FAILED — aborting publish:", file=sys.stderr)
        for err in gate_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    slug = topic["slug"]
    now_dt = dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=random.randint(17, 420))
    if now_dt.hour == 0 and now_dt.minute == 0 and now_dt.second == 0:
        now_dt = now_dt + dt.timedelta(minutes=7, seconds=23)
    now_iso = now_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    chart_spec = payload["chart_spec"]
    chart_spec["article_title"] = payload["title"]
    chart_spec["standard_ref"] = topic["target_standard"]

    CHARTS_DATA_DIR.mkdir(parents=True, exist_ok=True)
    chart_json_path = CHARTS_DATA_DIR / f"{slug}.json"
    chart_json_path.write_text(json.dumps(chart_spec, indent=2), encoding="utf-8")

    # Run generate_charts.py --slug <slug>
    res = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "generate_charts.py"), "--slug", slug],
        capture_output=True,
        text=True,
    )
    webp_file = CHARTS_OUT_DIR / f"{slug}.webp"
    webp_768_file = CHARTS_OUT_DIR / f"{slug}-768w.webp"
    og_file = CHARTS_OUT_DIR / f"{slug}-og.jpg"
    if (
        res.returncode != 0
        or not webp_file.exists()
        or not webp_768_file.exists()
        or not og_file.exists()
        or webp_file.stat().st_size < 5000
        or (webp_file.stat().st_size + webp_768_file.stat().st_size) > 150 * 1024
    ):
        print(f"Chart generation/size gate failed: {res.stderr}\n{res.stdout}", file=sys.stderr)
        chart_json_path.unlink(missing_ok=True)
        return 1

    related_slugs = [s["slug"] for s in published_siblings[:3]]
    frontmatter = {
        "title": payload["title"],
        "seoTitle": payload["seo_title"],
        "description": payload["description"],
        "pubDate": now_iso,
        "updatedDate": now_iso,
        "authorId": author_id,
        "category": payload.get("category", "EMC Pretest"),
        "standardRef": topic["target_standard"],
        "takeaway": payload["takeaway"],
        "chartImage": f"/charts/{slug}.webp",
        "ogImage": f"/charts/{slug}-og.jpg",
        "chartAlt": chart_spec.get("chart_alt", payload["title"]),
        "figcaption": chart_spec.get("figcaption", chart_spec.get("chart_title", payload["title"])),
        "related": related_slugs,
        "faqs": payload["faqs"],
        "citations": payload["citations"],
    }

    import yaml
    yaml_str = yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=False).strip()
    md_path = CONTENT_DIR / f"{slug}.md"
    md_path.write_text(f"---\n{yaml_str}\n---\n{payload['body_markdown'].strip()}\n", encoding="utf-8")

    topic["status"] = "published"
    topic["published_at"] = now_iso
    TOPICS_PATH.write_text(json.dumps(topics_data, indent=2) + "\n", encoding="utf-8")
    print(f"SUCCESS: Published {slug} (Quality Gate + Chart + OG verified).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
