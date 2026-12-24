#!/usr/bin/env python3
"""Deterministic storybook SVG card illustrator for 42 classical music tracks + 30 craft cards."""

from __future__ import annotations

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "arts.json"
CARDS_DIR = ROOT / "book" / "assets" / "cards"

FONT = "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"

MUSIC_THEMES: dict[str, tuple[str, str, str, str]] = {
    "动物与古典": ("#ECFDF5", "#A7F3D0", "#059669", "🦁"),
    "童话与梦境": ("#F5F3FF", "#DDD6FE", "#7C3AED", "🧚"),
    "轻快与游戏": ("#FFF7ED", "#FED7AA", "#EA580C", "🎪"),
    "睡前与安静": ("#EEF2FF", "#C7D2FE", "#4338CA", "🌙"),
    "乐器与四季": ("#FFFBEB", "#FDE68A", "#B45309", "🎻"),
}

SEASON_CRAFT_THEMES: dict[str, tuple[str, str, str, str]] = {
    "spring": ("#FDF2F8", "#FBCFE8", "#DB2777", "🌸 春季手作"),
    "summer": ("#ECFEFF", "#A5F3FC", "#0891B2", "☀️ 夏季手作"),
    "autumn": ("#FFF7ED", "#FED7AA", "#C2410C", "🍂 秋季手作"),
    "winter": ("#EFF6FF", "#BFDBFE", "#1D4ED8", "❄️ 冬季手作"),
}


def render_music_svg(m: dict) -> str:
    bg, band, accent, icon = MUSIC_THEMES.get(
        m.get("category", ""), ("#F5F3FF", "#DDD6FE", "#7C4DBA", "🎵")
    )
    name = escape(m["name"][:22])
    composer = escape(m["composer"][:24])
    inst = escape(m.get("instrument", "管弦乐")[:18])
    code = escape(m["code"])
    year = escape(m.get("year_label", ""))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 250" width="440" height="250" role="img" aria-label="{name}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="{band}"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="18%" cy="16%" r="68%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="vinylFine" cx="34%" cy="28%" r="72%">
      <stop offset="0%" stop-color="#525260"/>
      <stop offset="55%" stop-color="#353440"/>
      <stop offset="100%" stop-color="#282632"/>
    </radialGradient>
  </defs>
  <rect x="3" y="3" width="434" height="244" rx="20" fill="url(#bg)" stroke="{accent}" stroke-width="1.8" stroke-opacity="0.48"/>
  <rect x="4" y="4" width="432" height="242" rx="19" fill="url(#sunGlow)"/>
  <rect x="10" y="10" width="420" height="230" rx="15" fill="none" stroke="#FFFFFF" stroke-width="1.2" stroke-opacity="0.65"/>
  <!-- Gentle music staff lines -->
  <g stroke="{accent}" stroke-opacity="0.2" stroke-width="1.4" fill="none">
    <path d="M18,78 Q120,66 220,78 T422,78"/>
    <path d="M18,90 Q120,78 220,90 T422,90"/>
    <path d="M18,102 Q120,90 220,102 T422,102"/>
    <path d="M18,114 Q120,102 220,114 T422,114"/>
    <path d="M18,126 Q120,114 220,126 T422,126"/>
  </g>
  <!-- Top badges -->
  <rect x="18" y="16" width="136" height="26" rx="13" fill="#FFFDF8" stroke="{accent}" stroke-width="1.3"/>
  <text x="86" y="33" text-anchor="middle" font-size="11.5" font-weight="700" fill="{accent}" font-family={FONT!r}>🎻 {inst[:10]}</text>
  <rect x="336" y="16" width="86" height="26" rx="13" fill="{accent}"/>
  <text x="379" y="33" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFDF8" font-family={FONT!r}>{code} · {year[:5]}</text>
  <!-- Vintage vinyl disc medallion (soft warm-charcoal gradient + sheen) -->
  <ellipse cx="220" cy="161" rx="46" ry="7" fill="{accent}" opacity="0.16"/>
  <circle cx="220" cy="106" r="54" fill="url(#vinylFine)" stroke="#FFFDF8" stroke-width="3"/>
  <circle cx="220" cy="106" r="44" fill="none" stroke="#717184" stroke-width="1" opacity="0.65"/>
  <circle cx="220" cy="106" r="35" fill="none" stroke="#717184" stroke-width="1" opacity="0.65"/>
  <path d="M180,82 A46,46 0 0,1 214,61" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" opacity="0.28"/>
  <circle cx="220" cy="106" r="24" fill="{accent}" stroke="#FFFDF8" stroke-width="1.4"/>
  <text x="220" y="116" text-anchor="middle" font-size="28" font-family={FONT!r}>{icon}</text>
  <!-- Floating notes -->
  <text x="116" y="114" font-size="26" fill="{accent}" opacity="0.7" font-family={FONT!r}>♪</text>
  <text x="312" y="102" font-size="28" fill="{accent}" opacity="0.7" font-family={FONT!r}>♫</text>
  <!-- Bottom plate -->
  <rect x="20" y="178" width="404" height="58" rx="13" fill="{accent}" opacity="0.1"/>
  <rect x="18" y="176" width="404" height="58" rx="13" fill="#FFFDF8" fill-opacity="0.96" stroke="{accent}" stroke-width="1.2" stroke-opacity="0.38"/>
  <text x="220" y="200" text-anchor="middle" font-size="15.5" font-weight="800" fill="#1F2937" font-family={FONT!r}>《{name}》</text>
  <text x="220" y="221" text-anchor="middle" font-size="11.5" font-weight="600" fill="#5D6475" font-family={FONT!r}>🎼 {composer}</text>
