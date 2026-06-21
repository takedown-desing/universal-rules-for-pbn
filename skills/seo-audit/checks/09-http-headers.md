# Фаза 9 — HTTP-заголовки и доступность

**Цель**: проверить серверные заголовки, время ответа, редиректы, обработку 404, сжатие, кеш.

## Вход

- `snapshots/YYYY-MM-DD/headers-main.txt` (главная)
- `snapshots/YYYY-MM-DD/headers-http-redirect.txt` (http→https)
- `snapshots/YYYY-MM-DD/headers-404.txt` (404-эндпоинт)
- `snapshots/YYYY-MM-DD/pages/*.headers.txt` (ключевые страницы)

Если каких-то файлов нет (фаза 1 не выполнила) — выполнить curl сейчас.

## Что проверять

### 1. HTTP→HTTPS

- `curl -sI http://<domain>/` (без `-L`)
- Должно быть **301** (постоянный редирект), не 302
- `Location:` должен указывать на чистый `https://<domain>/` без `:443`
- Если 302 или нет редиректа вообще — P1

### 2. HSTS

- `strict-transport-security` присутствует?
- `max-age` >= 31536000 (1 год) — рекомендация
- `includeSubDomains` — для усиления
- `preload` — если хотите попасть в preload-list

### 3. Время ответа главной

- `time_total` из curl — в секундах
- < 0.5 s — хорошо
- 0.5–1.0 s — на пределе, P3
- 1.0–3.0 s — P2
- \> 3.0 s — P1

### 4. Сжатие

- Запрос с `Accept-Encoding: gzip, deflate, br`
- `Content-Encoding:` в ответе — что отдаёт сервер?
- `gzip` — норма
- `br` (Brotli) — лучше gzip на 15–20 %; если не отдаётся — P3 (рекомендация включить)
- Ничего — P2 (теряем трафик/деньги/скорость)

### 5. HTTP-протокол

- HTTP/2 — норма
- HTTP/1.1 — на основном HTML — P3 (включить HTTP/2)
- HTTP/3 — отлично, не обязательно

### 6. Cache-Control

- На HTML 200 — должен быть какой-то `Cache-Control`
- Полностью отсутствует — P3 (браузер выберет эвристику)
- `no-cache` для HTML — норма для часто меняющегося контента

### 7. 404

- `curl -sI https://<domain>/__test-404-<random>/`
- Должно вернуть **404**
- Если возвращает 200 с текстом «не найдено» — P1 (soft 404)
- Если возвращает 302 на главную — P1 (тоже soft 404 паттерн)

### 8. X-Robots-Tag

- На индексируемых страницах **не должно быть** `X-Robots-Tag: noindex`
- Если есть — P1 (страница в карте, но в заголовке noindex — конфликт)

### 9. Куки и трекеры

- Заголовок `Set-Cookie` — какие? Особенно session-cookie без `Secure` / `HttpOnly` / `SameSite` — рекомендация безопасности
- Это не SEO напрямую, но Lighthouse / PSI учитывают

### 10. Дополнительные заголовки

- `vary: Accept-Encoding` — должен быть, если используется сжатие
- `x-redirect-by:` — какой плагин делает редиректы (Yoast / Rank Math / nginx)
- `server:` — раскрыта ли версия?

## Запуск

Парсинг готовых заголовков:

```bash
python3 ~/.claude/skills/seo-audit/scripts/parse_headers.py snapshots/YYYY-MM-DD/ > snapshots/YYYY-MM-DD/parsed/09-http.json
```

Если скрипт не написан — разобрать через `grep`/`awk`.

## Выход

`snapshots/YYYY-MM-DD/parsed/09-http.json`:

```json
{
  "main": {
    "url": "https://resultup.agency/",
    "http_code": 200,
    "time_total_s": 0.517,
    "http_version": "HTTP/2",
    "server": "nginx",
    "content_encoding": "gzip",
    "supported_encodings_requested": ["gzip", "deflate", "br"],
    "hsts": "max-age=31536000",
    "cache_control": null,
    "x_robots_tag": null,
    "vary": "Accept-Encoding",
    "issues": [
      {"severity": "P3", "msg": "time_total 0.517s — на пределе 500ms"},
      {"severity": "P3", "msg": "Brotli не отдан, gzip-only"},
      {"severity": "P3", "msg": "Cache-Control отсутствует на HTML"}
    ]
  },
  "http_to_https": {
    "code": 301,
    "location": "https://resultup.agency:443/",
    "issues": [{"severity": "P3", "msg": "Lишний :443 в Location"}]
  },
  "404_test": {
    "code": 404,
    "is_soft_404": false,
    "cache_control": "no-cache, must-revalidate, max-age=0, no-store, private"
  },
  "favicon_root": {
    "code": 302,
    "issue": "Стандартного /favicon.ico нет в корне — отдаётся редирект на 0-байтный HTML"
  }
}
```

## В отчёте

- Сводная таблица HTTP-проверок (по URL)
- Все Pn-проблемы по категориям
