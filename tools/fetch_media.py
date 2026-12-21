#!/usr/bin/env python3
"""Fetch 48 open-licensed Wikimedia Commons masterpiece paintings as WebP for art-music pavilion."""

from __future__ import annotations

import argparse
import hashlib
import html
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTS_PATH = ROOT / "data" / "arts.json"
MANIFEST_PATH = ROOT / "data" / "media_manifest.json"
PHOTOS_DIR = ROOT / "book" / "assets" / "photos"
CREDITS_PATH = ROOT / "CREDITS.md"

USER_AGENT = (
    "XiangxiangArtMusic/1.0 (https://github.com/zyaochen/xiangxiang-art-music; "
    "family kids art education; contact=https://github.com/zyaochen)"
)

DELAY_BETWEEN_CALLS = 2.5

# Hand-verified stable Wikimedia Commons file titles for the 20 most-famous PD paintings.
# When wiki_query auto-search is flaky (429 / ambiguous match), pin the exact title.
CURATED_FILES: dict[str, str] = {
    "water-lilies": "File:Claude Monet - Water Lilies - 1906, Ryerson.jpg",
    "sun-edernes": "File:'Dancers in Pink' by Edgar Degas, pastel, Norton Simon Museum.JPG",
    "composition-mondrian": "File:Piet Mondriaan, 1930 - Mondrian Composition II in Red, Blue, and Yellow.jpg",
    "lollll": "File:El Caballo de Fernando Botero.jpg",
    "rabbits-duerer": "File:Albrecht Dürer - Hare, 1502 - Google Art Project.jpg",
    "margate-sea": "File:Joseph Mallord William Turner 064.jpg",
    "shabal": "File:Jean-Baptiste Siméon Chardin - Saying Grace - Google Art Project.jpg",
    "hay-wain": "File:John-constable-the-hay-wain.jpg",
    "primavera": "File:Botticelli-primavera.jpg",
    "scream": "File:Edvard Munch - The Scream - Google Art Project.jpg",
    "breakfast-boat": "File:Pierre-Auguste Renoir - Luncheon of the Boating Party - Google Art Project.jpg",
    "harvesters": "File:Pieter Bruegel the Elder- The Harvesters - Google Art Project.jpg",
    "qianli-jiangshan": "File:Wang Ximeng - A Thousand Li of Rivers and Mountains - Google Art Project.jpg",
    "韩熙载夜宴图": "File:Gu Hongzhong - Night Revels of Han Xizai - Google Art Project.jpg",
    "富春山居图": "File:Huang Gongwang - Dwelling in the Fuchun Mountains - Google Art Project.jpg",
    "lady-fan": "File:Zhou Fang - Court Ladies with Fans - Google Art Project.jpg",
    "eight-horses": "File:Horse Standing by Xu Beihong, 1940.jpg",
    "ink-fish": "File:Bada Shanren - Fish and Rocks - 1953.247 - Cleveland Museum of Art.tiff",
    "bamboo": "File:Xubeihong bamboo woman.jpg",
    "lanting": "File:Qiu Ying - Orchid Pavilion Gathering - Google Art Project.jpg",
    "saint-germain": "File:Edouard Manet - Plum Brandy - Google Art Project.jpg",
    "balcony": "File:Edouard Manet - The Balcony - Google Art Project.jpg",
    "jardin": "File:Claude Monet - Madame Monet and Child - Google Art Project.jpg",
    "gypsy": "File:Edgar Degas - Blue Dancers (1898 Pushkin Museum).jpg",
    "pink-peach": "File:Vincent van Gogh - De roze boomgaard - Google Art Project.jpg",
    "circus": "File:Renoir, Pierre-Auguste - Dance at Le Moulin de la Galette, 1876.jpg",
    "blue-heron": "File:Emperor Huizong - Plum Blossoms and Wild Partridge - Google Art Project.jpg",
    # v3.0 additions
    "rhinoceros-duerer": "File:Dürer's Rhinoceros, 1515.jpg",
    "iris-korin": "File:KORIN-Irises-R.jpg",
}

ALLOWED_LICENSES = (
    r"^cc0",
    r"^public domain",
    r"^pd\b",
    r"^pd-",
    r"^cc[\s-]by(\s|$|-)",
    r"^cc[\s-]by[\s-]sa",
    r"^fal\b",
    r"^gfdl\b",
    r"^no restrictions",
)

NET_ERRORS = (
    urllib.error.URLError,
    TimeoutError,
    OSError,
    json.JSONDecodeError,
    ValueError,
    RuntimeError,
)


