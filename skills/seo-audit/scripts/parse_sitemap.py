#!/usr/bin/env python3
"""
parse_sitemap.py — рекурсивный парсинг XML-sitemap.

Usage:
    parse_sitemap.py <file_or_url> [--recurse] [--download-to DIR]

Output: JSON {sitemaps: {name: {urls: [...], lastmods: {...}}}, totals: {...}}
"""

import sys
import re
import json
import urllib.request
from pathlib import Path
from urllib.parse import urlparse


def fetch(src):
    if src.startswith(('http://', 'https://')):
        req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.read().decode('utf-8', errors='replace'), src
    else:
        p = Path(src)
        return p.read_text(encoding='utf-8', errors='replace'), str(p)


def parse_xml(content):
    """Простой regex-парсер. Не для враждебных XML, для обычных Yoast/standard sitemap."""
    is_index = '<sitemapindex' in content
    entries = []
    for m in re.finditer(r'<(url|sitemap)\b[^>]*>(.*?)</\1>', content, re.IGNORECASE | re.DOTALL):
        block = m.group(2)
        loc_m = re.search(r'<loc>([^<]+)</loc>', block)
        lastmod_m = re.search(r'<lastmod>([^<]+)</lastmod>', block)
        if loc_m:
            entries.append({
                "loc": loc_m.group(1).strip(),
                "lastmod": lastmod_m.group(1).strip() if lastmod_m else None
            })
    return is_index, entries


def safe_filename_from_url(url):
    p = urlparse(url)
    name = p.path.strip('/').replace('/', '_') or 'sitemap'
    if not name.endswith('.xml'):
        name += '.xml'
    return name


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__, file=sys.stderr)
        sys.exit(2)

    src = args[0]
    recurse = '--recurse' in args
    download_to = None
    if '--download-to' in args:
        download_to = Path(args[args.index('--download-to') + 1])
        download_to.mkdir(parents=True, exist_ok=True)

    sitemaps = {}
    visited = set()
    queue = [src]

    while queue:
        cur = queue.pop(0)
        if cur in visited:
            continue
        visited.add(cur)
        try:
            content, source = fetch(cur)
        except Exception as e:
            sitemaps[cur] = {"error": str(e)}
            continue

        if download_to and cur.startswith(('http://', 'https://')):
            fn = safe_filename_from_url(cur)
            (download_to / fn).write_text(content, encoding='utf-8')

        is_index, entries = parse_xml(content)
        key = cur if cur.startswith('http') else Path(cur).name

        if is_index:
            sitemaps[key] = {
                "type": "index",
                "child_sitemaps": [{"loc": e["loc"], "lastmod": e["lastmod"]} for e in entries],
                "child_count": len(entries)
            }
            if recurse:
                for e in entries:
                    queue.append(e["loc"])
        else:
            lastmods = [e["lastmod"] for e in entries if e["lastmod"]]
            without_lastmod = [e["loc"] for e in entries if not e["lastmod"]]
            sitemaps[key] = {
                "type": "urlset",
                "url_count": len(entries),
                "urls": entries,
                "lastmod_min": min(lastmods) if lastmods else None,
                "lastmod_max": max(lastmods) if lastmods else None,
                "without_lastmod_count": len(without_lastmod),
                "without_lastmod_urls": without_lastmod
            }

    # Totals
    all_urls = set()
    for sm in sitemaps.values():
        if sm.get("type") == "urlset":
            for u in sm.get("urls", []):
                all_urls.add(u["loc"])

    out = {
        "input": src,
        "sitemaps": sitemaps,
        "totals": {
            "unique_urls": len(all_urls),
            "sitemaps_processed": len(sitemaps),
        },
        "all_urls": sorted(all_urls)
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
