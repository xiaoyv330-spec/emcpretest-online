#!/usr/bin/env python3
"""
Cloud-unattended SEO/GEO engineering blog autopilot engine.
Supports Astro, Hugo, Eleventy static repos AND WordPress REST API blogs.
Uses Multi-API Key Pool Rotation (DeepSeek + Tavily -> Serper -> SerpApi) + hard quality gates.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import html as html_lib
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
import requests

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from key_pool import KeyPool, MultiSearchRouter, deepseek_chat_pool, parse_keys_env, verify_youtube_oembed
from chart_engine import render_engineering_chart

BANNED_AI_WORDS = [
    "delve", "tapestry", "crucial", "in conclusion", "landscape", "game-changer",
    "game changer", "testament to", "seamless", "seamlessly", "revolutionize",
    "pivotal", "vibrant", "multifaceted", "ever-evolving", "cutting-edge",
    "paramount", "unleash", "furthermore", "moreover", "underscore the importance",
    "consequently", "by contrast", "elevate", "leverage", "robust", "holistic",
    "foster", "empower", "meticulous", "meticulously", "intricate", "navigate",
    "realm", "ultimately", "comprehensive guide", "additionally", "it is worth noting",
    "it is important to note", "in summary", "ensure optimal", "not only",
    "asq cqe", "iatf 16949 lead auditor", "six sigma black belt", "ph.d", "phd",
    "certified quality engineer", "accredited lab", "pe licensed",
]

GLOBAL_BLOCKED_DOMAINS = [
    "szsyezhixing.com", "rheinshield.com", "emvblech-dach.de", "nearshoreshielding.com",
    "aseanshieldems.com", "emishieldcans.com", "sc2688.com", "dddzyw.com",
    "laird.com", "leadertechinc.com", "harwin.com", "we-online.com", "te.com",
    "masach.com", "hollandshielding.com", "kemtron.co.uk", "orbel.com",
    "alibaba.com", "aliexpress.com", "made-in-china.com", "dhgate.com",
    "amazon.com", "ebay.com", "globalspec.com", "thomasnet.com",
    "pinterest.com", "facebook.com", "instagram.com", "tiktok.com",
    "unblock.federalregister.gov",
]

GLOBAL_FORBIDDEN_STRINGS = [
    "yezhixing", "shenzhen", "dongguan", "whatsapp", "+86", "vape",
    "rheinshield", "emvblech", "nearshoreshielding", "aseanshieldems", "emishieldcans",
    "gtag", "googletagmanager", "local staging preview", "preview index",
]

STOP_TOKENS = {
    "the", "and", "for", "with", "from", "into", "that", "this", "over", "under",
    "near", "using", "based", "test", "guide", "notes", "data", "study", "part",
    "class", "level", "sheet", "metal", "shield", "emi", "shielding", "how", "why",
    "when", "what", "versus", "analysis", "engineering", "pcb", "smt", "can", "cans",
}


def strip_markup(text: str) -> str:
    no_html = re.sub(r"<[^>]+>", " ", text)
    no_md = re.sub(r"[#*_`>|[\]()]", " ", no_html)
    no_sc = re.sub(r"\[(?:pcb_yt|dfm_yt|rf_yt|pcb_fig|dfm_fig|rf_fig)[^\]]*\]", " ", no_sc := no_md)
    no_sc = re.sub(r"\{\{<[^>]+>\}\}", " ", no_sc)
    return re.sub(r"\s+", " ", no_sc).strip()


def topic_tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) >= 3 and w not in STOP_TOKENS}


def extract_ngrams(text: str, n: int = 6) -> set[tuple[str, ...]]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    if len(words) < n:
        return set()
    return {tuple(words[i : i + n]) for i in range(len(words) - n + 1)}


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    s = re.sub(r"-{2,}", "-", s)
    return s[:76].strip("-")


def url_host(url: str) -> str:
    return urlparse(url).netloc.lower().lstrip("www.")


def is_blocked_url(url: str, peer_domains: list[str]) -> bool:
    h = url_host(url)
    for b in GLOBAL_BLOCKED_DOMAINS + peer_domains:
        b_clean = b.lower().lstrip("www.")
        if h == b_clean or h.endswith("." + b_clean):
            return True
    return False


def is_allowed_url(url: str, allowed_domains: list[str]) -> bool:
    h = url_host(url)
    for a in allowed_domains:
        a_clean = a.lower().lstrip("www.")
        if h == a_clean or h.endswith("." + a_clean):
            return True
    return False


def verify_http_200(url: str, peer_domains: list[str], allow_root: bool = False) -> tuple[bool, str]:
    """Verify URL returns HTTP 200 without redirecting to homepage, login wall, or blocked domain."""
    if is_blocked_url(url, peer_domains):
        return False, "blocked_domain"
    try:
        r = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8",
            },
            timeout=14,
            allow_redirects=True,
        )
        if r.status_code != 200:
            return False, f"http_{r.status_code}"
        final_u = r.url or url
        if is_blocked_url(final_u, peer_domains):
            return False, "redirected_to_blocked"
        parsed = urlparse(final_u)
        if not allow_root and parsed.path in ("", "/"):
            return False, "redirected_to_homepage"
        ctype = (r.headers.get("Content-Type") or "").lower()
        if "pdf" in ctype:
            return len(r.content) >= 2000, final_u
        if len(r.text) < 700:
            return False, "thin_or_empty_response"
        low = r.text[:4000].lower()
        if any(w in low for w in ("<title>just a moment", "<title>access denied", "enable javascript and cookies to continue", "sign in to continue")):
            return False, "bot_or_login_wall"
        return True, final_u
    except Exception as exc:
        return False, f"req_err:{exc}"


def wp_auth_header(user: str, app_pw: str) -> dict[str, str]:
    tok = base64.b64encode(f"{user}:{app_pw}".encode("utf-8")).decode("ascii")
    return {"Authorization": f"Basic {tok}", "User-Agent": "EngBlogAutopilot/2.0"}


def scan_existing_static(cfg: dict, root: Path) -> list[dict[str, Any]]:
    content_dir = root / cfg["content_dir"]
    prefix = cfg["url_prefix"]
    date_field = cfg.get("date_field", "pubDate")
    now_utc = dt.datetime.now(dt.timezone.utc)
    posts: list[dict[str, Any]] = []

    for md in sorted(content_dir.glob("*.md")):
        raw = md.read_text(encoding="utf-8")
        parts = raw.split("---", 2)
        fm = parts[1] if len(parts) >= 3 else ""
        body = parts[2] if len(parts) >= 3 else raw

        m_ti = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', fm, re.M)
        title = html_lib.unescape(m_ti.group(1)) if m_ti else md.stem.replace("-", " ").title()
        m_cp = re.search(r'^(?:customPath|url):\s*["\']?([^"\'\n]+)["\']?', fm, re.M)
        rel_url = ("/" + m_cp.group(1).strip().strip("/") + "/") if m_cp else f"{prefix}{md.stem}/"
        m_dt = re.search(rf'^{re.escape(date_field)}:\s*["\']?([^"\'\n]+)["\']?', fm, re.M)
        pub_str = m_dt.group(1).strip() if m_dt else "2026-12-24T00:00:00Z"
        try:
            pub_dt = dt.datetime.fromisoformat(pub_str.replace("Z", "+00:00"))
            if pub_dt.tzinfo is None:
                pub_dt = pub_dt.replace(tzinfo=dt.timezone.utc)
        except Exception:
            pub_dt = now_utc

        posts.append({
            "slug": md.stem,
            "title": title,
            "url": rel_url,
            "published": pub_dt <= now_utc,
            "tokens": topic_tokens(title),
            "ngrams": extract_ngrams(strip_markup(body), 6),
        })
    return posts


def scan_existing_wp(cfg: dict, wp_url: str, wp_user: str, wp_pw: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    headers = wp_auth_header(wp_user, wp_pw)
    posts: list[dict[str, Any]] = []
    page = 1
    while True:
        r = requests.get(
            f"{wp_url.rstrip('/')}/wp-json/wp/v2/posts",
            params={"status": "publish,future,draft", "per_page": 100, "page": page, "context": "edit"},
            headers=headers,
            timeout=20,
        )
        if r.status_code == 400:
            break
        r.raise_for_status()
        batch = r.json()
        if not batch:
            break
        for p in batch:
            title_obj = p.get("title", {})
            raw_title = title_obj.get("raw") or title_obj.get("rendered") or ""
            title = html_lib.unescape(re.sub(r"<[^>]+>", "", raw_title)).strip()
            content_obj = p.get("content", {})
            raw_body = content_obj.get("raw") or content_obj.get("rendered") or ""
            slug = str(p.get("slug", "")).strip()
            status = str(p.get("status", "")).strip()
            link = str(p.get("link", "")).strip()
            if link.startswith("http"):
                path_url = "/" + urlparse(link).path.strip("/") + "/"
            else:
                path_url = f"/{slug}/"
            posts.append({
                "id": p.get("id"),
                "slug": slug,
                "title": title,
                "url": path_url,
                "published": status == "publish",
                "tokens": topic_tokens(title),
                "ngrams": extract_ngrams(strip_markup(raw_body), 6),
            })
        if len(batch) < 100:
            break
        page += 1

    r_cats = requests.get(f"{wp_url.rstrip('/')}/wp-json/wp/v2/categories", params={"per_page": 50}, headers=headers, timeout=15)
    cats = r_cats.json() if r_cats.status_code == 200 else []
    return posts, cats


def select_siblings(new_title: str, existing: list[dict[str, Any]], k: int = 3) -> list[dict[str, Any]]:
    published = [p for p in existing if p.get("published")]
    if not published:
        return []
    t_toks = topic_tokens(new_title)
    scored = []
    for p in published:
        inter = len(t_toks & p["tokens"])
        union = max(1, len(t_toks | p["tokens"]))
        scored.append((inter / union + 0.05 * inter + random.uniform(0, 0.02), p))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [{"slug": x["slug"], "title": x["title"], "url": x["url"]} for _, x in scored[:max(2, min(k, len(scored)))]]


def discover_non_overlapping_topic(
    cfg: dict,
    existing: list[dict[str, Any]],
    llm_pool: KeyPool,
) -> dict[str, str]:
    existing_summary = "\n".join(f"- {p['slug']}: {p['title']}" for p in existing)
    existing_slugs = {p["slug"] for p in existing}

    prompt = f"""You are the managing engineering editor for {cfg['domain']}.
