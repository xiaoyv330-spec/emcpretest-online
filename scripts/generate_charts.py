#!/usr/bin/env python3
"""Generate unique vector-crisp engineering charts (.webp) and 1200x630 OG images (.jpg) for emcpretest.online."""
from __future__ import annotations

import argparse
import io
import json
import os
import urllib.request
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "charts"
OUT_DIR = ROOT / "public" / "charts"

PALETTE = ["#1d4ed8", "#dc2626", "#0f766e", "#7c3aed", "#d97706"]


def _load_font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _try_siliconflow_ai_photo(spec: dict, webp_path: Path, og_path: Path) -> bool:
    sf_key = os.environ.get("SILICONFLOW_API_KEY", "").strip()
    if not sf_key:
        return False
    subject = str(spec.get("chart_alt") or spec.get("article_title") or "RF near-field bench test").strip()
    prompt = (
        f"Darkened EMC anechoic chamber laboratory bench photography of {subject}, "
        "near-field loop probe and braided coaxial interconnects, subtle amber and cyan instrument glow, "
        "16:9 widescreen, no text, no numbers, no labels, no watermarks, no logos"
    )
    try:
        req = urllib.request.Request(
            "https://api.siliconflow.cn/v1/images/generations",
            data=json.dumps({
                "model": "Tongyi-MAI/Z-Image-Turbo",
                "prompt": prompt,
                "image_size": "1280x832",
                "num_inference_steps": 22,
            }).encode("utf-8"),
            headers={"Authorization": f"Bearer {sf_key}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            img_url = json.loads(resp.read().decode("utf-8"))["images"][0]["url"]
        with urllib.request.urlopen(img_url, timeout=60) as img_resp:
            im = Image.open(io.BytesIO(img_resp.read())).convert("RGB")
        w, h = im.size
        target_h = int(w * 9 / 16)
        safe_bottom = int(h * 0.90)
        top = max(0, min((safe_bottom - target_h) // 2, safe_bottom - target_h))
        im1280 = im.crop((0, top, w, top + target_h)).resize((1280, 720), Image.Resampling.LANCZOS)
        im1280.save(webp_path, format="WEBP", quality=83, method=6)
        im1280.resize((1200, 630), Image.Resampling.LANCZOS).save(og_path, format="JPEG", quality=85, optimize=True)
        return True
    except Exception as exc:
        print(f"SiliconFlow AI image fallback to chart due to: {exc}")
        return False


def render_chart(spec: dict, slug: str) -> tuple[Path, Path]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    webp_path = OUT_DIR / f"{slug}.webp"
    og_path = OUT_DIR / f"{slug}-og.jpg"
    if _try_siliconflow_ai_photo(spec, webp_path, og_path):
        return webp_path, og_path
    tmp_png = OUT_DIR / f"{slug}.tmp.png"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#cbd5e1",
        "axes.linewidth": 1.0,
    })

    fig, ax = plt.subplots(figsize=(10.0, 5.625), dpi=120)
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#f8fafc")

    chart_type = spec.get("chart_type", "line")
    title = spec.get("chart_title", slug)
    xlabel = spec.get("x_label", "Frequency (MHz)")
    ylabel = spec.get("y_label", "Amplitude (dBuV/m)")
    series = spec.get("series", [])

    if chart_type == "bar":
        categories = spec.get("x_values", [])
        x = np.arange(len(categories))
        n = max(1, len(series))
        width = 0.72 / n
        for idx, s in enumerate(series):
            vals = s.get("values", [])
            offset = (idx - (n - 1) / 2.0) * width
            bars = ax.bar(x + offset, vals, width=width * 0.92, label=s.get("name", f"Series {idx+1}"), color=PALETTE[idx % len(PALETTE)], alpha=0.92)
            for b in bars:
                h = b.get_height()
                ax.text(b.get_x() + b.get_width() / 2.0, h, f"{h:.1f}", ha="center", va="bottom", fontsize=8.5, color="#0f172a")
        ax.set_xticks(x)
        ax.set_xticklabels(categories, fontsize=9)
    else:
        x_vals = spec.get("x_values", [])
        for idx, s in enumerate(series):
            vals = s.get("values", [])
            ls = "--" if s.get("dashed") else "-"
            lw = 2.0 if s.get("dashed") else 2.4
            marker = None if s.get("dashed") or len(x_vals) > 16 else "o"
            ax.plot(x_vals, vals, linestyle=ls, linewidth=lw, marker=marker, markersize=4.5, label=s.get("name", f"Trace {idx+1}"), color=PALETTE[idx % len(PALETTE)])
        if spec.get("x_log"):
            ax.set_xscale("log")

    if "threshold" in spec and isinstance(spec["threshold"], dict):
        th = spec["threshold"]
        ax.axhline(th["value"], color="#dc2626", linestyle=":", linewidth=1.8, label=th.get("label", "Limit"))

    ax.set_title(title, fontsize=13, fontweight="bold", color="#0f172a", pad=12, loc="left")
    ax.set_xlabel(xlabel, fontsize=10, color="#334155")
    ax.set_ylabel(ylabel, fontsize=10, color="#334155")
    ax.grid(True, which="both", linestyle="--", linewidth=0.6, color="#cbd5e1", alpha=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if series:
        ax.legend(frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1", fontsize=8.8)

    fig.text(0.99, 0.015, "emcpretest.online | Bench Pre-Compliance Data", ha="right", va="bottom", fontsize=8, color="#64748b")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(tmp_png, dpi=120)
    plt.close(fig)

    with Image.open(tmp_png) as im:
        im_rgb = im.convert("RGB").resize((1200, 675), Image.Resampling.LANCZOS)
        im_rgb.save(webp_path, format="WEBP", quality=88, method=6)

        # Build 1200x630 OG image with dark slate frame + chart preview
        og = Image.new("RGB", (1200, 630), (248, 250, 252))
        draw = ImageDraw.Draw(og)
        draw.rectangle([0, 0, 1200, 12], fill=(29, 78, 216))
        draw.rectangle([0, 588, 1200, 630], fill=(15, 23, 42))

        f_kicker = _load_font(20, bold=True)
        f_title = _load_font(32, bold=True)
        f_meta = _load_font(18, bold=False)

        draw.text((48, 34), f"EMCPRETEST.ONLINE  |  {spec.get('standard_ref', 'EMC BENCH NOTE')}", fill=(29, 78, 216), font=f_kicker)
        headline = spec.get("article_title", title)
        words = headline.split()
        lines, cur = [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if len(test) > 42 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = test
        if cur:
            lines.append(cur)
        y = 74
        for ln in lines[:2]:
            draw.text((48, y), ln, fill=(15, 23, 42), font=f_title)
            y += 42

        thumb = im_rgb.resize((720, 405), Image.Resampling.LANCZOS)
        og.paste(thumb, (432, 168))
        draw.rectangle([431, 167, 1152, 573], outline=(203, 213, 225), width=2)

        metric_box = spec.get("og_metric", "Measured Pre-Scan Curve")
        draw.rectangle([48, 185, 398, 330], fill=(239, 246, 255), outline=(147, 197, 253), width=2)
        draw.text((66, 205), "KEY BENCH METRIC", fill=(30, 58, 138), font=_load_font(16, bold=True))
        m_words = metric_box.split()
        mlines, mcur = [], ""
        for w in m_words:
            t = (mcur + " " + w).strip()
            if len(t) > 24 and mcur:
                mlines.append(mcur)
                mcur = w
            else:
                mcur = t
        if mcur:
            mlines.append(mcur)
        my = 238
        for ml in mlines[:3]:
            draw.text((66, my), ml, fill=(15, 23, 42), font=_load_font(22, bold=True))
            my += 28

        draw.text((48, 598), "EMC Pretest Lab Notes  |  Zero-Tracker Engineering Documentation", fill=(226, 232, 240), font=f_meta)
        og.save(og_path, format="JPEG", quality=88, optimize=True)

    if tmp_png.exists():
        tmp_png.unlink()

    return webp_path, og_path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slug", help="Generate charts only for a single chart JSON slug")
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    files = [DATA_DIR / f"{args.slug}.json"] if args.slug else sorted(DATA_DIR.glob("*.json"))
    if not files:
        print("No chart JSON specs found.")
        return

    for f in files:
        if not f.exists():
            raise FileNotFoundError(f"Missing chart spec: {f}")
        spec = json.loads(f.read_text(encoding="utf-8"))
        w, o = render_chart(spec, f.stem)
        print(f"Generated {w.name} and {o.name} | figcaption: {spec.get('figcaption', '')[:80]}")


if __name__ == "__main__":
    main()
