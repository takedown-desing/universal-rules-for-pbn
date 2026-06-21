# Фаза 2 — Анализ robots.txt

**Цель**: разобрать `robots.txt` пофайлово, по блокам User-agent, найти проблемы.

## Вход

`snapshots/YYYY-MM-DD/robots.txt` (из фазы 1).

## Что проверять (для каждого блока User-agent отдельно)

### 1. Заблокированные критичные разделы

Для каждой `Disallow:` проверить, не запрещает ли она:
- Каталог товаров/услуг (паттерны: `/catalog/`, `/uslugi/`, `/services/`, `/products/`, `/shop/`)
- Карточки товаров/услуг
- Категории
- Главную (`Disallow: /`)

Для query-блокировок (`Disallow: /?`, `Disallow: *?s=`) — проверить, не задевают ли они пагинацию (`?page=`, `?p=`).

### 2. Дублирующиеся директивы

- Внутри одного блока (`Disallow: /privacy-policy` повторён 3 раза)
- Между блоками (одинаковые Disallow в `*` и `Yandex`)

Указывать конкретные строки.

### 3. Директива `Sitemap:`

- Есть ли вообще?
- Если есть — указывает на правильный URL? (отдаёт ли 200)
- Если нет — **критичная проблема**

### 4. Директива `Clean-param:` (только для Yandex)

- Покрывает ли UTM-параметры (`utm_source/medium/campaign/content/term`)
- Покрывает ли `gclid`, `yclid`, `ymclid`
- Покрывает ли `_openstat`
- Покрывает ли session ID (`PHPSESSID`, `sid`, `sessionid`) — если используются на сайте
- **Синтаксические ошибки**: висячий `&` в конце, повторы, пустые слоты

### 5. Конфликты Allow/Disallow для одного пути

Стандартный паттерн `Disallow: /wp-` + `Allow: /wp-admin/admin-ajax.php` — это норма для WP, не баг.

### 6. Имена ботов

- `GoogleBot` (с заглавной B) — корректно `Googlebot`. Косметика, не баг.
- `Yandex` — ОК
- `YandexBot` — отдельный бот, не путать

### 7. Сравнение с sitemap

В фазе 3 пересекаются результаты — здесь только подготовить данные.

## Запуск

```bash
# Первичный парсинг блоков
python3 ~/.claude/skills/seo-audit/scripts/parse_robots.py snapshots/YYYY-MM-DD/robots.txt > snapshots/YYYY-MM-DD/parsed/02-robots.json
```

Если скрипта `parse_robots.py` нет (он опционален) — разобрать вручную через `grep`/`awk` по строкам, или Python inline. Но **нужно сохранить нумерацию строк** — каждое утверждение в отчёте должно цитировать `robots.txt:LINE`.

## Выход

`snapshots/YYYY-MM-DD/parsed/02-robots.json`:

```json
{
  "blocks": [
    {
      "user_agent": "*",
      "lines": [1, 30],
      "disallow": [{"line": 18, "value": "/tag/"}, ...],
      "allow": [...],
      "duplicates_within": [],
      "issues": []
    },
    {
      "user_agent": "Yandex",
      ...
      "clean_param": {
        "line": 69,
        "value": "post_type&page_id&p&...&from&",
        "trailing_ampersand": true,
        "covers": ["utm_*", "gclid", "yclid", "_openstat", "from"],
        "missing": ["session_id"]
      }
    }
  ],
  "sitemap_directive": null,
  "duplicates_across_blocks": [
    {"value": "Disallow: /test-pages", "lines": [17, 47, 55, 58, 87, 95, 98]}
  ]
}
```

## В отчёте

Таблица `Блок | Что нашёл | Статус | Приоритет`. Отсутствие `Sitemap:` — всегда P1. Висячий `&` в Clean-param — P2. Дубли внутри блоков — P3.
