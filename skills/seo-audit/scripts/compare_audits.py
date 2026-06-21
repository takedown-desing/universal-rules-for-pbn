#!/usr/bin/env python3
"""
compare_audits.py — diff двух аудитов по разделам P1/P2/P3.

Usage:
    compare_audits.py <previous.md> <current.md>

Извлекает строки таблиц из секций «Критичные», «Важные», «Рекомендации» и сравнивает по нечёткому ключу.

Output: JSON с разбиением на closed / new / unchanged.
"""

import sys
import re
import json
from pathlib import Path


SECTIONS = {
    "P1": [r"##\s+Критичн", r"##\s+P1\b"],
    "P2": [r"##\s+Важные", r"##\s+P2\b"],
    "P3": [r"##\s+Рекомендации", r"##\s+P3\b"],
}


def extract_section_rows(md, section_patterns):
    """Извлечь все строки таблиц markdown в указанной секции."""
    # Найти начало секции
    start = None
    for pat in section_patterns:
        m = re.search(pat, md, re.IGNORECASE)
        if m:
            start = m.start()
            break
    if start is None:
        return []

    # Конец секции — следующий ##  или EOF
    rest = md[start:]
    next_section = re.search(r'\n##\s+', rest[3:])
    if next_section:
        section_text = rest[:next_section.start() + 3]
    else:
        section_text = rest

    # Извлечь строки таблиц (начинаются с | и не являются разделителем ----)
    rows = []
    for line in section_text.split('\n'):
        line = line.strip()
        if line.startswith('|') and not re.match(r'^\|[\s\-|]+\|?\s*$', line):
            cells = [c.strip() for c in line.strip('|').split('|')]
            # Пропустить заголовок (если содержит «Проблема» / «Замечание» / «Что сделать»)
            if any(h in cells[0].lower() for h in ('проблема', 'замечание', 'что сделать', 'что нашёл', 'тег', 'элемент', 'url', 'раздел', '#')):
                continue
            rows.append(cells)
    return rows


def normalize_key(row):
    """Ключ для сравнения — первая ячейка, нормализованная."""
    if not row:
        return ""
    first = row[0]
    # Удалить inline-код, ссылки, спецсимволы; нижний регистр
    first = re.sub(r'`[^`]+`', '', first)
    first = re.sub(r'\[[^\]]+\]\([^)]+\)', '', first)
    first = re.sub(r'[^\w\sА-Яа-яёЁ]', ' ', first)
    first = re.sub(r'\s+', ' ', first).strip().lower()
    return first[:60]  # не очень длинный ключ — устойчивее к мелким изменениям


def diff_rows(prev_rows, curr_rows):
    prev_keys = {normalize_key(r): r for r in prev_rows if normalize_key(r)}
    curr_keys = {normalize_key(r): r for r in curr_rows if normalize_key(r)}

    closed = [prev_keys[k] for k in prev_keys if k not in curr_keys]
    new = [curr_keys[k] for k in curr_keys if k not in prev_keys]
    unchanged = [curr_keys[k] for k in curr_keys if k in prev_keys]

    def fmt(rows):
        return [r[0] if r else "" for r in rows]

    return {
        "closed": fmt(closed),
        "new": fmt(new),
        "unchanged": fmt(unchanged)
    }


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)

    prev = Path(sys.argv[1]).read_text(encoding='utf-8')
    curr = Path(sys.argv[2]).read_text(encoding='utf-8')

    diff = {}
    for label, patterns in SECTIONS.items():
        prev_rows = extract_section_rows(prev, patterns)
        curr_rows = extract_section_rows(curr, patterns)
        diff[label] = diff_rows(prev_rows, curr_rows)

    # Извлечь даты из имён файлов или содержимого
    prev_date_m = re.search(r'(\d{4}-\d{2}-\d{2})', sys.argv[1])
    curr_date_m = re.search(r'(\d{4}-\d{2}-\d{2})', sys.argv[2])

    summary_parts = []
    for label in ("P1", "P2", "P3"):
        d = diff[label]
        summary_parts.append(f"{label}: закрыто {len(d['closed'])}, новых {len(d['new'])}, без изм. {len(d['unchanged'])}")

    out = {
        "previous_audit_file": sys.argv[1],
        "previous_audit_date": prev_date_m.group(1) if prev_date_m else None,
        "current_audit_file": sys.argv[2],
        "current_audit_date": curr_date_m.group(1) if curr_date_m else None,
        "P1": diff["P1"],
        "P2": diff["P2"],
        "P3": diff["P3"],
        "summary": "; ".join(summary_parts)
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
