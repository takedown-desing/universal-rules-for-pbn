# Фаза 7 — Shelf companies (условно)

**Источник:** `website-final-rules.md §10a`.
**См. также:** `RULE-NEVER-DO.md § Shelf companies`, `RULE-KNOWLEDGE-BASE.md`, `scripts/sync-shelf-inventory.mjs`.

## Когда применять

Только если у проекта есть страница «готовые компании» / shelf companies (swiss-company.example,
german-company.example, business-formation.example и т.п.). Иначе — **пропустить**.

## Настроить

- [ ] Данные тянуть из **последнего** `knowledge-base/raw/swiss-shelf-companies/shelf-inventory-YYYY-MM-DD.md` — не хранить inventory в коде вручную.
- [ ] Подключить `scripts/sync-shelf-inventory.mjs` к build (`prebuild` / `npm run sync:shelf`). Эмитит `shelf-inventory.json` (sanitized) + `shelf-zweck-phrases.txt` (в `.gitignore`).
- [ ] Публиковать только агрегаты/категории (counts, year-range, canton-list, capital-range, price-range, 7 broad categories). Renderer отбрасывает одно из `canton/year/capital` на карточке (анти-tuple).
- [ ] Cross-site differentiation: выбрать паттерн A/B/C и зафиксировать в `CLAUDE.md` проекта (дефолт — B+A).
- [ ] Контактная воронка только через `/contact/` (без per-entry email/phone).

## Запрещено (анти-деанонимизация — см. constraints.md §5)

Verbatim Zweck на любой публичной поверхности. Tuple `canton+year+capital+activity`. Crawl-доступный `/api/shelf-companies.json`.

## Pre-deploy check

Zweck-leak проверка (bash/PowerShell) — `RULE-NEVER-DO § Shelf companies`. Фразы из `data/shelf-zweck-phrases.txt` (auto-генерится sync-скриптом).

## Выход

Shelf-данные синхронизированы из KB, leak-check = 0, паттерн дифференциации в CLAUDE.md, запись в `master.md`.
