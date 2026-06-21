#!/usr/bin/env python3
"""
url_picker.py — отбор репрезентативного набора URL для per-page анализа.

Usage:
    url_picker.py <sitemap.json> --profile <quick|standard|deep>

<sitemap.json> — выход parse_sitemap.py.

Output: JSON со списком отобранных URL и их «ролей».
"""

import sys
import json
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse


PROFILE_LIMITS = {
    "quick": 1,
    "standard": 12,
    "deep": 50,
}


def segments(url):
    p = urlparse(url).path.strip('/')
    return p.split('/') if p else []


def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)

    data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    profile = "standard"
    if "--profile" in sys.argv:
        profile = sys.argv[sys.argv.index("--profile") + 1]

    limit = PROFILE_LIMITS.get(profile, 12)
    all_urls = data.get("all_urls", [])
    if not all_urls:
        print(json.dumps({"error": "no URLs in sitemap"}))
        sys.exit(2)

    # Найти главную (URL с пустым path или path == '/')
    by_segs = {u: segments(u) for u in all_urls}
    main_candidates = [u for u, s in by_segs.items() if not s]
    main_url = main_candidates[0] if main_candidates else None

    # Сгруппировать по корневому сегменту
    by_root = defaultdict(list)
    for u, s in by_segs.items():
        if s:
            by_root[s[0]].append(u)

    selected = []

    # 1. Главная
    if main_url:
        selected.append({"url": main_url, "role": "main", "level": 0})

    if profile == "quick":
        out = {"profile": profile, "selected": selected, "total": len(selected)}
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return

    # 2. Все URL первого уровня
    level_1 = sorted([u for u, s in by_segs.items() if len(s) == 1], key=lambda x: by_segs[x][0])
    for u in level_1:
        if len(selected) >= limit:
            break
        role = "section-root"
        slug = by_segs[u][0]
        if slug in ('blog', 'cases', 'articles', 'news'):
            role = "listing"
        elif slug in ('kontakty', 'contacts', 'contact', 'about', 'o-nas'):
            role = "info"
        elif 'privacy' in slug or 'policy' in slug or 'terms' in slug or 'soglasie' in slug:
            role = "legal"
        selected.append({"url": u, "role": role, "level": 1})

    # 3. Топ-3 толстых раздела — взять 1 представителя из каждого
    if profile in ('standard', 'deep'):
        roots_by_size = sorted(by_root.items(), key=lambda x: -len(x[1]))[:5]
        for root, urls in roots_by_size:
            if len(selected) >= limit:
                break
            # Найти подкатегорию-представителя (с большим числом потомков)
            children = defaultdict(list)
            for u in urls:
                s = by_segs[u]
                if len(s) >= 2:
                    children[s[1]].append(u)
            if children:
                # Самая толстая подкатегория
                top_child = max(children.items(), key=lambda x: len(x[1]))
                child_root_url = next((u for u in top_child[1] if len(by_segs[u]) == 2), None)
                if child_root_url and child_root_url not in [s["url"] for s in selected]:
                    selected.append({
                        "url": child_root_url,
                        "role": f"thick-section-example",
                        "level": 2
                    })

    # 4. Для deep — sampling 5–10% из каждого корня
    if profile == 'deep':
        for root, urls in by_root.items():
            if len(selected) >= limit:
                break
            n_sample = max(1, len(urls) // 20)  # ~5%
            already = set(s["url"] for s in selected)
            sampled = [u for u in urls if u not in already][:n_sample]
            for u in sampled:
                if len(selected) >= limit:
                    break
                selected.append({"url": u, "role": "deep-sample", "level": len(by_segs[u])})

    # Финальный лимит
    selected = selected[:limit]

    out = {
        "profile": profile,
        "limit": limit,
        "selected": selected,
        "total": len(selected),
        "rationale": f"Profile={profile}: главная + URL 1-го уровня + представители толстых разделов" + (" + sampling" if profile == 'deep' else "")
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