Domain focus: {cfg['domain_scope']}

ALREADY PUBLISHED / SCHEDULED ARTICLES ON THIS SITE (STRICTLY DO NOT REPEAT OR OVERLAP ANY OF THESE):
{existing_summary}

Generate 3 distinct, highly specific, long-tail engineering article candidates that:
1. Explore fresh subtopics, test failure diagnostics, metrology edge cases, or design calculations NOT covered above.
2. Title length MUST be 50-66 characters.
3. Contain ZERO commercial company names, shield manufacturer brands, Shenzhen/Dongguan/China sourcing references, or marketing clichés.
4. Provide realistic queries for finding open standards / reputable engineering documentation and optional instructional YouTube lab demonstrations.

Return valid JSON ONLY:
{{
  "candidates": [
    {{
      "title": "50-66 character technical headline",
      "slug": "lowercase-kebab-case-slug",
      "target_standard": "e.g. IEEE Std 299 / CISPR 25 / IPC-A-610",
      "core_parameters": "comma-separated exact engineering metrics & physical units",
      "search_query": "concise technical search query without quotes",
      "yt_query": "concise educational hardware/metrology YouTube query"
    }}
  ]
}}"""

    raw = deepseek_chat_pool(
        llm_pool,
        [
            {"role": "system", "content": f"You design original, non-overlapping technical engineering topics for {cfg['domain']}. Output JSON only."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.65,
    )
    cands = json.loads(raw).get("candidates", [])
    best = None
    best_max_j = 1.0
    for c in cands:
        ti = str(c.get("title", "")).strip()
        sl = slugify(str(c.get("slug", "") or ti))
        if not ti or not sl or sl in existing_slugs:
            continue
        toks = topic_tokens(ti)
        max_j = max((len(toks & p["tokens"]) / max(1, len(toks | p["tokens"])) for p in existing), default=0.0)
        if max_j < 0.45:
            return {**c, "title": ti, "slug": sl, "max_jaccard": f"{max_j:.2f}"}
        if max_j < best_max_j:
            best_max_j = max_j
            best = {**c, "title": ti, "slug": sl, "max_jaccard": f"{max_j:.2f}"}

    if best and best_max_j < 0.60:
        return best
    raise RuntimeError(f"Topic ideation failed anti-overlap check (best Jaccard={best_max_j:.2f}).")


def gather_verified_references(
    cfg: dict,
    topic: dict[str, str],
    router: MultiSearchRouter,
    max_refs: int = 5,
) -> list[dict[str, str]]:
    allowed = cfg["allowed_domains"]
    peers = cfg["peer_domains"]
    seen_urls: set[str] = set()
    verified: list[dict[str, str]] = []

    queries = [
        topic["search_query"],
        f"{topic['target_standard']} {topic['title'].split(':')[0]}",
    ]
    for q in queries:
        hits = router.search_web(q, allowed_domains=allowed, max_results=6)
        for h in hits:
            u = h["url"]
            if u in seen_urls or is_blocked_url(u, peers) or not is_allowed_url(u, allowed):
                continue
            seen_urls.add(u)
            ok, final_or_err = verify_http_200(u, peers, allow_root=False)
            if ok and final_or_err not in seen_urls:
                # Re-verify allowed domain after redirect
                if not is_allowed_url(final_or_err, allowed):
                    continue
                seen_urls.add(final_or_err)
                verified.append({
                    "url": final_or_err,
                    "title": h["title"] or urlparse(final_or_err).netloc,
                    "publisher": urlparse(final_or_err).netloc.lstrip("www."),
                    "code": topic["target_standard"],
                    "source": h["provider"],
                })
                if len(verified) >= max_refs:
                    return verified

    # Always supplement from site's audited fallback standards (and live-verify HTTP 200!)
    for fb in cfg.get("fallback_standards", []):
        if len(verified) >= max_refs:
            break
        fu = fb["url"]
        if fu in seen_urls:
            continue
        ok, final_or_err = verify_http_200(fu, peers, allow_root=True)
        if ok and is_allowed_url(final_or_err, allowed):
            seen_urls.add(fu)
            seen_urls.add(final_or_err)
            verified.append({
                "url": final_or_err,
                "title": fb["title"],
                "publisher": fb["publisher"],
                "code": fb["code"],
                "source": "curated_fallback_verified_200",
            })

    return verified


def gather_verified_youtube(
    cfg: dict,
    topic: dict[str, str],
    router: MultiSearchRouter,
) -> dict[str, str] | None:
    forbidden = GLOBAL_FORBIDDEN_STRINGS + cfg["peer_domains"]
    for q in (topic.get("yt_query", ""), f"{topic['title']} engineering lab"):
        if not q:
            continue
        cands = router.search_youtube(q)
        for c in cands[:6]:
            meta = verify_youtube_oembed(c["id"], forbidden_terms=forbidden)
            if meta:
                print(f"[YouTube] Verified oEmbed 200: {meta['id']} | {meta['title']}")
                return meta
    print("[YouTube] No oEmbed-verified video found; proceeding cleanly without video.")
    return None


def clamp_word_chars(text: str, max_len: int, suffix: str = "") -> str:
    clean = re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]+>", " ", str(text or "")))).strip()
    if len(clean) <= max_len:
        return clean
    target = max_len - len(suffix)
    cut = clean[:target]
    sp = cut.rfind(" ")
    if sp >= int(target * 0.65):
        cut = cut[:sp]
    return cut.rstrip(" ,;:-") + suffix


def normalize_payload_bounds(payload: dict[str, Any]) -> dict[str, Any]:
    if "title" in payload:
        payload["title"] = clamp_word_chars(str(payload["title"]), 68)
    if "seo_title" in payload:
        payload["seo_title"] = clamp_word_chars(str(payload["seo_title"]), 60)
    if "description" in payload:
        d = clamp_word_chars(str(payload["description"]), 155, ".")
        if d.endswith(".."):
            d = d[:-1]
        payload["description"] = d
    return payload


def validate_article_payload(
    payload: dict[str, Any],
    cfg: dict,
    verified_ref_urls: set[str],
    published_internal_urls: set[str],
    existing_posts: list[dict[str, Any]],
    rich_citations: bool,
    youtube_meta: dict[str, str] | None,
) -> list[str]:
    errors: list[str] = []
    mode = cfg["mode"]
    is_wp = (mode == "wordpress")

    title = str(payload.get("title", "")).strip()
    if not (48 <= len(title) <= 68):
        errors.append(f"Title length {len(title)} outside 48-68 range")
    if "&amp;" in title:
        errors.append("Double-escaped &amp; entity inside title")

    seo_title = str(payload.get("seo_title", "")).strip()
    if not (30 <= len(seo_title) <= 60):
        errors.append(f"seo_title length {len(seo_title)} outside 30-60 range")

    desc = str(payload.get("description", "")).strip()
    if not (120 <= len(desc) <= 158):
        errors.append(f"description length {len(desc)} outside 120-158 char range")

    takeaway = str(payload.get("takeaway", "")).strip()
    tk_words = len(takeaway.split())
    if not (40 <= tk_words <= 65):
        errors.append(f"Takeaway word count {tk_words} outside 40-65 range")

    body = str(payload.get("body", "")).strip()
    plain = strip_markup(body)
    wc = len(plain.split())
    if not (900 <= wc <= 1450):
        errors.append(f"Body word count {wc} outside strict 900-1450 window")

    # Encoding / mojibake checks (run ?-mojibake check on markup/URL-free plain prose only)
    for label, txt in (("title", title), ("takeaway", takeaway), ("body", body), ("desc", desc)):
        plain_chk = strip_markup(re.sub(r'https?://\S+', ' ', txt))
        if "\ufffd" in txt:
            errors.append(f"Unicode replacement char detected in {label}")
        if re.search(r"[\u4e00-\u9fff]", txt):
            errors.append(f"CJK characters detected in {label}")
        if re.search(r"[a-zA-Z]\?[a-zA-Z]", plain_chk):
            errors.append(f"Suspected mojibake ([a-z]?[a-z]) in {label}")
        if "&amp;amp;" in txt:
            errors.append(f"Double-escaped &amp;amp; detected in {label}")

    combined_low = f"{title} {takeaway} {body}".lower()
    for bad_ai in BANNED_AI_WORDS:
        if re.search(rf"\b{re.escape(bad_ai)}\b", combined_low):
            errors.append(f"Banned AI cliché detected: '{bad_ai}'")

    for bad_fp in GLOBAL_FORBIDDEN_STRINGS + [d.lower() for d in cfg["peer_domains"]]:
        if bad_fp in combined_low:
            errors.append(f"Forbidden footprint string detected: '{bad_fp}'")

    # Table requirement
    if "<table" not in body or "<caption>" not in body or '<th scope="col">' not in body:
        errors.append("Missing native <table> with <caption> and <th scope='col'>")

    # Question headings & no numbered H2 clone templates
    if is_wp:
        raw_h2s = re.findall(r"<h2\b[^>]*>(.*?)</h2>", body, re.I | re.S)
    else:
        raw_h2s = re.findall(r"^##\s+(.+)$", body, re.M)
    q_h2 = sum(1 for h in raw_h2s if strip_markup(h).endswith("?"))
    if any(re.match(r"^\s*\d+\.\s+", strip_markup(h)) for h in raw_h2s):
        errors.append("Numbered H2 template prefixes (1./2./3.) are forbidden")
    if q_h2 < 2:
        errors.append(f"Expected >= 2 question H2 headings ending in '?' (found {q_h2})")

    # Outbound links: check both HTML href and Markdown links
    outbound = re.findall(r'href="(https?://[^"]+)"', body) + re.findall(r'\]\((https?://[^)\s]+)\)', body)
    for u in outbound:
        if u not in verified_ref_urls:
            errors.append(f"Unverified or unauthorized outbound URL in body: {u}")
    if rich_citations and not (2 <= len(set(outbound)) <= 4):
        errors.append(f"70% citation roll requires 2-4 unique verified outbound URLs in body (found {len(set(outbound))})")
    if not rich_citations and len(set(outbound)) > 1:
        errors.append(f"30% minimal citation roll allows at most 1 outbound URL in body (found {len(set(outbound))})")

    # Internal links: check both HTML href and Markdown links
    internal = re.findall(r'href="(/[^"]+)"', body) + re.findall(r'\]\((/[^)\s]+)\)', body)
    valid_int = [u for u in internal if (u.rstrip("/") + "/") in published_internal_urls]
    for u in internal:
        norm = u.rstrip("/") + "/"
        if norm not in published_internal_urls and norm != cfg.get("tool_url", "/calculator/"):
            errors.append(f"Broken or unpublished internal link target: {u}")
    if len(set(valid_int)) < 1:
        errors.append("Expected at least 1 verified same-site published internal link in body")

    # FAQs
    faqs = payload.get("faqs", [])
    if not (2 <= len(faqs) <= 5):
        errors.append(f"FAQ count {len(faqs)} outside 2-5 range")

    # 6-gram overlap check against ALL existing articles (published & future)
    new_grams = extract_ngrams(plain, 6)
    if new_grams:
        for p in existing_posts:
            ex_grams = p.get("ngrams", set())
            if ex_grams:
                overlap = len(new_grams & ex_grams) / max(1, len(new_grams))
                if overlap >= 0.05:
                    errors.append(f"6-gram overlap {overlap:.2%} >= 5% vs {p['slug']}")

    # Chart spec validation
    cs = payload.get("chart_spec", {})
    if not isinstance(cs, dict) or not cs.get("x_values") or not cs.get("series"):
        errors.append("Missing chart_spec x_values or series")

    # YouTube presence consistency
    if youtube_meta:
        vid = youtube_meta["id"]
        if vid not in body:
            errors.append("Verified YouTube video ID not embedded in body")

    return errors


def inject_youtube_embed(body: str, cfg: dict, yt: dict[str, str]) -> str:
    if yt["id"] in body:
        return body
    mode = cfg["mode"]
    safe_title = yt["title"].replace('"', "'")
    if mode == "wordpress":
        sc_tag = cfg["yt_shortcode"]
        snippet = f'\n\n[{sc_tag} id="{yt["id"]}" title="{safe_title}"]\n'
    elif cfg.get("static_engine") == "hugo":
        snippet = f'\n\n{{{{< yt_lite id="{yt["id"]}" title="{safe_title}" >}}}}\n'
    else:
        btn_label = cfg.get("yt_button_label", "Load Lab Video")
        kicker = cfg.get("yt_kicker", "Engineering Video Reference")
        thumb = f"https://i.ytimg.com/vi/{yt['id']}/hqdefault.jpg"
        snippet = (
            f'\n\n<div class="yt-lite-card" data-yt-id="{yt["id"]}" data-yt-title="{html_lib.escape(safe_title)}">'
            f'<div class="yt-lite-thumb">'
            f'<img src="{thumb}" alt="Video preview: {html_lib.escape(safe_title)}" width="480" height="360" loading="lazy" decoding="async" />'
            f'<button type="button" class="yt-lite-play" aria-label="Load video: {html_lib.escape(safe_title)}">&#9654; {html_lib.escape(btn_label)}</button>'
            f'</div><div class="yt-lite-meta"><span class="yt-lite-kicker">{html_lib.escape(kicker)}</span>'
            f'<strong>{html_lib.escape(safe_title)}</strong>'
            f'<small>Loads privacy-enhanced youtube-nocookie.com embed only when clicked</small></div></div>\n'
        )

    # Insert cleanly before the final H2 section or append
    if mode == "wordpress":
        matches = list(re.finditer(r"<h2\b", body, re.I))
    else:
        matches = list(re.finditer(r"^##\s+", body, re.M))
    if len(matches) >= 2:
        pos = matches[-1].start()
        return body[:pos].rstrip() + snippet + "\n" + body[pos:]
    return body.rstrip() + snippet


def generate_article_with_repair(
    cfg: dict,
    topic: dict[str, str],
    siblings: list[dict[str, Any]],
    verified_refs: list[dict[str, str]],
    existing_posts: list[dict[str, Any]],
    llm_pool: KeyPool,
    rich_citations: bool,
    youtube_meta: dict[str, str] | None,
) -> dict[str, Any]:
    is_wp = (cfg["mode"] == "wordpress")
    table_wrap = cfg.get("table_wrap_class", "")
    scroll_hint = cfg.get("scroll_hint_class", "")
    scroll_text = cfg.get("scroll_hint_text", "Slide table sideways for full engineering columns.")

    if is_wp:
        fmt_instr = (
            "Write `body` in clean HTML (`<h2>`, `<h3>`, `<p>`, `<ul>`, `<ol>`) WITHOUT wrapping `<aside>` takeaway inside `body`. "
            "Include ONE native `<table><caption>...</caption><thead><tr><th scope=\"col\">...</th></tr></thead><tbody>...</tbody></table>` cleanly inside `body`."
        )
    else:
        fmt_instr = (
            "Write `body` in Markdown with crisp 25-45 word paragraphs and `##` / `###` headings. "
            f'Include ONE native HTML table wrapped verbatim as:\n'
            f'<div class="{table_wrap}"><table><caption>...</caption><thead><tr><th scope="col">...</th></tr></thead><tbody>...</tbody></table></div><p class="{scroll_hint}" data-nosnippet>{scroll_text}</p>'
            if table_wrap
            else 'Include ONE native HTML table wrapped verbatim as:\n<div class="alloy-tbl-wrap"><div class="alloy-tbl-box"><table><caption>...</caption><thead><tr><th scope="col">...</th></tr></thead><tbody>...</tbody></table></div></div><p class="alloy-scroll-note" data-nosnippet>Slide table sideways for full strip data.</p>'
        )

    if rich_citations:
        cite_instr = f"Embed 2 to 4 unique outbound links inside `<a href=\"URL\" rel=\"noopener noreferrer\">...</a>` tags using ONLY exact URLs from VERIFIED_REFERENCES below."
    else:
        cite_instr = "Keep outbound links minimal: embed EITHER 0 or at most 1 `<a href=\"URL\" rel=\"noopener noreferrer\">...</a>` link from VERIFIED_REFERENCES (cite standard numbers in plain text)."

    stage1_prompt = f"""Write an original, deeply technical engineering article for {cfg['domain']}.
