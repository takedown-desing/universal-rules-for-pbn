#!/usr/bin/env python3
"""
build_url_tree.py — строит дерево URL по path-сегментам.

Usage:
    build_url_tree.py < urls.txt
    cat urls.txt | build_url_tree.py
    parse_sitemap.py site --recurse | jq -r '.all_urls[]' | build_url_tree.py

Output: JSON со структурой дерева, статистикой глубины, сиротами, толстыми узлами.
"""

import sys
import json
from collections import Counter, defaultdict
from urllib.parse import urlparse


def segments(url):
    p = urlparse(url).path.strip('/')
    return p.split('/') if p else []


def main():
    urls = sorted(set(line.strip() for line in sys.stdin if line.strip()))
    if not urls:
        print(json.dumps({"error": "no URLs on stdin"}))
        sys.exit(2)

    url_set = set(urls)
    url_segs = {u: segments(u) for u in urls}

    # Глубина
    depth_count = Counter(len(s) for s in url_segs.values())
    max_depth = max(depth_count) if depth_count else 0

    # Дерево
    tree = {"_url": None, "_children": {}}
    for u, segs in url_segs.items():
        if not segs:
            tree["_url"] = u
            continue
        cur = tree
        for s in segs:
            cur = cur["_children"].setdefault(s, {"_url": None, "_children": {}})
        cur["_url"] = u

    # Подсчёт descendants для каждого узла
    def count_descendants(node):
        n = len(node["_children"])
        for child in node["_children"].values():
            n += count_descendants(child)
        return n

    # Уровни 1
    level_1 = sorted(tree["_children"].keys())
    level_1_info = []
    for k in level_1:
        node = tree["_children"][k]
        level_1_info.append({
            "path": "/" + k + "/",
            "is_url_in_sitemap": node["_url"] is not None,
            "direct_children": len(node["_children"]),
            "descendants": count_descendants(node)
        })

    # Толстые ветки
    thickest = sorted(level_1_info, key=lambda x: -x["descendants"])[:10]

    # Уровень 2 — самые толстые
    thickest_l2 = []
    for k1, n1 in tree["_children"].items():
        for k2, n2 in n1["_children"].items():
            if n2["_children"]:
                thickest_l2.append({
                    "path": f"/{k1}/{k2}/",
                    "direct_children": len(n2["_children"]),
                    "descendants": count_descendants(n2)
                })
    thickest_l2.sort(key=lambda x: -x["direct_children"])

    # Тонкие узлы: 1 ребёнок
    thin_nodes = []
    for k1, n1 in tree["_children"].items():
        for k2, n2 in n1["_children"].items():
            if len(n2["_children"]) == 1:
                child_key = list(n2["_children"].keys())[0]
                thin_nodes.append({
                    "path": f"/{k1}/{k2}/",
                    "child": f"/{child_key}/"
                })

    # Сироты: parent path не в карте
    orphans_by_parent = defaultdict(list)
    for u, segs in url_segs.items():
        if len(segs) <= 1:
            continue
        # parent = всё кроме последнего сегмента
        parent_path = '/'.join(segs[:-1])
        host = urlparse(u).scheme + '://' + urlparse(u).netloc + '/'
        parent_url = host + parent_path
        # учесть варианты со слешем и без
        if parent_url not in url_set and (parent_url + '/') not in url_set and (parent_url.rstrip('/')) not in url_set:
            orphans_by_parent[parent_url].append(u)

    orphans = [{"missing_parent": p, "children_count": len(kids), "children_sample": kids[:3]}
               for p, kids in sorted(orphans_by_parent.items(), key=lambda x: -len(x[1]))]

    # Одинаковый slug в разных корнях
    slug_to_parents = defaultdict(list)
    for u, segs in url_segs.items():
        if len(segs) >= 2:
            slug_to_parents[segs[-1]].append('/' + '/'.join(segs[:-1]) + '/' + segs[-1] + '/')
    same_slug = []
    for slug, paths in slug_to_parents.items():
        unique_parents = set(p.rsplit('/', 2)[0] for p in paths)
        if len(unique_parents) > 1:
            same_slug.append({"slug": slug, "paths": sorted(set(paths))})

    out = {
        "total_urls": len(urls),
        "max_depth": max_depth,
        "depth_distribution": dict(sorted(depth_count.items())),
        "level_1_summary": level_1_info,
        "thickest_branches": thickest,
        "thickest_level_2": thickest_l2[:10],
        "thin_nodes_one_child": thin_nodes,
        "orphans": orphans,
        "same_slug_different_roots": same_slug,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
