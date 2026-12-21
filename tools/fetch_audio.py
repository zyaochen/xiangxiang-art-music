#!/usr/bin/env python3
"""Fetch 36 open-licensed public-domain classical music clips (15s MP3) from Wikimedia Commons.

Each track is sourced from Commons with a strict allowlist license filter (CC0 / PD / CC BY / CC BY-SA),
then trimmed to exactly 15 seconds (libmp3lame 22050 Hz mono 48 kbps) for soft family listening.

All tracks are added to data/media_manifest.json under "music:<id>" and CREDITS.md is regenerated
with a second "music clips" attribution table.
"""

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
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTS_PATH = ROOT / "data" / "arts.json"
MANIFEST_PATH = ROOT / "data" / "media_manifest.json"
AUDIO_DIR = ROOT / "book" / "assets" / "audio"
CREDITS_PATH = ROOT / "CREDITS.md"

USER_AGENT = (
    "XiangxiangArtMusic/1.0 (https://github.com/zyaochen/xiangxiang-art-music; "
    "family kids art education; contact=https://github.com/zyaochen)"
)

DELAY_BETWEEN_CALLS = 1.4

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

AUDIO_EXT = (".ogg", ".oga", ".mp3", ".wav", ".flac", ".opus", ".m4a")
AUDIO_MIMES = (
    "audio/ogg",
    "audio/mpeg",
    "audio/wav",
    "audio/flac",
    "audio/opus",
    "audio/mp4",
    "audio/x-wav",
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


def fetch_bytes(url: str, retries: int = 4, max_bytes: int = 25_000_000) -> bytes:
    last_err: Exception | None = None
    for attempt in range(retries):
        time.sleep(DELAY_BETWEEN_CALLS)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=40) as resp:
                data = resp.read(max_bytes + 1)
                if len(data) > max_bytes:
                    raise RuntimeError(f"audio too large: {len(data)}")
                return data
        except NET_ERRORS as exc:
            last_err = exc
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError(f"Download failed: {last_err}")


def query_audio_file_info(file_title: str) -> dict | None:
    params = urllib.parse.urlencode(
        {
            "action": "query",
            "titles": file_title,
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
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
        mime = (info.get("mime") or "").lower()
        if mime not in AUDIO_MIMES and not any(
            mime.startswith(p) for p in ("audio/", "application/ogg")
        ):
            continue
        w = int(info.get("size", 0) or 0)
        if w < 30_000 or w > 25_000_000:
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
            "download_url": info.get("url"),
            "source_url": info.get("descriptionurl")
            or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(file_title)}",
            "license": lic or terms,
            "author": artist,
            "size_bytes": w,
        }
    return None


# Hand-verified stable Commons file titles for the most-famous classical music tracks.
# Used as instant fallback when wiki_query search returns nothing/429s.
CURATED_AUDIO_FILES: dict[str, str] = {
    "eine-kleine": "File:Mozart - Eine kleine Nachtmusik - 1. Allegro.ogg",
    "hummel-trumpet": "File:Clarke Trumpet Voluntary.ogg",
    "danube": 'File:"An der schönen, blauen Donau" performed by the U.S. Marine Band.mp3',
    # v3.0 additions
    "eine-kleine-andante": "File:Mozart - Serenade No. 13 for strings in G major, K. 525 - Romanze.ogg",
    "haydn-clock": "File:The Geneva Camerata - Haydn's Symphony No.101 in D major (The Clock), Hob.I-101 - II. Andante.ogg",
    "erhu-erquan": "File:二泉映月.ogg",
    "macdowell-wild-rose": "File:To A Wild Rose- Edward MacDowell (played by blackhat999).wav",
    "grieg-hall-mountain": "File:Musopen - In the Hall Of The Mountain King.ogg",
}