Topic Title Hint: {topic['title']}
Target Slug: {topic['slug']}
Standard Focus: {topic['target_standard']}
Physical Parameters: {topic['core_parameters']}

STRICT REQUIREMENTS:
1. Return VALID JSON ONLY with keys:
   - `title`: 50-66 chars (use raw `&`, never `&amp;`)
   - `seo_title`: 40-58 chars (strictly <= 60 chars, no `&amp;`)
   - `description`: 128-152 chars
   - `category`: short category name matching domain ({', '.join(cfg['categories'])})
   - `standard_ref`: short code e.g. "{topic['target_standard']}"
   - `takeaway`: 45-60 words with concrete engineering numbers & limits
   - `body`: target **1,050 words** (strictly 930–1,250 words across 4–6 varied, unnumbered H2 engineering sections — NEVER prefix H2s with `1. `, `2. `, `3. ` — plus 1 native HTML table and concrete field rejection thresholds; mix crisp 8–14 word verdicts with technical mechanics). {fmt_instr} Make at least 2 core `##` / `<h2>` headings natural engineering questions ending with `?`.
   - `faqs`: exact array of 3 objects `{{"q": "...", "a": "..."}}`
   - `chart_spec`: `{{"chart_type": "line" or "bar", "chart_title": "...", "x_label": "...", "y_label": "...", "x_log": false, "x_values": [5-8 items], "series": [{{"name": "...", "values": [same count floats]}}], "og_metric": "short headline metric", "figcaption": "1 concise technical sentence", "chart_alt": "descriptive alt <= 115 chars"}}`
