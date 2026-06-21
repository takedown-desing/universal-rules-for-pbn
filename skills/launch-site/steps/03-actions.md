# Шаг 3 — GitHub Actions (deploy + auto-publish)

**Источник:** `NEW-SITE-CHECKLIST.md §ШАГ 3` (3.1 deploy, 3.2 auto-publish blog cron, 3.3 scheduled guides) + `RULE-AUTOMATION.md`, `RULE-COMMON-PITFALLS.md §1` (4 места синхронизации scheduled-постов).

## Действия

- [ ] **3.1 Базовый deploy** (`deploy.yml`): сборка + `wrangler pages deploy` на push в main.
- [ ] **3.2 Auto-publish blog** (`auto-publish.yml`): cron + Python — публикует отложенные посты из `blog/`.
- [ ] **3.3 Scheduled guides** (опц.): cron + папка `drafts/` — половина страниц сразу, половина по расписанию (раз в 2 дня).
- [ ] Подставить параметры workflow из `NEW-SITE-CHECKLIST.md §«Что подставить»`.
- [ ] Пройти **checklist перед активацией cron** (`§3.2`) — cron включать ПОСЛЕ успешного базового deploy (Шаг 5).

## СТОП-точки

Активация cron workflow — подтверждение (после Шага 5).

## Gate

`deploy.yml` работает на push; `auto-publish.yml` создан (cron активируется на Шаге 5). Запись в `master.md`.
