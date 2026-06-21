"""
_anonymize.py — заменяет конкретное имя Windows-пользователя на placeholder {user}
во всех .md и .html файлах ONBOARDING.

После запуска — рекомендуется перегенерировать onboarding-full.html:
    python3 _build_full.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent
OLD = "Администратор"
NEW = "{user}"

def anonymize_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    if OLD not in text:
        return 0
    count = text.count(OLD)
    new_text = text.replace(OLD, NEW)
    path.write_text(new_text, encoding="utf-8")
    return count

def main():
    targets = sorted(
        list(HERE.glob("*.md")) + list(HERE.glob("*.html"))
    )
    total = 0
    for p in targets:
        n = anonymize_file(p)
        if n:
            print(f"  {p.name:40s}  {n} replacements")
            total += n
    print(f"Total: {total} replacements in {sum(1 for p in targets if OLD not in p.read_text(encoding='utf-8')) or '?'}/{len(targets)} files")

if __name__ == "__main__":
    main()