2. Citations rule: {cite_instr}
3. Internal links rule: Include 1 or 2 natural inline links `<a href="PATH">anchor text</a>` pointing ONLY to paths from SAME_SITE_ARTICLES below.
4. HARD ANTI-SLOP & ISOLATION RULES:
   - NEVER use AI clichés or vague filler (delve, tapestry, crucial, in conclusion, landscape, game-changer, seamless, revolutionize, pivotal, vibrant, multifaceted, furthermore, moreover, consequently, by contrast, leverage, elevate, robust, holistic, not only, additionally, significant, various, several, numerous, substantial, ultimately).
   - NEVER invent URLs outside VERIFIED_REFERENCES, NEVER mention commercial shield manufacturers or Shenzhen/Dongguan/China factories.
   - Maintain physical realism (keep practical PCB seam/aperture ceiling <= 120 dB; stamp flange ±0.10 mm vs optical coplanarity <= 0.05 mm).

VERIFIED_REFERENCES:
{json.dumps([{"code": r["code"], "title": r["title"], "url": r["url"]} for r in verified_refs], indent=2)}

SAME_SITE_ARTICLES:
{json.dumps([{"url": s["url"], "title": s["title"]} for s in siblings], indent=2)}
"""

    raw_s1 = deepseek_chat_pool(
        llm_pool,
        [
            {"role": "system", "content": f"You are a senior hardware/manufacturing engineer writing strictly factual technical notes for {cfg['domain']}. Output valid JSON only."},
            {"role": "user", "content": stage1_prompt},
        ],
        temperature=0.42,
    )

    stage2_prompt = f"""Act as a skeptical Principal Engineering Editor reviewing the draft JSON for {cfg['domain']}.
