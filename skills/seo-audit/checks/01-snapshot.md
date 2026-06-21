# Фаза 1 — Снапшот сайта

**Цель**: скачать всё необходимое для анализа в `snapshots/YYYY-MM-DD/` так, чтобы все следующие фазы работали с локальными файлами.

## Кеш-логика

Перед началом проверить, существует ли `snapshots/YYYY-MM-DD/`:
- Если **нет** — создать и качать.
- Если **есть** — спросить пользователя: «Снапшот за сегодня уже есть. Использовать его или перевыкачать?»
- Никогда не затирать без подтверждения.

## Что качать

Минимум (для всех профилей):

1. **`robots.txt`**:
   ```bash
   curl -sL -A "Mozilla/5.0" --max-time 15 https://<domain>/robots.txt -o snapshots/YYYY-MM-DD/robots.txt
   ```

2. **`sitemap_index.xml`** (если в robots есть `Sitemap:` — взять оттуда; иначе пробовать стандартные пути):
   - `/sitemap_index.xml` (Yoast)
   - `/sitemap.xml` (по дефолту)
   - `/sitemap1.xml`, `/sitemap.xml.gz`

3. **Все вложенные sitemap'ы** из индекса (рекурсивно):
   ```bash
   python3 ~/.claude/skills/seo-audit/scripts/parse_sitemap.py https://<domain>/sitemap_index.xml --download-to snapshots/YYYY-MM-DD/
   ```

4. **HTML главной**:
   ```bash
   curl -sL -A "Mozilla/5.0" --max-time 15 https://<domain>/ -o snapshots/YYYY-MM-DD/main.html
   ```

5. **Заголовки главной**:
   ```bash
   curl -sI -A "Mozilla/5.0" --max-time 15 -H "Accept-Encoding: gzip, deflate, br" https://<domain>/ -o snapshots/YYYY-MM-DD/headers-main.txt -w "time_total=%{time_total}\nhttp_code=%{http_code}\nredirect_url=%{redirect_url}\n"
   ```

Дополнительно для `standard`/`deep` (после фазы 4 — выбора ключевых URL):

6. **HTML каждой ключевой страницы** в `snapshots/YYYY-MM-DD/pages/<slug>.html`
7. **Заголовки каждой ключевой страницы** в `snapshots/YYYY-MM-DD/pages/<slug>.headers.txt`

## Структура папок снапшота

```
snapshots/YYYY-MM-DD/
├── robots.txt
├── sitemap_index.xml
├── *-sitemap.xml                  ← все вложенные
├── main.html
├── headers-main.txt
├── pages/
│   ├── <slug>.html
│   └── <slug>.headers.txt
└── parsed/                        ← создаётся следующими фазами
    └── *.json
```

## Спец-проверки во время снапшота

- **HTTP→HTTPS редирект**: отдельный `curl -sI http://<domain>/` (без -L), сохранить заголовки в `headers-http-redirect.txt`. Если 301 — записать Location.
- **404-эндпоинт**: `curl -sI https://<domain>/__nesuschestvuyuschaya-stranitsa-test-404` для проверки 404-обработчика, заголовки в `headers-404.txt`.
- **Стандартный favicon** `/favicon.ico`: `curl -sI`, сохранить в `headers-favicon.txt`.

## Выход

Этот этап не пишет JSON — только файлы. Следующие фазы парсят их.

В лог сессии вывести: «Снапшот: N URL скачано, M sitemap'ов, размер папки X МБ».

## Если сайт недоступен

- Connection refused / timeout главной — прервать аудит, сообщить пользователю
- 5xx на главной — продолжить, но в шапке отчёта пометить «Сайт во время аудита отвечал ошибкой»
- Captcha / Cloudflare challenge — отметить и прервать (бесполезно парсить страницу-заглушку)
