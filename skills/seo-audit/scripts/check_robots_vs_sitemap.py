#!/usr/bin/env python3
"""
check_robots_vs_sitemap.py — находит конфликты между robots.txt и URL в sitemap.

Usage:
    check_robots_vs_sitemap.py <robots.txt> <sitemap.json>

<sitemap.json> — выход parse_sitemap.py.

Output: JSON со списком конфликтов по каждому User-agent блоку.
"""

import sys
import re
import json
import fnmatch
from pathlib import Path
from urllib.parse import urlparse


def parse_robots(text):
    """Возвращает список блоков. Сохраняет номера строк."""
    lines = text.split('\n')
    blocks = []
    current = None

    for i, raw in enumerate(lines, start=1):
        line = raw.split('#', 1)[0].strip()
        if not line:
            continue
        if ':' not in line:
            continue
        directive, _, value = line.partition(':')
        directive = directive.strip().lower()
        value = value.strip()

        if directive == 'user-agent':
            if current is not None:
                blocks.append(current)
            current = {
                "user_agent": value,
                "start_line": i,
                "end_line": i,
                "disallow": [],
                "allow": [],
                "clean_param": [],
                "sitemap": [],
                "other": []
            }
        else:
            if current is None:
                current = {"user_agent": "_global_", "start_line": i, "end_line": i,
                           "disallow": [], "allow": [], "clean_param": [], "sitemap": [], "other": []}
            current["end_line"] = i
            if directive == 'disallow':
                current["disallow"].append({"line": i, "value": value})
            elif directive == 'allow':
                current["allow"].append({"line": i, "value": value})
            elif directive == 'clean-param':
                current["clean_param"].append({"line": i, "value": value})
            elif directive == 'sitemap':
                current["sitemap"].append({"line": i, "value": value})
            else:
                current["other"].append({"line": i, "directive": directive, "value": value})

    if current is not None:
        blocks.append(current)

    return blocks


def matches_disallow(url_path, pattern):
    """
    Простая реализация Google/Yandex robots.txt matching.
    pattern может содержать * и заканчиваться на $.
    """
    if not pattern:
        return False  # пустой Disallow ничего не запрещает

    # Anchored at end?
    anchored_end = pattern.endswith('$')
    if anchored_end:
        pattern = pattern[:-1]

    # Convert glob to regex: * → .*
    # Robots * matches any sequence of characters
    regex = re.escape(pattern).replace(r'\*', '.*')
    if anchored_end:
        regex = '^' + regex + '$'
    else:
        regex = '^' + regex
    return re.search(regex, url_path) is not None


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)

    robots_text = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
    sitemap_data = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))

    blocks = parse_robots(robots_text)
    all_urls = sitemap_data.get('all_urls', [])

    conflicts = []
    sitemap_directives = []

    # Дубли внутри блоков
    duplicates_within = []
    for b in blocks:
        seen = {}
        for d in b["disallow"]:
            if d["value"] in seen:
                duplicates_within.append({
                    "user_agent": b["user_agent"],
                    "value": d["value"],
                    "lines": [seen[d["value"]], d["line"]]
                })
            else:
                seen[d["value"]] = d["line"]

    # Конфликты Disallow vs sitemap
    for b in blocks:
        for d in b["disallow"]:
            matching = []
            for u in all_urls:
                path = urlparse(u).path
                # учесть allow-overrides
                blocked = matches_disallow(path, d["value"])
                if blocked:
                    # проверить, нет ли более специфичного allow
                    allowed_by = None
                    for a in b["allow"]:
                        if matches_disallow(path, a["value"]) and len(a["value"]) > len(d["value"]):
                            allowed_by = a
                            break
                    if not allowed_by:
                        matching.append(u)
            if matching:
                conflicts.append({
                    "user_agent": b["user_agent"],
                    "disallow_line": d["line"],
                    "disallow_pattern": d["value"],
                    "matching_urls_count": len(matching),
                    "matching_urls_sample": matching[:5],
                    "matching_urls_all": matching
                })
        for s in b.get("sitemap", []):
            sitemap_directives.append({"line": s["line"], "value": s["value"], "block_user_agent": b["user_agent"]})

    # Анализ Clean-param
    clean_param_issues = []
    for b in blocks:
        for cp in b["clean_param"]:
            v = cp["value"]
            issues = []
            if v.endswith('&'):
                issues.append("trailing_ampersand")
            if '&&' in v:
                issues.append("double_ampersand")
            if not v.strip():
                issues.append("empty")
            clean_param_issues.append({
                "user_agent": b["user_agent"],
                "line": cp["line"],
                "value": v,
                "issues": issues
            })

    out = {
        "blocks": [
            {
                "user_agent": b["user_agent"],
                "lines": [b["start_line"], b["end_line"]],
                "disallow_count": len(b["disallow"]),
                "allow_count": len(b["allow"]),
                "disallow": b["disallow"],
                "allow": b["allow"],
            }
            for b in blocks
        ],
        "sitemap_directives": sitemap_directives,
        "sitemap_directive_present": len(sitemap_directives) > 0,
        "duplicates_within_blocks": duplicates_within,
        "conflicts_disallow_vs_sitemap": conflicts,
        "clean_param_analysis": clean_param_issues
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