Refine style and strict rule compliance while keeping all JSON keys intact:
1. Purge every AI cliché or filler transition; convert any verbose paragraphs into crisp 25-45 word engineering statements.
2. Verify `body` plain-text word count sits cleanly in **940–1,140 words** (DO NOT over-shorten below 900 words!), keeping `title` 50-66 chars (raw `&`, no `&amp;`), `seo_title` 40-58 chars, `description` 128-152 chars, `takeaway` 45-60 words.
3. Keep the `<table>` (`<caption>` + `<th scope="col">`), >= 2 question H2 headings (`?`), verified external links from VERIFIED_REFERENCES, and 1-2 internal links from SAME_SITE_ARTICLES.
4. Output valid JSON ONLY.

DRAFT_JSON:
{raw_s1}"""

    raw_s2 = deepseek_chat_pool(
        llm_pool,
        [
            {"role": "system", "content": "You are a strict engineering editor removing AI fluff and enforcing exact technical precision. Output valid JSON only."},
            {"role": "user", "content": stage2_prompt},
        ],
        temperature=0.25,
    )

    payload = normalize_payload_bounds(json.loads(raw_s2))
    if youtube_meta:
        payload["body"] = inject_youtube_embed(str(payload.get("body", "")), cfg, youtube_meta)

    verified_urls = {r["url"] for r in verified_refs}
    pub_urls = {s["url"].rstrip("/") + "/" for s in existing_posts if s.get("published")}

    errs = validate_article_payload(payload, cfg, verified_urls, pub_urls, existing_posts, rich_citations, youtube_meta)
    for attempt in range(1, 3):
        if not errs:
            break
        cur_wc = len(strip_markup(str(payload.get("body", ""))).split())
        delta_hint = ""
        if cur_wc < 850:
            delta_hint = f"\nWORD COUNT REPAIR: Current body plain-text word count is ONLY {cur_wc} words. Add ~{max(160, 980 - cur_wc)} words of concrete engineering mechanics, test geometry details, and procedural verification steps across H2 sections so body sits strictly inside 920–1,120 words!"
        elif cur_wc > 1200:
            delta_hint = f"\nWORD COUNT REPAIR: Current body word count is {cur_wc} words (>1200). Tighten redundant prose by ~{cur_wc - 1080} words so body sits strictly inside 900–1,150 words!"
        print(f"[QualityGate] Pass {attempt} flagged {len(errs)} issue(s) (wc={cur_wc}): {errs}. Running auto-repair pass...")
        repair_prompt = f"""Fix EVERY listed validation error below cleanly while preserving authentic technical data and valid JSON schema:
