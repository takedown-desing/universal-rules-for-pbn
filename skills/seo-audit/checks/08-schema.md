# Фаза 8 — Schema.org / JSON-LD / микроразметка

**Цель**: проверить наличие и корректность структурированных данных. Это сильно влияет на rich snippets в SERP — критичный пробел был в нашей первой сессии.

## Вход

`snapshots/YYYY-MM-DD/pages/*.html`

## Запуск

```bash
for html in snapshots/YYYY-MM-DD/pages/*.html; do
  python3 ~/.claude/skills/seo-audit/scripts/parse_html.py "$html" --section schema
done | jq -s '.' > snapshots/YYYY-MM-DD/parsed/08-schema.json
```

## Что искать

### 1. JSON-LD (`<script type="application/ld+json">`)

- Извлечь все блоки
- Парсить как JSON, ловить синтаксические ошибки
- Для каждого блока определить `@type`

### 2. Microdata (`itemscope`, `itemtype`, `itemprop`)

- Найти все элементы с `itemtype` — какие типы используются
- Если на странице параллельно JSON-LD и microdata — отметить (двойная разметка может конфликтовать)

### 3. RDFa (`typeof`, `vocab`, `property`)

- Реже, но проверить

## Какие типы Schema.org важны (по типу страницы)

| Тип страницы | Ожидаемая разметка | Обязательные поля |
|---|---|---|
| Главная (агентство/бизнес) | `Organization` | name, url, logo, sameAs (соцсети), contactPoint |
| Блог-листинг | `Blog`, `WebSite` | name, url, description |
| Статья блога | `Article` или `BlogPosting` | headline, datePublished, author, image |
| Карточка услуги | `Service` или `Offer` | name, provider, areaServed, description |
| Карточка кейса | `Article` / `CreativeWork` | headline, author, datePublished |
| Контакты | `LocalBusiness` или `Organization` | address, telephone, openingHours |
| FAQ-блок (на любой странице) | `FAQPage` | mainEntity (вопросы и ответы) |
| Хлебные крошки | `BreadcrumbList` | itemListElement |
| Отзывы (на любой странице) | `Review`, `AggregateRating` | itemReviewed, ratingValue, reviewCount |

## Что проверять

### 1. Наличие хотя бы одной разметки на ключевых страницах

- Главная без `Organization` — P2
- Блог-листинг без `Blog`/`WebSite` — P3
- Статья без `Article`/`BlogPosting` — P2 (теряет дату/автора в SERP)
- Карточка услуги без `Service` — P2

### 2. Корректность синтаксиса

- JSON-LD не парсится (синтаксическая ошибка) — P1 (Google вообще проигнорирует)
- Лишние пробелы / комментарии внутри JSON-LD — нарушение спецификации

### 3. Обязательные поля

Для каждого `@type` Google и Яндекс требуют свой набор. Проверить хотя бы:
- `Article`: `headline`, `datePublished`, `author`, `image`
- `Organization`: `name`, `url`, `logo`
- `BreadcrumbList`: `itemListElement` (с `position`, `name`, `item`)
- `FAQPage`: каждый Question имеет `acceptedAnswer.text`

Если поля отсутствуют — фиксировать.

### 4. Соответствие реальному контенту

- Если `BreadcrumbList` есть — соответствует ли он реальной хлебной крошке на странице?
- Если `Article.author` есть — соответствует ли это видимому автору?

(Глубокая проверка не делается — отметить «требует ручной верификации».)

### 5. Дубликаты

Несколько JSON-LD с одинаковым `@type` — обычно баг плагина (например, два BreadcrumbList).

## Выход

`snapshots/YYYY-MM-DD/parsed/08-schema.json`:

```json
[
  {
    "url": "https://resultup.agency/",
    "json_ld": [
      {"index": 0, "type": "Organization", "valid_json": true, "missing_required": ["logo"], "raw": {...}},
      {"index": 1, "type": "WebSite", "valid_json": true, "missing_required": []}
    ],
    "microdata_types": [],
    "rdfa_types": [],
    "expected_for_page_role": ["Organization"],
    "issues": [
      {"severity": "P2", "msg": "Organization missing 'logo'"}
    ]
  }
]
```

## В отчёте

- Таблица «Schema.org по страницам»: URL | Найденные типы | Ожидаемые типы | Проблемы
- P1: JSON-LD с синтаксической ошибкой
- P2: ожидаемая разметка отсутствует на ключевой странице
- P3: лишние/дублированные блоки

## Ограничения скилла

Скилл **не** валидирует через Google Rich Results Test API — это требует обращения к внешним сервисам. Указать в финальной секции «Что не проверено».