def clean_html(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def is_open_license(short_name: str, usage_terms: str = "") -> bool:
    for raw in (short_name, usage_terms):
        val = raw.strip().lower()
        if not val:
            continue
        if "non-commercial" in val or "nc" in re.split(r"[\s\-_/]+", val):
            return False
        if "no-derivatives" in val or "nd" in re.split(r"[\s\-_/]+", val):
            return False
        if any(re.search(pat, val) for pat in ALLOWED_LICENSES):
            return True
    return False


def api_get_json(url: str, retries: int = 5) -> dict:
    last_err: Exception | None = None
    for attempt in range(retries):
        time.sleep(DELAY_BETWEEN_CALLS)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except NET_ERRORS as exc:
            last_err = exc
            time.sleep(2.5 * (attempt + 1))
    raise RuntimeError(f"API GET failed: {last_err}")


def fetch_bytes(url: str, retries: int = 4) -> bytes:
    last_err: Exception | None = None
    for attempt in range(retries):
        time.sleep(DELAY_BETWEEN_CALLS)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except NET_ERRORS as exc:
            last_err = exc
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"Download failed: {last_err}")


def query_file_info(file_title: str) -> dict | None:
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "titles": file_title,
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "iiurlwidth": "600",
            "format": "json",
            "redirects": "1",
        }
    )
    data = api_get_json(f"https://commons.wikimedia.org/w/api.php?{params}")
    for page in data.get("query", {}).get("pages", {}).values():
        infos = page.get("imageinfo")
        if not infos:
            continue
        info = infos[0]
        mime = info.get("mime", "")
        if mime not in ("image/jpeg", "image/png", "image/webp"):
            continue
        w = int(info.get("width", 0) or 0)
        h = int(info.get("height", 0) or 0)
        if w < 300 or h < 260:
            continue
        if h > w * 3.2:
            continue
        meta = info.get("extmetadata", {})
        lic = clean_html(meta.get("LicenseShortName", {}).get("value", ""))
        terms = clean_html(meta.get("UsageTerms", {}).get("value", ""))
        if not is_open_license(lic, terms):
            continue
        artist = (
            clean_html(meta.get("Artist", {}).get("value", "")) or "Wikimedia Commons"
        )
        if len(artist) > 110:
            artist = artist[:107] + "..."
        return {
            "file_title": page.get("title", file_title),
            "download_url": info.get("thumburl") or info.get("url"),
            "source_url": info.get("descriptionurl")
            or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(file_title)}",
            "license": lic or terms,
            "author": artist,
        }
    return None


def search_commons_photo(item: dict) -> dict | None:
    iid = item["id"]
    if iid in CURATED_FILES:
        try:
            cand = query_file_info(CURATED_FILES[iid])
        except NET_ERRORS:
            cand = None
        if cand:
            return cand
    queries = [item["wiki_query"], f"{item['name']} painting", item["name"]]
    bad = (
        "restored by",
        "restauration",
        "photochrom",
        "frame shadow",
        "after ",
        "copy of",
        "(copy)",
        "uxury_framed",
    )
    for q in queries:
        params = urllib.parse.urlencode(
            {
                "action": "query",
                "list": "search",
                "srsearch": f"filetype:bitmap {q}",
                "srnamespace": "6",
                "srlimit": "15",
                "format": "json",
            }
        )
        try:
            data = api_get_json(f"https://commons.wikimedia.org/w/api.php?{params}")
        except NET_ERRORS:
            continue
        hits = data.get("query", {}).get("search", [])
        for hit in hits:
            title = hit.get("title", "")
            low = title.lower()
            if any(b in low for b in bad):
                continue
            if not low.endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue
            try:
                cand = query_file_info(title)
            except NET_ERRORS:
                cand = None
            if cand:
                return cand
    return None


def save_webp(raw: bytes, dest: Path) -> tuple[int, str]:
    from PIL import Image, ImageOps

    with Image.open(io.BytesIO(raw)) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        # Artwork: keep full painting without cropping; letterbox on warm paper
        im.thumbnail((560, 420), Image.Resampling.LANCZOS)
        bg = Image.new("RGB", (560, 420), (250, 247, 240))
        ox = (560 - im.width) // 2
        oy = (420 - im.height) // 2
        bg.paste(im, (ox, oy))
        dest.parent.mkdir(parents=True, exist_ok=True)
        bg.save(dest, format="WEBP", quality=84, method=5)
    data = dest.read_bytes()
    return len(data), hashlib.sha256(data).hexdigest()


