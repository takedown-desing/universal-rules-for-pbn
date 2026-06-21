---
name: deploy
description: Запускает канонический deploy-pipeline проекта в строгом порядке — build-partials → add_schema → generate_sitemap → generate_redirects → seo-checklist-audit (pre-deploy gate) → wrangler deploy. Триггеры — «задеплой», «собери и выложи», «прогони deploy-pipeline», «/deploy». Порядок шагов критичен — не пропускать seo-checklist-audit перед выкладкой.
---

# Skill: deploy

Исполняемая форма `RULE-AUTOMATION.md`. Порядок обязателен — каждый шаг готовит вход следующего.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

Канонический текст — `$UNIVERSAL_RULES/RULE-AUTOMATION.md`. Astro-специфика (sitemap через `@astrojs/sitemap`) — там же.

## Когда вызывать

После вёрстки страниц (`/design-site`) или правок, перед выкладкой. Регулярно — каждый деплой.

## Pipeline (строгий порядок)

| # | Скрипт | Что делает |
|---|---|---|
| 1 | `build-partials.js` | инлайнит partials (header/footer/svg) — **ПЕРВЫМ** |
| 2 | `add_schema.js` | инжектит JSON-LD |
| 3 | `generate_sitemap.js` | `sitemap.xml` |
| 4 | `generate_redirects.js` | `_redirects` |
| 5 | `seo-checklist-audit.js` | **pre-deploy gate** — 11 SEO-блокеров + drift checks |
| 6 | `wrangler pages deploy` | выкладка на Cloudflare Pages |

Обычно завёрнуто в `npm run deploy`.

## Жёсткие правила

- **Шаг 5 — gate:** если `seo-checklist-audit.js` нашёл блокер → СТОП, не деплоить, показать список, исправить, перезапустить.
- `build-partials.js` строго первым (остальные работают по инлайненному HTML).
- Не пропускать шаги, не менять порядок.

## После деплоя

Smoke-test — `RULE-REDIRECT-TESTING.md §1` (homepage 200, sitemap валиден, 404 → 404, old→new 301 single-hop).
