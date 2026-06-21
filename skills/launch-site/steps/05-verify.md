# Шаг 5 — Финальная проверка CI/CD

**Источник:** `NEW-SITE-CHECKLIST.md §ШАГ 5` + `§ДИАГНОСТИКА` (частые ошибки) + `RULE-REDIRECT-TESTING.md §1`.

## Действия

- [ ] Проверить последний GitHub Actions run — зелёный.
- [ ] Запустить workflow вручную для теста (deploy).
- [ ] Сайт открывается на домене (не 404/500), HTTPS, `www` → без `www` (301).
- [ ] Smoke-test (`RULE-REDIRECT-TESTING.md §1`): homepage 200, sitemap валиден, 404 отдаёт 404.
- [ ] Только теперь — активировать cron auto-publish (Шаг 3).
- [ ] Частые ошибки и фиксы — `NEW-SITE-CHECKLIST.md §ДИАГНОСТИКА`.

## Gate

Первый успешный deploy, сайт на домене, smoke пройден. Запись в `master.md`.

## Дальше

Post-launch доводка → `/finalize-site`. Новые страницы → per-page цепочка (`/page-research` → … → `/design-site`).