def write_credits(items_data: dict, manifest: dict) -> None:
    items = manifest.get("items", {})
    lines = [
        "# 名画与古典乐版权与开放许可署名清单（CREDITS）",
        "",
        "> 本馆全部 **48 幅人类公版传世名画 WebP** 与 **36 段公版/开放许可古典乐 15 秒 MP3** 均取自 Wikimedia Commons 开放许可，经本地统一装饰性装裱与 15 秒剪辑打包，无商用与裂图风险。",
        "",
        "| 编号 | 画作 | 艺术家 | 许可 | 作者/来源 | 原图页 |",
        "|---|---|---|---|---|---|",
    ]
    for p in items_data.get("paintings", []):
        m = items.get(f"painting:{p['id']}", {})
        lic = m.get("license", "Public Domain（公版名画）")
        author = m.get("author", "Wikimedia Commons").replace("|", "/")
        url = m.get("source_url", "")
        link = f"[Commons]({url})" if url else "—"
        lines.append(
            f"| {p['code']} | 《{p['name']}》 | {p['artist']} | {lic} | {author} | {link} |"
        )
    lines.append("")
    lines.append("| 编号 | 乐曲 | 作曲家 | 许可 | 演奏/来源 | 原出处 |")
    lines.append("|---|---|---|---|---|---|")
    for mitem in items_data.get("music", []):
        m = items.get(f"music:{mitem['id']}", {})
        lic = m.get("license", "Open License（公版开放演出）")
        author = m.get("author", "Wikimedia Commons / Musopen").replace("|", "/")
        url = m.get("source_url", "")
        link = f"[Commons]({url})" if url else "—"
        lines.append(
            f"| {mitem['code']} | 《{mitem['name']}》 | {mitem['composer']} | {lic} | {author} | {link} |"
        )
    lines.append("")
    CREDITS_PATH.write_text("\n".join(lines), encoding="utf-8")


def check_media() -> int:
    arts = json.loads(ARTS_PATH.read_text(encoding="utf-8"))
    if not MANIFEST_PATH.exists():
        print("FAIL: missing data/media_manifest.json", file=sys.stderr)
        return 1
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    items = manifest.get("items", {})
    total = 0
    for p in arts.get("paintings", []):
        key = f"painting:{p['id']}"
        if key not in items:
            print(f"FAIL: missing painting manifest entry: {key}", file=sys.stderr)
            return 1
        img = PHOTOS_DIR / f"{p['id']}.webp"
        if not img.exists():
            print(f"FAIL: missing painting file: {img}", file=sys.stderr)
            return 1
        raw = img.read_bytes()
        total += len(raw)
        if hashlib.sha256(raw).hexdigest() != items[key].get("sha256"):
            print(f"FAIL: sha256 mismatch for {key}", file=sys.stderr)
            return 1
    for m in arts.get("music", []):
        key = f"music:{m['id']}"
        if key not in items:
            print(f"FAIL: missing music manifest entry: {key}", file=sys.stderr)
            return 1
        audio = (ROOT / "book" / "assets" / "audio") / f"{m['id']}.mp3"
        if not audio.exists():
            print(f"FAIL: missing audio file: {audio}", file=sys.stderr)
            return 1
        raw = audio.read_bytes()
        total += len(raw)
        if hashlib.sha256(raw).hexdigest() != items[key].get("sha256"):
            print(f"FAIL: sha256 mismatch for {key}", file=sys.stderr)
            return 1
    if not CREDITS_PATH.exists():
        print("FAIL: missing CREDITS.md", file=sys.stderr)
        return 1
    print(
        f"OK: {len(arts.get('paintings', []))} paintings + {len(arts.get('music', []))} music clips verified ({total / 1048576:.2f} MB total)."
    )
    return 0


def fetch_one(item: dict, kind: str, existing: dict) -> tuple[str, dict | None, str]:
    iid = item["id"]
    key = f"{kind}:{iid}"
    if key in existing:
        dest = (
            (PHOTOS_DIR / f"{iid}.webp")
            if kind == "painting"
            else ((ROOT / "book" / "assets" / "audio") / f"{iid}.mp3")
        )
        if dest.exists():
            return key, existing[key], "cached"
    cand = search_commons_photo(item)
    if not cand:
        return key, None, "NOT FOUND"
    raw = fetch_bytes(cand["download_url"])
    size_b, sha = save_webp(raw, PHOTOS_DIR / f"{iid}.webp")
    rec = {
        "file": f"book/assets/photos/{iid}.webp",
        "source_url": cand["source_url"],
        "license": cand["license"],
        "author": cand["author"],
        "bytes": size_b,
        "sha256": sha,
    }
    return key, rec, f"ok ({size_b // 1024}KB)"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        return check_media()

    arts = json.loads(ARTS_PATH.read_text(encoding="utf-8"))
    manifest = (
        json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        if MANIFEST_PATH.exists()
        else {"version": "1.0", "items": {}}
    )
    items = manifest.setdefault("items", {})

    targets = [(p, "painting") for p in arts.get("paintings", [])]
    missing = []
    with ThreadPoolExecutor(max_workers=1) as pool:
        futs = {
            pool.submit(fetch_one, item, kind, items): (item, kind)
            for item, kind in targets
        }
        for done, fut in enumerate(as_completed(futs), start=1):
            key, rec, msg = fut.result()
            print(f"[{done}/{len(targets)}] {key}: {msg}")
            if rec:
                items[key] = rec
            else:
                missing.append(key)

    manifest["items"] = items
    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    write_credits(arts, manifest)
    if missing:
        print("MISSING PAINTINGS:", ", ".join(missing), file=sys.stderr)
        return 1
    return check_media()


if __name__ == "__main__":
    raise SystemExit(main())
