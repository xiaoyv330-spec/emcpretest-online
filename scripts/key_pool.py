#!/usr/bin/env python3
"""Multi-API key pool with random-start rotation, failure cooldown, and cross-provider search fallback."""
from __future__ import annotations

import os
import random
import re
import time
from dataclasses import dataclass, field
from typing import Any, Callable
import requests


def parse_keys_env(*env_names: str) -> list[str]:
    """Read comma- or newline-delimited API keys from one or more environment variable names."""
    seen: set[str] = set()
    keys: list[str] = []
    for name in env_names:
        raw = os.environ.get(name, "")
        if not raw:
            continue
        for token in re.split(r"[\s,;\r\n]+", raw.strip()):
            tok = token.strip().strip('"').strip("'")
            if tok and tok not in seen:
                seen.add(tok)
                keys.append(tok)
    return keys


def mask_key(key: str) -> str:
    if len(key) <= 10:
        return "***"
    return f"{key[:4]}...{key[-4:]}"


class PoolExhaustedError(RuntimeError):
    """Raised when every key in a pool fails."""


@dataclass
class KeySlot:
    key: str
    cooldown_until: float = 0.0
    failures: int = 0
    successes: int = 0


@dataclass
class KeyPool:
    name: str
    keys: list[str]
    slots: list[KeySlot] = field(init=False)

    def __post_init__(self) -> None:
        self.slots = [KeySlot(k) for k in self.keys]

    def __bool__(self) -> bool:
        return len(self.slots) > 0

    def execute(self, fn: Callable[[str], Any]) -> Any:
        if not self.slots:
            raise PoolExhaustedError(f"[{self.name}] No API keys configured in environment.")

        now = time.time()
        n = len(self.slots)
        start = random.randrange(n)
        ordered = [self.slots[(start + i) % n] for i in range(n)]
        healthy = [s for s in ordered if s.cooldown_until <= now]
        cooling = sorted([s for s in ordered if s.cooldown_until > now], key=lambda s: s.cooldown_until)
        candidates = healthy + cooling

        last_err: Exception | None = None
        for idx, slot in enumerate(candidates, 1):
            try:
                res = fn(slot.key)
                slot.successes += 1
                slot.cooldown_until = 0.0
                return res
            except requests.HTTPError as exc:
                last_err = exc
                code = exc.response.status_code if exc.response is not None else 0
                slot.failures += 1
                if code in (401, 402, 403):
                    cd = 86400.0
                elif code == 429:
                    cd = 900.0
                else:
                    cd = 300.0
                slot.cooldown_until = time.time() + cd
                print(
                    f"[KeyPool:{self.name}] key {mask_key(slot.key)} HTTP {code} "
                    f"(attempt {idx}/{len(candidates)}) -> cooldown {int(cd)}s, rotating..."
                )
            except Exception as exc:
                last_err = exc
                slot.failures += 1
                slot.cooldown_until = time.time() + 300.0
                print(
                    f"[KeyPool:{self.name}] key {mask_key(slot.key)} error: {exc} "
                    f"(attempt {idx}/{len(candidates)}) -> cooldown 300s, rotating..."
                )

        raise PoolExhaustedError(f"[{self.name}] All {len(candidates)} keys failed. Last error: {last_err}")


def deepseek_chat_pool(
    pool: KeyPool,
    messages: list[dict[str, str]],
    temperature: float = 0.35,
    model: str | None = None,
) -> str:
    chosen_model = (model or os.environ.get("DEEPSEEK_MODEL") or "deepseek-chat").strip()

    def _call(api_key: str) -> str:
        resp = requests.post(
            "https://api.deepseek.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": chosen_model,
                "messages": messages,
                "temperature": temperature,
                "response_format": {"type": "json_object"},
            },
            timeout=120,
        )
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]

    return pool.execute(_call)


