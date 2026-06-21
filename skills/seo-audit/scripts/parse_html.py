#!/usr/bin/env python3
"""
parse_html.py — извлечение всех важных данных из HTML-страницы.

Usage:
    parse_html.py <file_or_url> [--section SECTION]

Sections:
    meta        — title, meta tags, og:*, twitter:*, canonical, robots, hreflang, viewport, favicon
    headings    — H1-H6 в DOM-порядке + проверки (template placeholders, повторы, иерархия)
    content     — <main> word count, ссылки, картинки, списки, таблицы
    schema      — JSON-LD, microdata, RDFa
    all         — всё (default)

Output: JSON в stdout.
"""

import sys
import re
import json
import html as html_lib
import urllib.request
from urllib.parse import urlparse
from pathlib import Path


def fetch(src):
    """Читает локальный файл или скачивает по URL."""
    if src.startswith(('http://', 'https://')):
        req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = r.read()
            try:
                return data.decode('utf-8'), src
            except UnicodeDecodeError:
                return data.decode('utf-8', errors='replace'), src
    else:
        p = Path(src)
        return p.read_text(encoding='utf-8', errors='replace'), str(p)


def find_first(pattern, text, flags=re.IGNORECASE | re.DOTALL):
    m = re.search(pattern, text, flags)
    return m.group(1).strip() if m else None


def find_all(pattern, text, flags=re.IGNORECASE | re.DOTALL):
    return re.findall(pattern, text, flags)


def get_attr(tag_html, attr):
    """Вытаскивает значение атрибута из тега <... attr="value" ...>."""
    m = re.search(r'\b' + re.escape(attr) + r'=["\']([^"\']*)["\']', tag_html, re.IGNORECASE)
    return m.group(1) if m else None