def search_commons_audio(item: dict) -> dict | None:
    """Search Commons by multiple fallbacks for an open-licensed audio file."""
    iid = item.get("id", "")
    if iid in CURATED_AUDIO_FILES:
        try:
            cand = query_audio_file_info(CURATED_AUDIO_FILES[iid])
        except NET_ERRORS:
            cand = None
        if cand:
            return cand
    name = item.get("name", "")
    composer = item.get("composer", "")
    # Strip age-facing suffixes in parens and honorifics
    import re as _re

    pure_name = _re.sub(r"（[^）]*）", "", name).strip()
    pure_name = _re.sub(r"\([^)]*\)", "", pure_name).strip()
    queries = [
        f"{composer} {pure_name}".strip(),
        item["wiki_query"],
        pure_name,
        composer,
    ]
    bad = (
        "spoken",
        "speech",
        "podcast",
        "audiodescription",
        "talk",
        "lecture",
        "news",
        "article",
        "voice",
    )
    for q in queries:
        if not q or len(q) < 3:
            continue
        params = urllib.parse.urlencode(
            {
                "action": "query",
                "list": "search",
                "srsearch": f"filetype:audio {q}",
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
            if not any(low.endswith(ext) for ext in AUDIO_EXT):
                continue
            try:
                cand = query_audio_file_info(title)
            except NET_ERRORS:
                cand = None
            if cand:
                return cand
    return None


def transcode_mp3(raw: bytes, dest: Path) -> tuple[int, str]:
    """Decode any audio bytes and trim to exactly 15 s mono 22 050 Hz 48 kbps MP3 via PyAV."""
    import av  # type: ignore

    src_buf = io.BytesIO(raw)
    with av.open(src_buf, mode="r") as in_container:
        stream = next((s for s in in_container.streams if s.type == "audio"), None)
        if stream is None:
            raise RuntimeError("no audio stream")
        frames = []
        total_sec = 0.0
        for packet in in_container.demux(stream):
            for frame in packet.decode():
                frames.append(frame)
                if frame.time is not None:
                    total_sec = max(total_sec, float(frame.time))
                if total_sec > 30.0:
                    break
            if total_sec > 30.0:
                break
        if not frames:
            raise RuntimeError("no decoded audio frames")
    dst_path = dest.with_suffix(".tmp.mp3")
    with av.open(str(dst_path), mode="w", format="mp3") as out_container:
        out_stream = out_container.add_stream("libmp3lame", rate=22050)
        out_stream.layout = "mono"
        # transcode
        start_sec = max(0.0, min(total_sec - 15.0, total_sec * 0.30))
        end_sec = start_sec + 15.0
        src_buf2 = io.BytesIO(raw)
        with av.open(src_buf2, mode="r") as in_container:
            stream = next(s for s in in_container.streams if s.type == "audio")
            try:
                in_container.seek(int(start_sec / stream.time_base), stream=stream)
            except (OSError, ValueError, ArithmeticError):
                in_container.seek(int(start_sec * 1_000_000), stream=stream)
            written = 0
            resampler = None
            for packet in in_container.demux(stream):
                for frame in packet.decode():
                    if resampler is None:
                        resampler_dict = {
                            "format": "s16",
                            "layout": "mono",
                            "rate": 22050,
                        }
                        resampler = av.audio.resampler.AudioResampler(**resampler_dict)
                    for rframe in resampler.resample(frame):
                        t = float(rframe.time or 0.0) + start_sec
                        if t > end_sec:
                            break
                        for p in out_stream.encode(rframe):
                            out_container.mux(p)
                            written += 1
                if end_sec is not None and written > 800:
                    break
            for p in out_stream.encode(None):
                out_container.mux(p)
    dst_path.replace(dest)
    data = dest.read_bytes()
    if len(data) < 10_000:
        raise RuntimeError(f"transcoded mp3 too small: {len(data)}")
    return len(data), hashlib.sha256(data).hexdigest()


def write_credits(arts_data: dict, manifest: dict) -> None:
    items = manifest.get("items", {})
    lines = [
        "# 名画与古典乐版权与开放许可署名清单（CREDITS）",
        "",
        "> 本馆全部 **48 幅人类公版传世名画 WebP** 与 **36 段公版/开放许可古典乐 15 秒 MP3** 均取自 Wikimedia Commons 开放许可，经本地统一装饰性装裱与 15 秒剪辑打包，无商用与裂图风险。",
        "",
        "| 编号 | 画作 | 艺术家 | 许可 | 作者/来源 | 原图页 |",
        "|---|---|---|---|---|---|",
    ]
    for p in arts_data.get("paintings", []):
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
    for mitem in arts_data.get("music", []):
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


def check_audio() -> int:
    arts = json.loads(ARTS_PATH.read_text(encoding="utf-8"))
    if not MANIFEST_PATH.exists():
        print("FAIL: missing data/media_manifest.json", file=sys.stderr)
        return 1
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    items = manifest.get("items", {})
    for m in arts.get("music", []):
        key = f"music:{m['id']}"
        if key not in items:
            print(f"FAIL: missing music manifest entry: {key}", file=sys.stderr)
            return 1
        audio = AUDIO_DIR / f"{m['id']}.mp3"
        if not audio.exists():
            print(f"FAIL: missing audio file: {audio}", file=sys.stderr)
            return 1
        raw = audio.read_bytes()
        if hashlib.sha256(raw).hexdigest() != items[key].get("sha256"):
            print(f"FAIL: sha256 mismatch for {key}", file=sys.stderr)
            return 1
    print(
        f"OK: {len(arts.get('music', []))} music clips verified ({len(items)} total manifest entries)."
    )
    return 0


def fetch_one(item: dict, existing: dict) -> tuple[str, dict | None, str]:
    iid = item["id"]
    key = f"music:{iid}"
    dest = AUDIO_DIR / f"{iid}.mp3"
    if key in existing and dest.exists():
        return key, existing[key], "cached"
    cand = search_commons_audio(item)
    if not cand:
        return key, None, "NOT FOUND"
    raw = fetch_bytes(cand["download_url"])
    size_b, sha = transcode_mp3(raw, dest)
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    rec = {
        "file": f"book/assets/audio/{iid}.mp3",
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
        return check_audio()

    arts = json.loads(ARTS_PATH.read_text(encoding="utf-8"))
    manifest = (
        json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        if MANIFEST_PATH.exists()
        else {"version": "1.0", "items": {}}
    )
    items = manifest.setdefault("items", {})

    targets = list(arts.get("music", []))
    missing = []
    for done, item in enumerate(targets, start=1):
        key, rec, msg = fetch_one(item, items)
        print(f"[{done}/{len(targets)}] {key}: {msg}", flush=True)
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
        print("MISSING MUSIC:", ", ".join(missing), file=sys.stderr)
        return 1
    return check_audio()


if __name__ == "__main__":
    raise SystemExit(main())
