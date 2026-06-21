# Шаг 1 — Cloudflare Pages проект

**Источник:** `NEW-SITE-CHECKLIST.md §ШАГ 1` + `CHECKLIST-LAUNCH.md §2`, `RULE-COMMON-PITFALLS.md §6` (token scopes), `§8` (порядок привязки домена).

## Действия

- [ ] Создать **отдельный** Cloudflare Pages проект (один сайт = один проект).
- [ ] Создать CF API Token (Custom): scopes **Zone-Read, DNS-Edit, Pages-Edit, KV-Edit**. Скопировать (показывается раз).
- [ ] Взять CLOUDFLARE_ACCOUNT_ID.
- [ ] Привязать кастомный домен (CNAME). SSL: Full, Always HTTPS. 301 `www` → без `www`.
- [ ] Токены → `credentials.md` (gitignored).

## СТОП-точки

Создание проекта, привязка домена, DNS — показать → подтверждение.

## Gate

CF-проект создан, домен привязан, токен и account_id записаны в `credentials.md`. Запись в `master.md`.
