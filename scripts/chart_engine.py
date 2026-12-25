#!/usr/bin/env python3
"""Pure Python matplotlib engineering chart (.webp) and 1200x630 OG (.jpg) renderer."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont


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


def save_responsive_webp(
    im_rgb: Image.Image,
    out_dir: Path,
    slug: str,
    width_lg: int = 1200,
    height_lg: int = 675,
    make_768: bool = True,
    max_total_bytes: int = 150 * 1024,
) -> tuple[Path, Path | None]:
    out_dir.mkdir(parents=True, exist_ok=True)
    webp_lg = out_dir / f"{slug}.webp"
    webp_sm = (out_dir / f"{slug}-768w.webp") if make_768 else None
    im_lg = im_rgb.resize((width_lg, height_lg), Image.Resampling.LANCZOS)
    sm_h = int(round(height_lg * (768.0 / width_lg)))
    im_sm = im_rgb.resize((768, sm_h), Image.Resampling.LANCZOS) if make_768 else None

    for q in (84, 78, 72, 66, 58):
        im_lg.save(webp_lg, format="WEBP", quality=q, method=6)
        total = webp_lg.stat().st_size
        if im_sm is not None and webp_sm is not None:
            im_sm.save(webp_sm, format="WEBP", quality=max(52, q - 2), method=6)
            total += webp_sm.stat().st_size
        if total <= max_total_bytes:
            break
    return webp_lg, webp_sm


def render_engineering_chart(
    spec: dict,
    slug: str,
    out_dir: Path,
    site_domain: str,
    palette: list[str],
    bg_axes: str = "#f8fafc",
    header_hex: tuple[int, int, int] = (29, 78, 216),
    footer_hex: tuple[int, int, int] = (15, 23, 42),
    width_lg: int = 1200,
    height_lg: int = 675,
    make_768: bool = True,
    make_og: bool = True,
) -> dict[str, str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp_png = out_dir / f"{slug}.tmp.png"
    og_path = out_dir / f"{slug}-og.jpg"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#cbd5e1",
        "axes.linewidth": 1.0,
    })

    aspect_h = 5.625 if abs((width_lg / height_lg) - (16 / 9)) < 0.1 else (7.5 if abs((width_lg / height_lg) - 1.333) < 0.1 else 6.667)
    fig, ax = plt.subplots(figsize=(10.0, aspect_h), dpi=120)
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor(bg_axes)

    chart_type = spec.get("chart_type", "line")
    title = str(spec.get("chart_title", slug))[:92]
    xlabel = str(spec.get("x_label", "Parameter"))
    ylabel = str(spec.get("y_label", "Measured Value"))
    series = spec.get("series", [])

    # Normalize length consistency defensively
    x_vals_raw = list(spec.get("x_values", []))
    clean_series = []
    if x_vals_raw and series:
        min_len = len(x_vals_raw)
        for s in series:
            vals = list(s.get("values", []))
            if vals:
                min_len = min(min_len, len(vals))
        x_vals_raw = x_vals_raw[:min_len]
        for s in series:
            vals = [float(v) for v in s.get("values", [])[:min_len]]
            if vals:
                clean_series.append({**s, "values": vals})

    if chart_type == "bar" and x_vals_raw and clean_series:
        categories = [str(c) for c in x_vals_raw]
        x = np.arange(len(categories))
        n = max(1, len(clean_series))
        width = 0.72 / n
        for idx, s in enumerate(clean_series):
            vals = s["values"]
            offset = (idx - (n - 1) / 2.0) * width
            bars = ax.bar(
                x + offset,
                vals,
                width=width * 0.92,
                label=s.get("name", f"Series {idx+1}"),
                color=palette[idx % len(palette)],
                alpha=0.92,
            )
            for b in bars:
                h = b.get_height()
                ax.text(b.get_x() + b.get_width() / 2.0, h, f"{h:.1f}", ha="center", va="bottom", fontsize=8.5, color="#0f172a")
        ax.set_xticks(x)
        ax.set_xticklabels(categories, fontsize=9)
    elif x_vals_raw and clean_series:
        try:
            x_num = [float(x) for x in x_vals_raw]
        except Exception:
            x_num = list(range(len(x_vals_raw)))
        for idx, s in enumerate(clean_series):
            vals = s["values"]
            ls = "--" if s.get("dashed") else "-"
            lw = 2.0 if s.get("dashed") else 2.4
            marker = None if s.get("dashed") or len(x_num) > 16 else "o"
            ax.plot(
                x_num,
                vals,
                linestyle=ls,
                linewidth=lw,
                marker=marker,
                markersize=4.5,
                label=s.get("name", f"Trace {idx+1}"),
                color=palette[idx % len(palette)],
            )
        if spec.get("x_log") and all(x > 0 for x in x_num):
            ax.set_xscale("log")

    if isinstance(spec.get("threshold"), dict) and "value" in spec["threshold"]:
        try:
            th_val = float(spec["threshold"]["value"])
            ax.axhline(th_val, color="#dc2626", linestyle=":", linewidth=1.8, label=spec["threshold"].get("label", "Limit"))
        except Exception:
            pass

    ax.set_title(title, fontsize=12.5, fontweight="bold", color="#0f172a", pad=12, loc="left")
    ax.set_xlabel(xlabel, fontsize=10, color="#334155")
    ax.set_ylabel(ylabel, fontsize=10, color="#334155")
    ax.grid(True, which="both", linestyle="--", linewidth=0.6, color="#cbd5e1", alpha=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if clean_series:
        ax.legend(frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1", fontsize=8.8)

    fig.text(0.99, 0.015, f"{site_domain} | Engineering Reference Data", ha="right", va="bottom", fontsize=8, color="#64748b")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(tmp_png, dpi=120)
    plt.close(fig)

    with Image.open(tmp_png) as im:
        im_rgb = im.convert("RGB")
        webp_lg, webp_sm = save_responsive_webp(
            im_rgb,
            out_dir,
            slug,
            width_lg=width_lg,
            height_lg=height_lg,
            make_768=make_768,
        )

        if make_og:
            og = Image.new("RGB", (1200, 630), (248, 250, 252))
            draw = ImageDraw.Draw(og)
            draw.rectangle([0, 0, 1200, 12], fill=header_hex)
            draw.rectangle([0, 588, 1200, 630], fill=footer_hex)

            f_kicker = _load_font(20, bold=True)
            f_title = _load_font(30, bold=True)
            f_meta = _load_font(18, bold=False)

            draw.text((48, 34), f"{site_domain.upper()}  |  {spec.get('standard_ref', 'ENGINEERING BRIEF')}", fill=header_hex, font=f_kicker)
            headline = str(spec.get("article_title", title))
            words = headline.split()
            lines, cur = [], ""
            for w in words:
                test = (cur + " " + w).strip()
                if len(test) > 44 and cur:
                    lines.append(cur)
                    cur = w
                else:
                    cur = test
            if cur:
                lines.append(cur)
            y = 72
            for ln in lines[:2]:
                draw.text((48, y), ln, fill=(15, 23, 42), font=f_title)
                y += 40

            thumb = im_rgb.resize((720, 405), Image.Resampling.LANCZOS)
            og.paste(thumb, (432, 168))
            draw.rectangle([431, 167, 1152, 573], outline=(203, 213, 225), width=2)

            draw.text((48, 220), "Verified Curve Summary:", fill=(71, 85, 105), font=_load_font(17, bold=True))
            metric_text = str(spec.get("og_metric", "Board-Level Reference Metric"))[:36]
            draw.text((48, 252), metric_text, fill=header_hex, font=_load_font(22, bold=True))
            draw.text((48, 598), f"{site_domain} — Non-Commercial Engineering Documentation", fill=(226, 232, 240), font=f_meta)
            og.save(og_path, format="JPEG", quality=84, optimize=True)

    if tmp_png.exists():
        tmp_png.unlink()

    return {
        "webp_lg": str(webp_lg),
        "webp_sm": str(webp_sm) if webp_sm else "",
        "og_jpg": str(og_path) if make_og else "",
    }
