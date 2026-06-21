# Фаза 5 — Meta / Head: title, description, canonical, robots, OG, Twitter, hreflang, viewport, favicon

**Цель**: для каждого выбранного URL извлечь все важные мета-теги из `<head>` и проверить.

## Вход

`snapshots/YYYY-MM-DD/pages/*.html` (HTML каждой ключевой страницы из фазы 4)

## Запуск

```bash
for html in snapshots/YYYY-MM-DD/pages/*.html; do
  python3 ~/.claude/skills/seo-audit/scripts/parse_html.py "$html" --section meta
done | jq -s '.' > snapshots/YYYY-MM-DD/parsed/05-meta-head.json
```

## Что извлечь и проверить

### Title

- Длина в символах (точное число)
- **Превышение**: > 60 (Google) или > 70 (Яндекс) — превышение
- **Слишком коротко**: < 30 символов — мало информации

### Meta description

- Длина в символах
- **Норма**: 140–160
- **Отсутствует** — записать «отсутствует» отдельно
- Совпадает ли с `og:description`?

### Canonical

- Указан ли `<link rel="canonical">`?
- Совпадает ли с фактическим URL страницы (после редиректов)?
- Не указывает ли на другую страницу (потенциальная ошибка)?

### Robots meta

- Есть ли `<meta name="robots">`?
- Содержит ли `noindex`, `nofollow`?
- Если тега нет — `index, follow` по умолчанию (это норма)
- Также проверить `<meta name="googlebot">`, `<meta name="yandex">` (специфичные)

### Open Graph

Проверить наличие:
- `og:title`, `og:description`, `og:image`, `og:url`, `og:type`, `og:site_name`, `og:locale`
- `og:image` — обязательно проверить через `curl -sI`, что отдаёт 200 и `image/*` Content-Type
- `og:image:width` / `og:image:height` (рекомендуется 1200×630)
- `og:locale:alternate` — для мультиязычных сайтов

### Twitter Card

- `twitter:card` — какой тип? (`summary`, `summary_large_image`, `app`, `player`)
- `twitter:title`, `twitter:description`, `twitter:image`
- Если `summary_large_image`, но `twitter:image` отсутствует — критично (превью без картинки)
- `twitter:site`, `twitter:creator` — рекомендация

### hreflang

- Есть ли `<link rel="alternate" hreflang="...">`?
- Если нет — записать «отсутствует» (не предполагать мультиязычность!)
- Если есть — проверить:
  - Корректность кодов языка (ISO 639-1) и региона (ISO 3166-1 alpha-2)
  - Наличие `x-default`
  - Симметричность: каждая альтернатива должна указывать на текущую

### Viewport

- Есть ли `<meta name="viewport">`?
- Содержит ли `width=device-width, initial-scale=1` (стандарт)?
- Не запрещает ли zoom (`user-scalable=no`, `maximum-scale=1`) — антипаттерн доступности

### Favicon

- `<link rel="icon">` — какие размеры заявлены?
- Реальные размеры файла соответствуют ли заявленным? (скачать через `curl`, проверить через `file` или `identify`)
- `<link rel="apple-touch-icon">` — рекомендуется 180×180
- Стандартный `/favicon.ico` — есть ли по корневому пути?

## Выход

`snapshots/YYYY-MM-DD/parsed/05-meta-head.json` — массив, по одному объекту на URL:

```json
[
  {
    "url": "https://resultup.agency/",
    "title": {"value": "...", "length": 83, "status": "too_long"},
    "description": {"value": "...", "length": 145, "status": "ok"},
    "canonical": {"value": "https://resultup.agency/", "matches_actual": true},
    "robots": {"value": "index, follow, max-image-preview:large, ...", "noindex": false, "nofollow": false},
    "og": {
      "title": "ResultUP",
      "description": "...",
      "image": null,
      "image_status": "missing",
      "url": "https://resultup.agency/",
      "type": "website",
      "site_name": "ResultUP",
      "locale": "ru_RU"
    },
    "twitter": {"card": "summary_large_image", "image": null, "issue": "card requires image"},
    "hreflang": [],
    "viewport": "width=device-width, initial-scale=1",
    "favicon": [{"rel": "icon", "sizes": "32x32", "href": "...120x120.png", "actual_size": "120x120", "size_mismatch": true}]
  }
]
```

## В отчёте

- Таблица «Сравнение мета 5+ страниц» — title/desc/H1/canonical/robots
- Дубли title и description — отдельная таблица в фазе 11 (cross-page)
- Проблемы og/twitter — в P1 если og:image нет, в P2 если несоответствия
