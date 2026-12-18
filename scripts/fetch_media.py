#!/usr/bin/env python3
"""
fetch_media.py — Color-Filtered Pexels & Pixabay Stock Photo Fetcher (0 Cost)
Reads API keys from environment variables (PEXELS_API_KEY / PIXABAY_API_KEY)
or an untracked local file: ./keys.local.json

Usage:
  python scripts/fetch_media.py pexels --query "minimalist retail shop" --color "#F5F1E8" --orientation landscape --limit 5 --out-dir ./remotion-app/public/sample_assets
  python scripts/fetch_media.py pixabay --query "calculator desk minimal" --colors "white,yellow" --limit 5 --out-dir ./remotion-app/public/sample_assets
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCAL_KEYS = ROOT / "keys.local.json"


def load_key(name: str) -> str:
    val = os.environ.get(name, "").strip()
    if val:
        return val
    if LOCAL_KEYS.exists():
        try:
            return str(json.loads(LOCAL_KEYS.read_text(encoding="utf-8-sig")).get(name, "")).strip()
        except Exception:
            return ""
    return ""


def get_json(url: str, headers: dict | None = None) -> dict:
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "MascotExplainerStudio/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "MascotExplainerStudio/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        dest.write_bytes(resp.read())


def search_pexels(query: str, color: str, orientation: str, limit: int, out_dir: str) -> None:
    key = load_key("PEXELS_API_KEY")
    if not key:
        print(json.dumps({"status": "MISSING_KEY", "message": "Set PEXELS_API_KEY env var or keys.local.json (free at https://www.pexels.com/api/)."}, indent=2))
        sys.exit(2)
    params = {"query": query, "per_page": min(max(limit, 1), 20)}
    if orientation in ("portrait", "landscape", "square"):
        params["orientation"] = orientation
    if color:
        params["color"] = color.lstrip("#")
    data = get_json("https://api.pexels.com/v1/search?" + urllib.parse.urlencode(params), {"Authorization": key, "User-Agent": "MascotExplainerStudio/1.0"})
    out_p = Path(out_dir) if out_dir else None
    if out_p:
        out_p.mkdir(parents=True, exist_ok=True)
    items = []
    for i, ph in enumerate(data.get("photos", []), 1):
        u = ph.get("src", {}).get("large2x") or ph.get("src", {}).get("large")
        local = ""
        if out_p and u:
            dest = out_p / f"pexels_{i:02d}_{ph.get('id')}.jpg"
            download(u, dest)
            local = str(dest)
        items.append({"id": ph.get("id"), "avg_color": ph.get("avg_color"), "alt": ph.get("alt", ""), "url": u, "local_file": local})
    print(json.dumps({"provider": "pexels", "count": len(items), "items": items}, ensure_ascii=False, indent=2))


def search_pixabay(query: str, colors: str, orientation: str, limit: int, out_dir: str) -> None:
    key = load_key("PIXABAY_API_KEY")
    if not key:
        print(json.dumps({"status": "MISSING_KEY", "message": "Set PIXABAY_API_KEY env var or keys.local.json (free at https://pixabay.com/api/docs/)."}, indent=2))
        sys.exit(2)
    params = {"key": key, "q": query, "image_type": "photo", "safesearch": "true", "per_page": min(max(limit, 3), 20)}
    if orientation in ("portrait", "vertical"):
        params["orientation"] = "vertical"
    elif orientation in ("landscape", "horizontal"):
        params["orientation"] = "horizontal"
    if colors:
        params["colors"] = colors
    data = get_json("https://pixabay.com/api/?" + urllib.parse.urlencode(params))
    out_p = Path(out_dir) if out_dir else None
    if out_p:
        out_p.mkdir(parents=True, exist_ok=True)
    items = []
    for i, hit in enumerate(data.get("hits", [])[:limit], 1):
        u = hit.get("largeImageURL") or hit.get("webformatURL")
        local = ""
        if out_p and u:
            dest = out_p / f"pixabay_{i:02d}_{hit.get('id')}.jpg"
            download(u, dest)
            local = str(dest)
        items.append({"id": hit.get("id"), "tags": hit.get("tags", ""), "url": u, "local_file": local})
    print(json.dumps({"provider": "pixabay", "count": len(items), "items": items}, ensure_ascii=False, indent=2))


def search_openverse(query: str, media_type: str, limit: int, out_dir: str) -> None:
    """Zero-key, zero-CAPTCHA commercial-safe search via Openverse API (images or audio)."""
    ep = "audio" if media_type == "audio" else "images"
    params = {"q": query, "license_type": "commercial", "page_size": min(max(limit, 1), 20)}
    if ep == "audio":
        params["duration"] = "short,medium"
    data = get_json(f"https://api.openverse.org/v1/{ep}/?" + urllib.parse.urlencode(params), {"User-Agent": "MascotExplainerStudio/3.8"})
    out_p = Path(out_dir) if out_dir else None
    if out_p:
        out_p.mkdir(parents=True, exist_ok=True)
    items = []
    ext = "mp3" if ep == "audio" else "jpg"
    for i, r in enumerate(data.get("results", [])[:limit], 1):
        u = r.get("url")
        local = ""
        if out_p and u:
            safe_id = str(r.get("id", i))[:12]
            dest = out_p / f"openverse_{i:02d}_{safe_id}.{ext}"
            try:
                download(u, dest)
                local = str(dest)
            except Exception:
                local = ""
        items.append({"id": r.get("id"), "title": r.get("title", ""), "license": r.get("license", ""), "url": u, "local_file": local})
    print(json.dumps({"provider": f"openverse-{ep}", "count": len(items), "items": items}, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Color-filtered Pexels, Pixabay & Openverse stock fetcher")
    sub = parser.add_subparsers(dest="provider", required=True)
    p1 = sub.add_parser("pexels")
    p1.add_argument("--query", required=True)
    p1.add_argument("--color", default="")
    p1.add_argument("--orientation", default="landscape")
    p1.add_argument("--limit", type=int, default=5)
    p1.add_argument("--out-dir", default="")
    p2 = sub.add_parser("pixabay")
    p2.add_argument("--query", required=True)
    p2.add_argument("--colors", default="")
    p2.add_argument("--orientation", default="landscape")
    p2.add_argument("--limit", type=int, default=5)
    p2.add_argument("--out-dir", default="")
    p3 = sub.add_parser("openverse")
    p3.add_argument("--query", required=True)
    p3.add_argument("--type", choices=("image", "audio"), default="image")
    p3.add_argument("--limit", type=int, default=5)
    p3.add_argument("--out-dir", default="")
    args = parser.parse_args()
    if args.provider == "pexels":
        search_pexels(args.query, args.color, args.orientation, args.limit, args.out_dir)
    elif args.provider == "pixabay":
        search_pixabay(args.query, args.colors, args.orientation, args.limit, args.out_dir)
    else:
        search_openverse(args.query, args.type, args.limit, args.out_dir)


if __name__ == "__main__":
    main()