class MultiSearchRouter:
    """Degrades gracefully across Tavily -> Serper -> SerpApi using rotated KeyPools."""

    def __init__(self) -> None:
        self.tavily = KeyPool("TAVILY", parse_keys_env("TAVILY_API_KEYS", "TAVILY_API_KEY"))
        self.serper = KeyPool("SERPER", parse_keys_env("SERPER_API_KEYS", "SERPER_API_KEY"))
        self.serpapi = KeyPool("SERPAPI", parse_keys_env("SERPAPI_API_KEYS", "SERPAPI_API_KEY"))

    def summary(self) -> dict[str, int]:
        return {
            "tavily": len(self.tavily.slots),
            "serper": len(self.serper.slots),
            "serpapi": len(self.serpapi.slots),
        }

    def search_web(self, query: str, allowed_domains: list[str] | None = None, max_results: int = 8) -> list[dict[str, str]]:
        """Search authoritative references using Tavily -> Serper -> SerpApi."""
        results: list[dict[str, str]] = []

        if self.tavily:
            try:
                def _tavily(key: str) -> list[dict[str, str]]:
                    payload: dict[str, Any] = {
                        "api_key": key,
                        "query": query,
                        "search_depth": "basic",
                        "max_results": max_results,
                    }
                    if allowed_domains and len(allowed_domains) <= 15:
                        payload["include_domains"] = allowed_domains
                    r = requests.post("https://api.tavily.com/search", json=payload, timeout=20)
                    r.raise_for_status()
                    out = []
                    for item in r.json().get("results", []):
                        u = str(item.get("url", "")).strip()
                        if u.startswith("http"):
                            out.append({
                                "url": u,
                                "title": str(item.get("title", "")).strip(),
                                "snippet": str(item.get("content", "")).strip()[:280],
                                "provider": "tavily",
                            })
                    return out

                results = self.tavily.execute(_tavily)
                if results:
                    return results
            except Exception as exc:
                print(f"[SearchRouter] Tavily exhausted/failed ({exc}); falling back to Serper.")

        site_filter = ""
        if allowed_domains:
            top_doms = allowed_domains[:5]
            site_filter = " (" + " OR ".join(f"site:{d}" for d in top_doms) + ")"

        if self.serper:
            try:
                def _serper(key: str) -> list[dict[str, str]]:
                    r = requests.post(
                        "https://google.serper.dev/search",
                        headers={"X-API-KEY": key, "Content-Type": "application/json"},
                        json={"q": f"{query}{site_filter}", "num": max_results, "gl": "us", "hl": "en"},
                        timeout=20,
                    )
                    r.raise_for_status()
                    out = []
                    for item in r.json().get("organic", []):
                        u = str(item.get("link", "")).strip()
                        if u.startswith("http"):
                            out.append({
                                "url": u,
                                "title": str(item.get("title", "")).strip(),
                                "snippet": str(item.get("snippet", "")).strip()[:280],
                                "provider": "serper",
                            })
                    return out

                results = self.serper.execute(_serper)
                if results:
                    return results
            except Exception as exc:
                print(f"[SearchRouter] Serper exhausted/failed ({exc}); falling back to SerpApi.")

        if self.serpapi:
            try:
                def _serpapi(key: str) -> list[dict[str, str]]:
                    r = requests.get(
                        "https://serpapi.com/search.json",
                        params={"engine": "google", "q": f"{query}{site_filter}", "num": max_results, "api_key": key},
                        timeout=25,
                    )
                    r.raise_for_status()
                    out = []
                    for item in r.json().get("organic_results", []):
                        u = str(item.get("link", "")).strip()
                        if u.startswith("http"):
                            out.append({
                                "url": u,
                                "title": str(item.get("title", "")).strip(),
                                "snippet": str(item.get("snippet", "")).strip()[:280],
                                "provider": "serpapi",
                            })
                    return out

                results = self.serpapi.execute(_serpapi)
                if results:
                    return results
            except Exception as exc:
                print(f"[SearchRouter] SerpApi exhausted/failed ({exc}).")

        return results

    def search_youtube(self, query: str) -> list[dict[str, str]]:
        """Discover candidate YouTube watch URLs using Serper -> SerpApi -> Tavily."""
        found: list[dict[str, str]] = []
        seen_ids: set[str] = set()

        def _extract_yt(url: str, title: str, provider: str) -> None:
            m = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)([A-Za-z0-9_-]{11})", url)
            if not m:
                return
            vid = m.group(1)
            if vid in seen_ids:
                return
            seen_ids.add(vid)
            found.append({
                "id": vid,
                "url": f"https://www.youtube.com/watch?v={vid}",
                "title": title,
                "provider": provider,
            })

        if self.serper:
            try:
                def _sv(key: str) -> list[dict[str, str]]:
                    r = requests.post(
                        "https://google.serper.dev/videos",
                        headers={"X-API-KEY": key, "Content-Type": "application/json"},
                        json={"q": query, "num": 8, "gl": "us", "hl": "en"},
                        timeout=20,
                    )
                    r.raise_for_status()
                    return r.json().get("videos", [])

                for v in self.serper.execute(_sv):
                    _extract_yt(str(v.get("link", "")), str(v.get("title", "")), "serper_videos")
                if found:
                    return found
            except Exception as exc:
                print(f"[SearchRouter] Serper YouTube search failed ({exc}); trying SerpApi.")

        if self.serpapi:
            try:
                def _sp(key: str) -> list[dict[str, str]]:
                    r = requests.get(
                        "https://serpapi.com/search.json",
                        params={"engine": "youtube", "search_query": query, "api_key": key},
                        timeout=25,
                    )
                    r.raise_for_status()
                    return r.json().get("video_results", [])

                for v in self.serpapi.execute(_sp):
                    _extract_yt(str(v.get("link", "")), str(v.get("title", "")), "serpapi_youtube")
                if found:
                    return found
            except Exception as exc:
                print(f"[SearchRouter] SerpApi YouTube search failed ({exc}); trying Tavily YouTube query.")

        if self.tavily:
            try:
                def _tv(key: str) -> list[dict[str, str]]:
                    r = requests.post(
                        "https://api.tavily.com/search",
                        json={
                            "api_key": key,
                            "query": f"{query} youtube",
                            "include_domains": ["youtube.com"],
                            "max_results": 6,
                        },
                        timeout=20,
                    )
                    r.raise_for_status()
                    return r.json().get("results", [])

                for v in self.tavily.execute(_tv):
                    _extract_yt(str(v.get("url", "")), str(v.get("title", "")), "tavily_youtube")
            except Exception as exc:
                print(f"[SearchRouter] Tavily YouTube fallback failed ({exc}).")

        return found


def verify_youtube_oembed(video_id: str, forbidden_terms: list[str] | None = None) -> dict[str, str] | None:
    """Strictly verify a YouTube video exists and allows embedding via keyless oEmbed."""
    watch_url = f"https://www.youtube.com/watch?v={video_id}"
    try:
        r = requests.get(
            "https://www.youtube.com/oembed",
            params={"url": watch_url, "format": "json"},
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=12,
        )
        if r.status_code != 200:
            return None
        data = r.json()
        title = str(data.get("title", "")).strip()
        author = str(data.get("author_name", "")).strip()
        if not title:
            return None
        if re.search(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\u0400-\u04ff]", title):
            return None
        low = f"{title} {author}".lower()
        for bad in (forbidden_terms or []):
            if bad.lower() in low:
                return None
        return {"id": video_id, "url": watch_url, "title": title, "author": author}
    except Exception:
        return None
