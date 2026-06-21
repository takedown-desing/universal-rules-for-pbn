# Фаза 3 — Анализ sitemap'ов

**Цель**: разобрать все XML-карты, посчитать URL, найти конфликты с robots.txt, проверить технические проблемы.

## Вход

- `snapshots/YYYY-MM-DD/sitemap_index.xml` + все вложенные `*-sitemap.xml`
- `snapshots/YYYY-MM-DD/parsed/02-robots.json` (для проверки конфликтов)

## Шаги

### 1. Парсинг карт

```bash
python3 ~/.claude/skills/seo-audit/scripts/parse_sitemap.py snapshots/YYYY-MM-DD/sitemap_index.xml --recurse > snapshots/YYYY-MM-DD/parsed/03-sitemaps.json
```

Скрипт обходит индекс и каждую вложенную карту, выдаёт:
- Список URL с `lastmod` (если есть)
- Статистика: total, по карте, min/max lastmod
- Какие карты из индекса есть локально, какие нет

### 2. Технические проверки

Для каждой карты:
- **Количество URL** (точное число `<loc>`)
- **Lastmod**: сколько URL без него; min/max дата; распределение по годам
- **Дубликаты по протоколу** (http vs https) и **слешу/без слеша** в конце
- **Количество URL в карте превышает 50 000?** — лимит протокола sitemap
- **Размер файла > 50 МБ несжатый?** — тоже лимит

### 3. Конфликты с robots.txt

Для каждого блока User-agent в `02-robots.json`:
- Применить паттерны `Disallow:` к каждому URL карты
- Если URL подпадает под Disallow и при этом в карте — **прямой конфликт**, P1
- Сгруппировать по паттерну: «Disallow: /tag/ → 12 URL в карте»

Запуск:

```bash
python3 ~/.claude/skills/seo-audit/scripts/check_robots_vs_sitemap.py \
  snapshots/YYYY-MM-DD/parsed/02-robots.json \
  snapshots/YYYY-MM-DD/parsed/03-sitemaps.json \
  > snapshots/YYYY-MM-DD/parsed/03-conflicts.json
```

### 4. HTTP-проверка спот-чек

Случайная выборка URL из карт (размер по профилю — см. `profiles/`):

```bash
# Выбрать N случайных URL
shuf snapshots/YYYY-MM-DD/parsed/03-all-urls.txt | head -N | while read u; do
  code=$(curl -sI -A "Mozilla/5.0" --max-time 15 -o /dev/null -w "%{http_code}|%{redirect_url}" "$u")
  echo "$code|$u"
done > snapshots/YYYY-MM-DD/parsed/03-http-spotcheck.txt
```

Результаты: распределение кодов (200/301/302/404/5xx).

### 5. Проверка отсутствующих карт

Если `sitemap_index.xml` ссылается на карты, которых нет локально:
- Проверить через `curl -sI`, отдают ли они 200
- Если да — отметить «нужно скачать для полного аудита», но не падать

## Выход

`snapshots/YYYY-MM-DD/parsed/03-sitemaps.json`:

```json
{
  "index_file": "sitemap_index.xml",
  "child_sitemaps_referenced": 7,
  "child_sitemaps_local": 5,
  "child_sitemaps_missing_local": ["post-sitemap.xml", "category-post-sitemap.xml"],
  "total_urls": 287,
  "unique_urls": 287,
  "by_sitemap": [
    {"file": "page-sitemap.xml", "urls": 121, "lastmod_min": "2024-08-13", "lastmod_max": "2025-12-10", "without_lastmod": 1, "without_lastmod_urls": ["https://...."]}
  ],
  "duplicates_protocol": [],
  "duplicates_trailing_slash": [],
  "http_spotcheck": {"checked": 30, "200": 28, "301": 1, "404": 1}
}
```

`parsed/03-conflicts.json`:

```json
{
  "conflicts": [
    {
      "robots_block": "*",
      "robots_line": 18,
      "robots_pattern": "/tag/",
      "matching_sitemap_urls": ["https://.../tag/ai", "..."],
      "count": 12,
      "priority": "P1"
    }
  ]
}
```

## В отчёте

- Таблица «Статистика карт»: файл, URL, lastmod min/max, проблемы
- Таблица «Конфликты robots.txt vs sitemap»
- Сводка по HTTP-спот-чеку: «проверено N из M, 4xx/3xx — Z URL»
