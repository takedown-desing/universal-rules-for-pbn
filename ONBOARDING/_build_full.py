"""
_build_full.py — собирает onboarding-full.html из 14 отдельных HTML файлов.

Стратегия:
- Читаем onboarding.css и onboarding.js → inline в head (self-contained file)
- Берём shared header + sidebar
- Из каждого NN-*.html извлекаем только <article>...</article>
- Оборачиваем каждый в <section id="NN-slug"> с якорной ссылкой в sidebar
- Пишем результат в onboarding-full.html
- Хранится в ту же ONBOARDING/ папку
"""

import re
import os
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "onboarding-full.html"

SECTIONS = [
    ("00-overview",              "00. Обзор студии"),
    ("01-machine-setup",         "01. Подготовка компьютера"),
    ("02-folder-structure",      "02. Карта папок seomachine/"),
    ("03-tools",                 "03. Инструменты + git-источники"),
    ("04-pipeline-overview",     "04. Конвейер Gate 0 → Gate 4"),
    ("05-new-site-walkthrough",  "05. Запуск нового сайта"),
    ("06-page-creation-deepdive","06. Создание одной страницы"),
    ("07-design-workflow",       "07. Дизайн-workflow"),
    ("08-knowledge-base",        "08. База знаний (olw)"),
    ("09-deployment",            "09. Деплой"),
    ("10-troubleshooting",       "10. Troubleshooting"),
    ("11-glossary",              "11. Словарь терминов"),
    ("12-daily-checklist",       "12. Ежедневный чеклист"),
    ("13-rules-index",           "13. Индекс правил"),
]

def extract_article(html_path: Path) -> str:
    text = html_path.read_text(encoding="utf-8")
    m = re.search(r"<article>(.*?)</article>", text, flags=re.DOTALL)
    if not m:
        raise RuntimeError(f"No <article> in {html_path}")
    return m.group(1).strip()

def fix_internal_links(html: str) -> str:
    """
    В full-file ссылки на другие страницы (NN-*.html) заменяем на якоря (#NN-slug).
    """
    def repl(match):
        href = match.group(1)
        # Якорь (например, '#setup' из индекса) не трогаем если он внутренний
        if href.startswith("#"):
            return match.group(0)
        # Другой html-файл → якорь в full
        m = re.match(r"(\d+-[a-z-]+)\.html(?:#(.+))?$", href)
        if m:
            anchor = f"#{m.group(1)}"
            if m.group(2):
                anchor += "-" + m.group(2)
            return f'href="{anchor}"'
        return match.group(0)
    return re.sub(r'href="([^"]+)"', repl, html)

def build():
    # Загружаем shared CSS + JS для inline
    css = (HERE / "onboarding.css").read_text(encoding="utf-8")
    js  = (HERE / "onboarding.js").read_text(encoding="utf-8")
    # Заменяем import 'mermaid' на CDN-версию для self-contained
    # (уже через CDN — import работает и в single file)

    # Sidebar (один на весь файл, якоря)
    sidebar_items = "\n".join(
        f'      <li><a href="#{slug}"><span class="num">{slug[:2]}</span>{title[4:]}</a></li>'
        for slug, title in SECTIONS
    )

    # Main sections
    sections_html = []
    for slug, title in SECTIONS:
        article = extract_article(HERE / f"{slug}.html")
        article = fix_internal_links(article)
        # hx заголовки имеют свои ID? Не обязательно. Но для section нужен id.
        sections_html.append(
            f'\n<section id="{slug}" class="block">\n'
            f'{article}\n'
            f'</section>\n'
        )

    sections_joined = "\n".join(sections_html)

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Onboarding · Full single-file</title>
  <style>
{css}
  /* Extra tweaks для full-file */
  section.block {{
    padding: 1rem 0 2rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2rem;
  }}
  section.block:last-child {{ border-bottom: 0; }}
  </style>
</head>
<body>

<header class="top">
  <button class="burger" aria-label="Menu" onclick="document.querySelector('.sidebar').classList.toggle('open')">☰</button>
  <a class="logo" href="index.html">Onboarding<span class="dot">.</span></a>
  <span class="meta">Full single-file — всё содержимое в одном файле для чтения / печати</span>
</header>

<div class="layout">

  <aside class="sidebar">
    <div class="sec-label">Разделы</div>
    <ol>
{sidebar_items}
    </ol>
    <div class="sec-label">Другие форматы</div>
    <ol>
      <li><a href="index.html"><span class="num">H</span>Hub (summary)</a></li>
      <li><a href="README.md"><span class="num">M</span>README (markdown)</a></li>
    </ol>
  </aside>

  <main>

    <div class="hero">
      <div class="eyebrow">Onboarding · Full</div>
      <h1>Полный онбординг в одном файле</h1>
      <p class="lede">
        Все 14 разделов нашего онбординга объединены здесь для удобства последовательного чтения.
        Предпочитаете hub-навигацию? <a href="index.html">Откройте index.html</a>.
        Предпочитаете отдельные страницы — они тоже есть (навигация слева).
      </p>
      <div class="pills">
        <span class="pill">1 файл, <strong>self-contained</strong></span>
        <span class="pill">подходит для <strong>печати / PDF</strong></span>
        <span class="pill">sidebar → якоря внутри документа</span>
      </div>
    </div>

{sections_joined}

    <hr>
    <p style="color: var(--text-subtle); font-size: 0.85rem; text-align: center;">
      Конец документа. Обновления — в <code>universal-rules-pbn\\ONBOARDING\\</code>.
    </p>

  </main>
</div>

<script>
{js}
</script>
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    size_kb = OUT.stat().st_size / 1024
    print(f"Built: {OUT}  ({size_kb:.1f} KB)")

if __name__ == "__main__":
    build()
