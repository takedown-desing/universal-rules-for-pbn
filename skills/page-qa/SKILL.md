---
name: page-qa
description: Pre-deploy QA одной страницы по SEO-чеклисту — 11 критических блокеров + быстрые bash-проверки (canonical, h1, faq sync, nofollow, alt, overflow). Триггеры — «проверь страницу перед деплоем», «прогони SEO-чеклист по странице», «page QA», «/page-qa <path>». Это быстрая проверка ОДНОЙ страницы; полный аудит сайта — /seo-audit.
---

# Skill: page-qa

Исполняемая форма `SEO-CHECKLIST.md` — pre-deploy проверка одной страницы. Read-only: находит блокеры, не правит.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

Канонический чеклист — `$UNIVERSAL_RULES/SEO-CHECKLIST.md` (11 блоков: meta/head, структура, ссылки, schema, images, контент, FAQ, дизайн, технические, URL, post-deploy).

## Когда вызывать

Перед публикацией любой страницы. Для одной страницы — этот скилл; для всего сайта — `/seo-audit`.

## Критические блокеры (НЕ деплоить если)

1. Нет canonical · 2. Title >60 или пустой · 3. Нет H1 или >1 H1 · 4. FAQ JSON-LD ≠ HTML ·
5. Internal links <3 · 6. External без nofollow · 7. Images без alt/width/height ·
8. Выдуманные данные (несуществующие законы/суммы/регуляторы) · 9. Нет OG tags ·
10. Упоминание другого проекта · 11. Горизонтальная прокрутка на мобиле.

## Быстрая проверка (bash)

```bash
P=output/<path>/index.html
grep -c '<link rel="canonical"' "$P"            # = 1
grep -c '<h1' "$P"                               # = 1
grep -c 'rel="nofollow noopener noreferrer"' "$P" # > 0
grep -c 'FAQPage' "$P"                           # = 1 (если есть FAQ)
grep -c 'overflow-x' "$P"                        # >= 1
grep -c '—' "$P"                                 # em-dash в title/meta = 0
```

## Выход

Список блокеров (если есть) с указанием места. 0 блокеров = можно деплоить (`/deploy`).