</svg>
'''


def render_craft_svg(c: dict) -> str:
    bg, band, accent, s_label = SEASON_CRAFT_THEMES.get(
        c.get("season", "spring"), ("#FFFBEB", "#FDE68A", "#D97706", "✂️ 亲子手作")
    )
    raw_title = c["title"]
    parts = raw_title.split(" ", 1)
    ico = escape(parts[0] if len(parts) > 1 else "🎨")
    name = escape(parts[1] if len(parts) > 1 else raw_title)
    mat = escape(c.get("material", "画纸与彩笔")[:22])
    age = escape(str(c.get("age", "3+")))
    cid = escape(c["id"].upper())
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 250" width="440" height="250" role="img" aria-label="{name}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="{band}"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="18%" cy="16%" r="68%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="3" y="3" width="434" height="244" rx="20" fill="url(#bg)" stroke="{accent}" stroke-width="1.8" stroke-opacity="0.48"/>
  <rect x="4" y="4" width="432" height="242" rx="19" fill="url(#sunGlow)"/>
  <rect x="10" y="10" width="420" height="230" rx="15" fill="none" stroke="#FFFFFF" stroke-width="1.2" stroke-opacity="0.65"/>
  <!-- Art easel / canvas card -->
  <rect x="139" y="51" width="168" height="114" rx="16" fill="{accent}" opacity="0.12"/>
  <rect x="136" y="48" width="168" height="114" rx="16" fill="#FFFDF8" stroke="{accent}" stroke-width="2.1" stroke-dasharray="6 4"/>
  <text x="220" y="120" text-anchor="middle" font-size="52" font-family={FONT!r}>{ico}</text>
  <!-- Paint palette dots with soft specular highlight -->
  <circle cx="62" cy="96" r="10" fill="#EF4444" opacity="0.82"/><circle cx="59" cy="93" r="3" fill="#FFF" opacity="0.75"/>
  <circle cx="84" cy="120" r="9" fill="#F59E0B" opacity="0.86"/><circle cx="81" cy="117" r="2.6" fill="#FFF" opacity="0.75"/>
  <circle cx="64" cy="142" r="8" fill="#3B82F6" opacity="0.82"/><circle cx="61.5" cy="139.5" r="2.3" fill="#FFF" opacity="0.75"/>
  <circle cx="376" cy="96" r="10" fill="#10B981" opacity="0.82"/><circle cx="373" cy="93" r="3" fill="#FFF" opacity="0.75"/>
  <circle cx="356" cy="122" r="9" fill="#8B5CF6" opacity="0.82"/><circle cx="353" cy="119" r="2.6" fill="#FFF" opacity="0.75"/>
  <!-- Top badges -->
  <rect x="18" y="16" width="116" height="26" rx="13" fill="#FFFDF8" stroke="{accent}" stroke-width="1.3"/>
  <text x="76" y="33" text-anchor="middle" font-size="11.5" font-weight="700" fill="{accent}" font-family={FONT!r}>{s_label}</text>
  <rect x="318" y="16" width="104" height="26" rx="13" fill="{accent}"/>
  <text x="370" y="33" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFDF8" font-family={FONT!r}>{cid} · 👶 {age}</text>
  <!-- Bottom plate -->
  <rect x="20" y="178" width="404" height="58" rx="13" fill="{accent}" opacity="0.1"/>
  <rect x="18" y="176" width="404" height="58" rx="13" fill="#FFFDF8" fill-opacity="0.96" stroke="{accent}" stroke-width="1.2" stroke-opacity="0.38"/>
  <text x="220" y="200" text-anchor="middle" font-size="16" font-weight="800" fill="#1F2937" font-family={FONT!r}>{name}</text>
  <text x="220" y="221" text-anchor="middle" font-size="11.5" font-weight="600" fill="#5D6475" font-family={FONT!r}>🧰 材料：{mat}</text>
</svg>
'''


def build_all_cards(check: bool = False) -> list[str]:
    arts = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    jobs: list[tuple[str, str]] = []
    for m in arts.get("music", []):
        jobs.append((f"music-{m['id']}.svg", render_music_svg(m)))
    for c in arts.get("crafts", []):
        jobs.append((f"craft-{c['id']}.svg", render_craft_svg(c)))

    stale: list[str] = []
    for fname, svg in jobs:
        dest = CARDS_DIR / fname
        if check:
            if not dest.exists() or dest.read_text(encoding="utf-8") != svg:
                stale.append(fname)
        else:
            dest.write_text(svg, encoding="utf-8")
    return stale


if __name__ == "__main__":
    import argparse
    import sys

    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    bad = build_all_cards(check=args.check)
    if bad:
        print("CARD SVG STALE:", ", ".join(bad[:10]), file=sys.stderr)
        sys.exit(1)
    print("OK: 72 art-music card SVGs verified.")
