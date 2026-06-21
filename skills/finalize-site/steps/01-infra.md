# Фаза 1 — Инфраструктура и секреты

**Источник:** `website-final-rules.md §1, §2` + финальный чеклист «ИНФРАСТРУКТУРА».
**См. также:** `RULE-DEPLOYMENT.md`, `RULE-COMMON-PITFALLS.md §6` (CF token scopes), `§8` (порядок привязки домена).

## Проверить / настроить

- [ ] Приватный GitHub репо создан, один сайт = один репо.
- [ ] Cloudflare Pages проект создан, кастомный домен привязан через CNAME.
- [ ] SSL: Full, Always HTTPS. 301-редирект `www` → без `www`.
- [ ] `credentials.md` создан и в `.gitignore`.
- [ ] Получены и задокументированы: CF API Token (scopes: Zone-Read, DNS-Edit, Pages-Edit, KV-Edit),
      CF Global API Key, GitHub PAT (`repo`, `workflow`). Формат remote: `https://TOKEN@github.com/ORG/REPO.git`.

## СТОП-точки (подтверждение перед действием)

Привязка/смена домена, правка DNS, включение redirects — показать что собираемся сделать → подтверждение.

## Запрещено

Секреты в коде/публичных файлах. Один CF/GitHub аккаунт на несколько проектов.

## Выход

Инфраструктура проверена/настроена, запись в `master.md` (что сделано, ссылки на проект CF/репо).