def clean_text(s):
    """HTML → plain text без тегов."""
    if s is None:
        return None
    s = re.sub(r'<[^>]+>', ' ', s)
    s = html_lib.unescape(s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def extract_head(html):
    m = re.search(r'<head[^>]*>(.*?)</head>', html, re.IGNORECASE | re.DOTALL)
    return m.group(1) if m else html


def parse_meta(html, source):
    head = extract_head(html)
    title_raw = find_first(r'<title[^>]*>(.*?)</title>', head)
    title = clean_text(title_raw)

    description = (find_first(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']', head)
                   or find_first(r'<meta[^>]+content=["\'](.*?)["\'][^>]+name=["\']description["\']', head))

    canonical = find_first(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']', head)
    robots = find_first(r'<meta[^>]+name=["\']robots["\'][^>]+content=["\']([^"\']+)["\']', head)

    def og(prop):
        return (find_first(r'<meta[^>]+property=["\']' + re.escape(prop) + r'["\'][^>]+content=["\'](.*?)["\']', head)
                or find_first(r'<meta[^>]+content=["\'](.*?)["\'][^>]+property=["\']' + re.escape(prop) + r'["\']', head))

    def tw(name):
        return (find_first(r'<meta[^>]+name=["\']' + re.escape(name) + r'["\'][^>]+content=["\'](.*?)["\']', head)
                or find_first(r'<meta[^>]+content=["\'](.*?)["\'][^>]+name=["\']' + re.escape(name) + r'["\']', head))

    hreflang = []
    for m in re.finditer(r'<link[^>]+rel=["\']alternate["\'][^>]+hreflang=["\']([^"\']+)["\'][^>]+href=["\']([^"\']+)["\']', head, re.IGNORECASE):
        hreflang.append({"lang": m.group(1), "href": m.group(2)})

    favicons = []
    for m in re.finditer(r'<link[^>]+rel=["\']([^"\']*icon[^"\']*)["\'][^>]*>', head, re.IGNORECASE):
        tag = m.group(0)
        favicons.append({
            "rel": m.group(1),
            "href": get_attr(tag, 'href'),
            "sizes": get_attr(tag, 'sizes'),
            "type": get_attr(tag, 'type')
        })

    viewport = find_first(r'<meta[^>]+name=["\']viewport["\'][^>]+content=["\']([^"\']+)["\']', head)

    return {
        "source": source,
        "title": {"value": title, "length": len(title) if title else 0},
        "description": {"value": description, "length": len(description) if description else 0,
                        "missing": description is None},
        "canonical": canonical,
        "robots": robots,
        "og": {
            "title": og('og:title'),
            "description": og('og:description'),
            "image": og('og:image'),
            "url": og('og:url'),
            "type": og('og:type'),
            "site_name": og('og:site_name'),
            "locale": og('og:locale'),
            "image_width": og('og:image:width'),
            "image_height": og('og:image:height'),
            "image_type": og('og:image:type'),
        },
        "twitter": {
            "card": tw('twitter:card'),
            "title": tw('twitter:title'),
            "description": tw('twitter:description'),
            "image": tw('twitter:image'),
            "site": tw('twitter:site'),
            "creator": tw('twitter:creator'),
        },
        "hreflang": hreflang,
        "viewport": viewport,
        "favicons": favicons,
    }


def parse_headings(html, source):
    headings = []
    for m in re.finditer(r'<(h[1-6])\b[^>]*>(.*?)</\1>', html, re.IGNORECASE | re.DOTALL):
        level = int(m.group(1)[1])
        text = clean_text(m.group(2))
        headings.append({"level": level, "text": text, "position": m.start()})

    h1_count = sum(1 for h in headings if h["level"] == 1)
    counts = {f"h{i}": sum(1 for h in headings if h["level"] == i) for i in range(1, 7)}

    # Iерархия: проверка пропусков
    skips = []
    prev = 0
    for i, h in enumerate(headings):
        if prev > 0 and h["level"] > prev + 1:
            skips.append({"index": i, "from": prev, "to": h["level"], "text": h["text"]})
        prev = h["level"]

    # Технические проблемы
    tech = []
    for h in headings:
        t = h["text"]
        if re.search(r'\$\{[^}]+\}', t) or re.search(r'\{\{[^}]+\}\}', t) or re.search(r'\{%[^%]+%\}', t):
            tech.append({"type": "template_placeholder", "level": h["level"], "text": t})
        if not t:
            tech.append({"type": "empty", "level": h["level"]})
        if '&nbsp;' in t or '&amp;' in t or '&lt;' in t:
            tech.append({"type": "html_entity", "level": h["level"], "text": t})

    # Повторы
    from collections import Counter
    text_counter = Counter((h["level"], h["text"]) for h in headings if h["text"])
    duplicates = [{"level": f"h{lvl}", "text": txt, "count": cnt}
                  for (lvl, txt), cnt in text_counter.items() if cnt > 1]

    return {
        "source": source,
        "h1_count": h1_count,
        "counts": counts,
        "level_skips": skips,
        "tech_issues": tech,
        "duplicate_headings": duplicates,
        "hierarchy_in_order": [{"level": h["level"], "text": h["text"]} for h in headings],
    }


def extract_main(html):
    """Достать <main> или fallback. Удалить вложенные служебные блоки."""
    m = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.IGNORECASE | re.DOTALL)
    if m:
        body, src = m.group(1), 'main'
    else:
        bm = re.search(r'<body\b[^>]*>(.*?)</body>', html, re.IGNORECASE | re.DOTALL)
        body, src = (bm.group(1) if bm else html), 'body'

    for tag in ('header', 'footer', 'nav', 'aside', 'script', 'style', 'noscript', 'svg', 'form', 'iframe'):
        body = re.sub(r'<' + tag + r'\b[^>]*>.*?</' + tag + r'>', ' ', body, flags=re.IGNORECASE | re.DOTALL)

    return body, src