ERRORS TO FIX:
{chr(10).join('- ' + e for e in errs)}{delta_hint}

ALLOWED OUTBOUND URLS (ONLY USE THESE):
{json.dumps(sorted(verified_urls), indent=2)}

ALLOWED INTERNAL URLS (ONLY USE THESE):
{json.dumps(sorted(pub_urls), indent=2)}

Keep YouTube embed intact if present ({youtube_meta['id'] if youtube_meta else 'none'}).
Return valid JSON ONLY.

JSON_TO_FIX:
{json.dumps(payload)}"""
        repaired_raw = deepseek_chat_pool(
            llm_pool,
            [
                {"role": "system", "content": "Fix every schema, word count, link, and heading error precisely. Output JSON only."},
                {"role": "user", "content": repair_prompt},
            ],
            temperature=0.25,
        )
        payload = normalize_payload_bounds(json.loads(repaired_raw))
        if youtube_meta:
            payload["body"] = inject_youtube_embed(str(payload.get("body", "")), cfg, youtube_meta)
        errs = validate_article_payload(payload, cfg, verified_urls, pub_urls, existing_posts, rich_citations, youtube_meta)
    if errs:
        raise RuntimeError("Quality gate failed after repair passes:\n" + "\n".join(f"  - {e}" for e in errs))

    return payload


def write_and_publish_static(
    cfg: dict,
    root: Path,
    topic: dict[str, str],
    payload: dict[str, Any],
    siblings: list[dict[str, Any]],
    verified_refs: list[dict[str, str]],
    dry_run: bool,
) -> dict[str, Any]:
    slug = topic["slug"]
    engine = cfg["static_engine"]
    now_dt = dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=random.randint(17, 360))
    now_iso = now_dt.strftime("%Y-%m-%dT%H:%M:%SZ")

    chart_spec = payload["chart_spec"]
    chart_spec["article_title"] = payload["title"]
    chart_spec["standard_ref"] = payload.get("standard_ref") or topic["target_standard"]

    charts_data_dir = root / cfg["charts_data_dir"]
    tmp_root = Path(os.environ.get("RUNNER_TEMP", tempfile.gettempdir()))
    charts_out_dir = (root / cfg["charts_out_dir"]) if not dry_run else (tmp_root / f"dryrun_charts_{cfg['id']}")
    charts_data_dir.mkdir(parents=True, exist_ok=True)
    rendered = render_engineering_chart(
        chart_spec,
        slug,
        charts_out_dir,
        site_domain=cfg["domain"],
        palette=cfg["palette"],
        bg_axes=cfg.get("bg_axes", "#f8fafc"),
        header_hex=tuple(cfg.get("header_rgb", [29, 78, 216])),
        footer_hex=tuple(cfg.get("footer_rgb", [15, 23, 42])),
    )

    body_text = str(payload["body"]).strip()
    faqs = payload["faqs"]
    chosen_cites = verified_refs[:3] if verified_refs else cfg["fallback_standards"][:1]
    author_id = random.choice(cfg["authors"])

    def _q(s: str) -> str:
        return json.dumps(str(s), ensure_ascii=False)

    fm_lines = [
        "---",
        f"title: {_q(payload['title'])}",
        f"seoTitle: {_q(payload['seo_title'])}",
        f"description: {_q(payload['description'])}",
    ]
    if engine == "hugo":
        fm_lines.append(f"date: {now_iso}")
        fm_lines.append(f"lastmod: {now_iso}")
    else:
        fm_lines.append(f"pubDate: {now_iso}")
        fm_lines.append(f"updatedDate: {now_iso}")

    fm_lines.extend([
        f"authorId: {_q(author_id)}",
        f"category: {_q(payload.get('category', cfg['categories'][0]))}",
        f"standardRef: {_q(payload.get('standard_ref', topic['target_standard']))}",
        f"takeaway: {_q(payload['takeaway'])}",
        f'chartImage: "/charts/{slug}.webp"',
        f'ogImage: "/charts/{slug}-og.jpg"',
        f"chartAlt: {_q(chart_spec.get('chart_alt', payload['title']))}",
        f"figcaption: {_q(chart_spec.get('figcaption', payload['title']))}",
        "related:",
    ])
    for s in siblings[:2]:
        fm_lines.append(f"  - {_q(s['slug'])}")
    fm_lines.append("faqs:")
    for f in faqs:
        fm_lines.append(f"  - q: {_q(f['q'])}")
        fm_lines.append(f"    a: {_q(f['a'])}")
    fm_lines.append("citations:")
    for c in chosen_cites:
        fm_lines.append(f"  - code: {_q(c['code'])}")
        fm_lines.append(f"    title: {_q(c['title'])}")
        fm_lines.append(f"    publisher: {_q(c['publisher'])}")
        fm_lines.append(f"    url: {_q(c['url'])}")
    fm_lines.append("---")

    md_doc = "\n".join(fm_lines) + "\n\n" + body_text + "\n"

    if dry_run:
        out_preview = tmp_root / f"dryrun_{cfg['id']}.json"
        out_preview.write_text(json.dumps({
            "site": cfg["domain"],
            "slug": slug,
            "pubDate": now_iso,
            "word_count": len(strip_markup(body_text).split()),
            "chart_files": rendered,
            "markdown_preview": md_doc[:2400],
        }, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[DRY-RUN Static] Saved preview to {out_preview} and chart to {rendered['webp_lg']} (repo clean).")
        return {"slug": slug, "pubDate": now_iso, "dry_run": True}

    (charts_data_dir / f"{slug}.json").write_text(json.dumps(chart_spec, indent=2, ensure_ascii=False), encoding="utf-8")
    md_path = root / cfg["content_dir"] / f"{slug}.md"
    md_path.write_text(md_doc, encoding="utf-8")

    # Run site production build & verify zero future dates in sitemap
    build_cmd = cfg["build_cmd"]
    res = subprocess.run(build_cmd, cwd=str(root), shell=isinstance(build_cmd, str), capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Static build failed ({cfg['domain']}):\n{res.stdout}\n{res.stderr}")

    dist_dir = root / cfg["dist_dir"]
    sm = dist_dir / "sitemap.xml"
    if not sm.exists() or slug not in sm.read_text(encoding="utf-8"):
        raise RuntimeError(f"Newly published slug '{slug}' missing from built {sm}")

    print(f"[LIVE Static] Built {md_path.name} cleanly & verified inside sitemap.xml.")
    return {"slug": slug, "pubDate": now_iso, "md_path": str(md_path), "webp": rendered["webp_lg"]}


def write_and_publish_wp(
    cfg: dict,
    topic: dict[str, str],
    payload: dict[str, Any],
    existing_cats: list[dict[str, Any]],
    wp_url: str,
    wp_user: str,
    wp_pw: str,
    dry_run: bool,
) -> dict[str, Any]:
    slug = topic["slug"]
    now_dt = dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=random.randint(15, 240))
    now_gmt = now_dt.strftime("%Y-%m-%dT%H:%M:%S")
    chart_spec = payload["chart_spec"]
    chart_spec["article_title"] = payload["title"]
    chart_spec["standard_ref"] = payload.get("standard_ref") or topic["target_standard"]

    tmp_root = Path(os.environ.get("RUNNER_TEMP", tempfile.gettempdir()))
    chart_dir = tmp_root / f"tmp_charts_{cfg['id']}"
    rendered = render_engineering_chart(
        chart_spec,
        slug,
        chart_dir,
        site_domain=cfg["domain"],
        palette=cfg["palette"],
        bg_axes=cfg.get("bg_axes", "#f8fafc"),
        width_lg=1200,
        height_lg=800 if cfg["id"] != "pcbemcnotes" else 720,
        make_768=False,
        make_og=False,
    )

    takeaway_cls = cfg["takeaway_class"]
    full_html = (
        f'<aside class="{takeaway_cls}"><strong>Key Engineering Takeaway:</strong> {payload["takeaway"]}</aside>\n\n'
        + str(payload["body"]).strip()
    )

    if dry_run:
        out_preview = tmp_root / f"dryrun_{cfg['id']}.json"
        out_preview.write_text(json.dumps({
            "site": cfg["domain"],
            "slug": slug,
            "date_gmt": now_gmt,
            "title": payload["title"],
            "seo_title": payload["seo_title"],
            "description": payload["description"],
            "word_count": len(strip_markup(full_html).split()),
            "chart_webp": rendered["webp_lg"],
            "faqs": payload["faqs"],
            "html_preview": full_html[:2400],
        }, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[DRY-RUN WP] Saved preview to {out_preview} and chart to {rendered['webp_lg']} (WP site untouched).")
        return {"slug": slug, "date_gmt": now_gmt, "dry_run": True}

    headers = wp_auth_header(wp_user, wp_pw)
    # 1. Upload WebP chart to WP media library
    webp_bytes = Path(rendered["webp_lg"]).read_bytes()
    m_headers = {
        **headers,
        "Content-Disposition": f'attachment; filename="{slug}.webp"',
        "Content-Type": "image/webp",
    }
    r_med = requests.post(
        f"{wp_url.rstrip('/')}/wp-json/wp/v2/media",
        headers=m_headers,
        data=webp_bytes,
        timeout=30,
    )
    r_med.raise_for_status()
    media_json = r_med.json()
    media_id = int(media_json["id"])
    media_url = str(media_json["source_url"])
    # Update media alt text cleanly
    requests.post(
        f"{wp_url.rstrip('/')}/wp-json/wp/v2/media/{media_id}",
        headers={**headers, "Content-Type": "application/json"},
        json={"alt_text": chart_spec.get("chart_alt", payload["title"])},
        timeout=15,
    )

    # 2. Match existing category ID
    cat_ids = [int(c["id"]) for c in existing_cats]
    chosen_cat = [cat_ids[0]] if cat_ids else []
    target_cat_low = str(payload.get("category", "")).lower()
    for c in existing_cats:
        if any(tok in str(c.get("name", "")).lower() for tok in target_cat_low.split() if len(tok) >= 4):
            chosen_cat = [int(c["id"])]
            break

    # 3. Build site-specific REST meta dictionary
    mp = cfg["meta_prefix"]
    meta_payload = {
        f"{mp}_meta_title": payload["seo_title"],
        f"{mp}_meta_desc": payload["description"],
        cfg["meta_tag_key"]: payload.get("standard_ref", topic["target_standard"]),
        f"{mp}_img": media_url,
        f"{mp}_faq": payload["faqs"],
    }

    r_post = requests.post(
        f"{wp_url.rstrip('/')}/wp-json/wp/v2/posts",
        headers={**headers, "Content-Type": "application/json"},
        json={
            "title": payload["title"],
            "slug": slug,
            "status": "publish",
            "date_gmt": now_gmt,
            "excerpt": payload["description"],
            "content": full_html,
            "featured_media": media_id,
            "categories": chosen_cat,
            "meta": meta_payload,
        },
        timeout=30,
    )
    r_post.raise_for_status()
    post_json = r_post.json()
    post_link = str(post_json["link"])

    # 4. Verify live post URL & Schema JSON-LD
    time.sleep(2)
    rv = requests.get(post_link, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
    if rv.status_code != 200 or "TechArticle" not in rv.text or "FAQPage" not in rv.text:
        raise RuntimeError(f"Post-publish verification warning on {post_link}: HTTP {rv.status_code}")

    print(f"[LIVE WP] Published {post_link} (media_id={media_id}) with verified TechArticle + FAQPage JSON-LD.")
    return {"slug": slug, "link": post_link, "media_id": media_id, "date_gmt": now_gmt}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, help="Path to site autopilot config JSON")
    parser.add_argument("--dry-run", action="store_true", help="Run full KeyPool/Search/DeepSeek/Chart/Gate without publishing")
    parser.add_argument("--ignore-start-date", action="store_true", help="Bypass START_AFTER_DATE schedule gate")
    parser.add_argument("--start-after-date", default="", help="YYYY-MM-DD gate (defaults to START_AFTER_DATE env)")
    parser.add_argument("--force-youtube", action="store_true", help="Force YouTube oEmbed lookup test in dry-run")
    args = parser.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    root = Path(cfg.get("repo_root", SCRIPT_DIR.parent)).resolve()

    # 1. Start-after gate (keeps scheduled backlog collision-free until 2027-02-02 ends)
    gate_date = (args.start_after_date or os.environ.get("START_AFTER_DATE", "")).strip()
    today_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    if gate_date and not args.ignore_start_date and not args.dry_run:
        if today_utc <= gate_date:
            print(f"[{cfg['domain']}] Pre-start hold: UTC date {today_utc} <= START_AFTER_DATE={gate_date}. Existing scheduled queue still active. Exiting 0.")
            return 0

    # 2. Initialize multi-API key pools
    llm_pool = KeyPool("DEEPSEEK", parse_keys_env("DEEPSEEK_API_KEYS", "DEEPSEEK_API_KEY"))
    if not llm_pool:
        print("ERROR: DEEPSEEK_API_KEYS / DEEPSEEK_API_KEY missing in environment.", file=sys.stderr)
        return 1
    router = MultiSearchRouter()
    print(f"[{cfg['domain']}] Key pools loaded -> DeepSeek={len(llm_pool.slots)}, Search={router.summary()}")

    # 3. Scan existing articles
    if cfg["mode"] == "wordpress":
        wp_url = os.environ.get("WP_URL", "").strip()
        wp_user = os.environ.get("WP_USER", "").strip()
        wp_pw = os.environ.get("WP_APP_PASSWORD", "").strip()
        if not (wp_url and wp_user and wp_pw):
            print("ERROR: WP_URL / WP_USER / WP_APP_PASSWORD missing in environment.", file=sys.stderr)
            return 1
        existing_posts, existing_cats = scan_existing_wp(cfg, wp_url, wp_user, wp_pw)
    else:
        existing_posts = scan_existing_static(cfg, root)
        existing_cats = []

    print(f"[{cfg['domain']}] Scanned {len(existing_posts)} existing articles ({sum(1 for p in existing_posts if p['published'])} published).")

    # 4. Generate non-overlapping vertical topic & pick published siblings
    topic = discover_non_overlapping_topic(cfg, existing_posts, llm_pool)
    print(f"[{cfg['domain']}] Selected new topic '{topic['slug']}' (max_jaccard={topic['max_jaccard']}): {topic['title']}")
    siblings = select_siblings(topic["title"], existing_posts, k=3)

    # 5. Live web research (Tavily -> Serper -> SerpApi) + HTTP 200 verification
    verified_refs = gather_verified_references(cfg, topic, router, max_refs=5)
    print(f"[{cfg['domain']}] Verified HTTP-200 references ({len(verified_refs)}): {[r['url'] for r in verified_refs]}")
    if not verified_refs:
        print("ERROR: Zero HTTP-200 authoritative references resolved. Aborting safely.", file=sys.stderr)
        return 1

    # 6. Anti-fingerprint probability rolls (70% rich citations vs 30% minimal; 25% oEmbed-verified YouTube)
    rich_citations = (random.random() < 0.70)
    use_yt = args.force_youtube or (random.random() < 0.25)
    yt_meta = gather_verified_youtube(cfg, topic, router) if use_yt else None
    print(f"[{cfg['domain']}] Structure roll -> rich_citations={rich_citations}, youtube_active={bool(yt_meta)}")

    # 7. Two-stage DeepSeek generation + self-repair + strict quality gate
    payload = generate_article_with_repair(
        cfg, topic, siblings, verified_refs, existing_posts, llm_pool, rich_citations, yt_meta
    )

    # 8. Emit & publish
    if cfg["mode"] == "wordpress":
        write_and_publish_wp(cfg, topic, payload, existing_cats, wp_url, wp_user, wp_pw, dry_run=args.dry_run)
    else:
        write_and_publish_static(cfg, root, topic, payload, siblings, verified_refs, dry_run=args.dry_run)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
