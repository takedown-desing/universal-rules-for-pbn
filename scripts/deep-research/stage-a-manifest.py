#!/usr/bin/env python3
"""Build CSV manifest of page briefs for Stage A deep-research runs.

Reads all research/briefs/*.md (minus _template.md), extracts:
- primary keyword (from **Primary:** `...` marker)
- up to 2 secondary keywords (from **Secondary:** `...`, `...` marker)
- inferred page type (from slug prefix)

Output to stdout as TAB-separated: slug<TAB>primary<TAB>sec1|sec2<TAB>page_type

Usage: python3 scripts/stage-a-manifest.py
"""
import os
import re
import sys

BRIEFS_DIR = 'research/briefs'
SKIP = {'_template.md'}

def infer_page_type(slug: str) -> str:
    if slug == 'home': return 'homepage'
    if slug == 'services-hub': return 'service hub'
    if slug.startswith('services-'): return 'service'
    if slug == 'cantons-hub': return 'cantonal hub'
    if slug.startswith('cantons-'): return 'cantonal landing'
    if slug == 'guides-hub': return 'guide hub'
    if slug.startswith('guides-'): return 'guide'
    if slug == 'specialised-hub': return 'specialised hub'
    if slug.startswith('specialised-'): return 'specialised niche'
    if slug.startswith('tools-'): return 'interactive tool'
    if slug in ('about', 'team', 'contact'): return 'brand'
    if slug == 'fees-and-process': return 'process'
    if slug == 'legal-pages': return 'legal'
    return 'other'

def extract_keywords(body: str) -> tuple[str, list[str]]:
    primary = ''
    secondaries: list[str] = []

    m_prim = re.search(r'\*\*Primary:?\*\*\s*[:\-]?\s*`([^`]+)`', body, re.IGNORECASE)
    if m_prim:
        primary = m_prim.group(1).strip()

    # Find a "Secondary" label and collect backtick-quoted terms from the same line / bullet
    m_sec_block = re.search(r'\*\*Secondary:?\*\*\s*[:\-]?\s*(.*?)(?:\n\n|\n\*\*|\n##|\Z)', body, re.IGNORECASE | re.DOTALL)
    if m_sec_block:
        secs = re.findall(r'`([^`]+)`', m_sec_block.group(1))
        secondaries = [s.strip() for s in secs][:3]

    return primary, secondaries

def main() -> int:
    if not os.path.isdir(BRIEFS_DIR):
        print(f'ERROR: {BRIEFS_DIR} not found', file=sys.stderr)
        return 1

    rows = []
    for fn in sorted(os.listdir(BRIEFS_DIR)):
        if not fn.endswith('.md') or fn in SKIP:
            continue
        slug = fn[:-3]
        path = os.path.join(BRIEFS_DIR, fn)
        with open(path, encoding='utf-8') as f:
            body = f.read()
        primary, secondaries = extract_keywords(body)
        page_type = infer_page_type(slug)
        sec_joined = '|'.join(secondaries)
        rows.append((slug, primary, sec_joined, page_type))

    # Emit
    for slug, primary, sec_joined, page_type in rows:
        print(f'{slug}\t{primary}\t{sec_joined}\t{page_type}')

    print(f'\n# {len(rows)} briefs indexed', file=sys.stderr)
    return 0

if __name__ == '__main__':
    sys.exit(main())
