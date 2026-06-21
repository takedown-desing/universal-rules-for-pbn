# Шаг 2 — GitHub репозиторий + secrets

**Источник:** `NEW-SITE-CHECKLIST.md §ШАГ 2` + `CHECKLIST-LAUNCH.md §2`.

## Действия

- [ ] Создать **отдельный приватный** GitHub репозиторий (один сайт = один репо).
- [ ] GitHub PAT (classic): scopes `repo`, `workflow`. Remote: `https://TOKEN@github.com/ORG/REPO.git`.
- [ ] Добавить GitHub Secrets:
  - `CLOUDFLARE_API_TOKEN` — токен из Шага 1.
  - `CLOUDFLARE_ACCOUNT_ID` — из `master.md §Deployment`.
- [ ] `credentials.md` в `.gitignore`, первый коммит без секретов.

## СТОП-точки

Добавление Secrets — подтверждение (значения не выводить в чат).

## Gate

Репо создан, secrets добавлены. Запись в `master.md`.