def parse_content(html, source):
    main, container = extract_main(html)

    # Текст
    text = re.sub(r'<[^>]+>', ' ', main)
    text = html_lib.unescape(text)
    text = re.sub(r'\s+', ' ', text).strip()
    words = re.findall(r"[A-Za-zА-Яа-яЁё0-9]+(?:[\-'][A-Za-zА-Яа-яЁё0-9]+)*", text)

    # Структура
    counts = {f"h{i}": len(re.findall(r'<h' + str(i) + r'\b', main, re.IGNORECASE)) for i in range(1, 7)}
    ul = len(re.findall(r'<ul\b', main, re.IGNORECASE))
    ol = len(re.findall(r'<ol\b', main, re.IGNORECASE))
    li = len(re.findall(r'<li\b', main, re.IGNORECASE))
    tables = len(re.findall(r'<table\b', main, re.IGNORECASE))

    # Картинки
    imgs_data = []
    for m in re.finditer(r'<img\b[^>]*>', main, re.IGNORECASE):
        tag = m.group(0)
        src = get_attr(tag, 'src') or get_attr(tag, 'data-src') or ''
        alt = get_attr(tag, 'alt')
        imgs_data.append({"src": src, "alt": alt,
                          "width": get_attr(tag, 'width'), "height": get_attr(tag, 'height'),
                          "loading": get_attr(tag, 'loading')})

    from collections import Counter
    no_alt = [i for i in imgs_data if i["alt"] is None]
    empty_alt = [i for i in imgs_data if i["alt"] == '']
    filled = [i for i in imgs_data if i["alt"]]
    alt_counter = Counter([i["alt"] for i in filled])
    src_counter = Counter([i["src"] for i in imgs_data if i["src"]])

    # Ссылки
    host_in_html = ''
    canon = find_first(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']', html)
    if canon:
        host_in_html = urlparse(canon).netloc

    links = []
    for m in re.finditer(r'<a\s[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', main, re.IGNORECASE | re.DOTALL):
        href = m.group(1)
        anchor = clean_text(m.group(2))
        tag = m.group(0)
        rel = get_attr(tag, 'rel') or ''
        target = get_attr(tag, 'target') or ''

        if href.startswith('#'):
            kind = 'anchor'
        elif href.startswith(('mailto:', 'tel:', 'javascript:')):
            kind = 'mailto_tel_js'
        elif href.startswith('/') or (host_in_html and host_in_html in href):
            kind = 'internal'
        else:
            kind = 'external'
        links.append({"href": href, "anchor": anchor, "rel": rel, "target": target, "kind": kind})

    return {
        "source": source,
        "container": container,
        "word_count": len(words),
        "char_count_no_html": len(text),
        "headings_in_main": counts,
        "lists": {"ul": ul, "ol": ol, "li_total": li},
        "tables": tables,
        "images": {
            "total": len(imgs_data),
            "no_alt": len(no_alt),
            "empty_alt": len(empty_alt),
            "filled_alt": len(filled),
            "alt_duplicates": [{"alt": a, "count": c} for a, c in alt_counter.most_common() if c > 1],
            "src_duplicates": [{"src": s, "count": c} for s, c in src_counter.most_common() if c > 1],
            "no_alt_list": [{"src": i["src"]} for i in no_alt],
            "empty_alt_list": [{"src": i["src"]} for i in empty_alt],
        },
        "links": {
            "total": len(links),
            "internal": sum(1 for l in links if l["kind"] == 'internal'),
            "external": sum(1 for l in links if l["kind"] == 'external'),
            "anchor": sum(1 for l in links if l["kind"] == 'anchor'),
            "mailto_tel_js": sum(1 for l in links if l["kind"] == 'mailto_tel_js'),
            "external_without_nofollow": sum(1 for l in links if l["kind"] == 'external' and 'nofollow' not in l["rel"]),
            "internal_blank_without_noopener": sum(1 for l in links if l["kind"] == 'internal' and 'blank' in l["target"] and 'noopener' not in l["rel"]),
            "all": links,
        },
    }


def parse_schema(html, source):
    json_ld = []
    for i, m in enumerate(re.finditer(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.IGNORECASE | re.DOTALL)):
        raw = m.group(1).strip()
        try:
            data = json.loads(raw)
            valid = True
            err = None
        except json.JSONDecodeError as e:
            data = None
            valid = False
            err = str(e)
        ld_type = None
        if isinstance(data, dict):
            ld_type = data.get('@type')
        elif isinstance(data, list) and data and isinstance(data[0], dict):
            ld_type = [d.get('@type') for d in data if isinstance(d, dict)]
        json_ld.append({"index": i, "valid_json": valid, "type": ld_type, "error": err, "raw_size": len(raw)})

    microdata_types = list(set(re.findall(r'\bitemtype=["\']([^"\']+)["\']', html, re.IGNORECASE)))
    rdfa_types = list(set(re.findall(r'\btypeof=["\']([^"\']+)["\']', html, re.IGNORECASE)))

    return {
        "source": source,
        "json_ld": json_ld,
        "microdata_types": microdata_types,
        "rdfa_types": rdfa_types,
    }


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    src = args[0]
    section = 'all'
    if '--section' in args:
        section = args[args.index('--section') + 1]

    html, source = fetch(src)

    out = {"source": source}
    if section in ('meta', 'all'):
        out['meta'] = parse_meta(html, source)
    if section in ('headings', 'all'):
        out['headings'] = parse_headings(html, source)
    if section in ('content', 'all'):
        out['content'] = parse_content(html, source)
    if section in ('schema', 'all'):
        out['schema'] = parse_schema(html, source)

    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
