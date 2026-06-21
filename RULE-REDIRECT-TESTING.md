# RULE: REDIRECT & LINK HEALTH TESTING
# Универсальное правило: после-деплойная валидация редиректов, 404, orphan-страниц, redirect-chains.
# Применять после каждого деплоя + в составе квартального аудита.

> **Принцип:** редирект, который не проверен — это будущий 404 или цикл. Линк, который не проверен — будущая утечка trust signal. Тестируем системно, не вручную.
>
> **Связанные правила:** [RULE-404-REDIRECTS.md](RULE-404-REDIRECTS.md) (как структурировать) · [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md) (где живут `_redirects`) · [RULE-AUTOMATION.md](RULE-AUTOMATION.md) (`generate_redirects.js`) · [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) (orphan check) · [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) (outbound link health)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| После каждого deploy | **ДА** — smoke test (см. §1) |
| Еженедельно | **ДА** — automated link checker (см. §2) |
| Ежеквартально | **ДА** — full audit (см. §3) |
| После URL-структурного изменения (cluster split / merge / rename) | **ДА** — full re-test |
| После добавления / удаления страницы | **ДА** — orphan check |

---

## §1 SMOKE TEST (после каждого deploy)

Цель: убедиться, что свежий деплой не сломал критичные пути. Длительность: < 2 минут.

**Чек-лист:**
1. **Homepage** возвращает 200 + правильный canonical.
2. **Каждая новая страница** из этого деплоя возвращает 200.
3. **Старый URL → новый URL** (если в этом деплое были redirect-changes): 301 single-hop, не 302, не 200, не chain.
4. **Sitemap.xml** доступен (200) и валиден (XML parsable, все URL в sitemap возвращают 200).
5. **Robots.txt** доступен и не блокирует production-страницы.
6. **404 страница** возвращает 404 (не 200 с 404-content — это soft-404).
7. **HTTPS работает** на всех маршрутах. HTTP redirects to HTTPS как 301.

**Минимальный набор curl-команд:**

```bash
curl -I https://{domain}/ | grep -E "HTTP|location|x-robots"
curl -I https://{domain}/{new-page}/ | grep "HTTP"
curl -I https://{domain}/{old-url} | grep -E "HTTP|location"
curl -s https://{domain}/sitemap.xml | head -20
curl -I https://{domain}/this-url-must-not-exist | grep "HTTP"
curl -I http://{domain}/ | grep -E "HTTP|location"
```

Любой неверный ответ → **rollback или hotfix перед следующим деплоем**.

---

## §2 ЕЖЕНЕДЕЛЬНЫЙ AUTOMATED LINK CHECKER

Прогонять автоматизированно (cron / GitHub Actions). Длительность: < 10 минут на средний сайт.

**Что проверяем:**

1. **Internal links** — все ссылки между страницами проекта возвращают 200, не 301/302/404.
2. **Outbound auth-links** — все external из [AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) возвращают 200.
3. **Sitemap consistency** — все URL в `sitemap.xml` доступны.
4. **Canonical consistency** — у каждой страницы `<link rel="canonical">` указывает на саму себя (или явный другой URL — должно быть осознанным решением).

**Инструменты:**
- Screaming Frog SEO Spider (CLI mode)
- `lychee` (CLI link checker, открытый)
- `linkinator` (Node.js)
- кастомный Python с `requests` + `beautifulsoup`

**Action на ошибки:**
- 404 internal → починить ссылку или удалить страницу-источник.
- 301/302 internal → обновить ссылку на финальный URL (не редирект).
- 404 outbound auth → пометить в `AUTHORITY-SOURCES.md` как broken, найти замену, обновить страницы.
- 500+ outbound → re-check через 24ч (может быть временно), потом эскалация.

---

## §3 КВАРТАЛЬНЫЙ FULL AUDIT

Длительность: 1–4 часа. Делается после квартального ре-кластера.

**Покрытие:**

### 3.1 Redirect chains
- Не должно быть `A → B → C` (каждый redirect — single hop).
- Если найдены — сократить до `A → C` напрямую (изменить `_redirects`).

### 3.2 Redirect loops
- `A → B → A` — fatal, страница недоступна.
- Чек через `curl --max-redirs 5`.

### 3.3 Orphan pages
- Все страницы из sitemap имеют ≥ 1 inbound internal link (см. [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) §Orphans).
- Crawl: Screaming Frog → Internal Links report → фильтр Inlinks = 0.
- Action: добавить inbound из логичной родительской страницы или удалить страницу.

### 3.4 Soft 404s
- Страницы, возвращающие 200 с пустым или ошибочным контентом.
- Чек: GSC Coverage report → «Submitted URL seems to be a Soft 404».
- Action: либо вернуть 404 явно, либо доработать контент.

### 3.5 Deep 404 internal anchors
- `#section-id` ссылки, где `section-id` не существует на target.
- Часто после рестрктуризации страницы.
- Чек: regex `href="[^"]*#`, validate каждый anchor по target HTML.

### 3.6 Redirect rules audit
- `_redirects` файл (Cloudflare Pages format) или эквивалент:
  - Нет дубликатов.
  - Нет противоречий (один from → два разных to).
  - Wildcard rules не перекрывают конкретные (порядок важен в Cloudflare).
- Финальный размер `_redirects` < 100 строк (обычно). Если больше — значит URL-структура нестабильна, копится legacy.

### 3.7 Old → new URL pairs traceable
- Каждый legacy URL, заменённый на новый, имеет 301 в `_redirects`.
- Чек: список всех URL когда-либо опубликованных (из `git log` или старых sitemaps) → по каждому проверить, что либо 200, либо 301 на актуальный.

---

## АРТЕФАКТ: `audits/redirect-health-{YYYY-MM-DD}.md`

После full audit сохранять отчёт:

```markdown
# Redirect & link health audit — {YYYY-MM-DD}

## Smoke test result
- Homepage: ✅ 200
- New pages this period: ✅ all 200
- Sitemap: ✅ valid, {N} URLs all 200
- 404 page: ✅ returns 404
- HTTPS enforced: ✅

## Internal links
- Total internal links checked: {N}
- Broken (404): {M}
  - {url} → {target} (action: {fix/remove})
- Through 301/302: {K}
  - {url} → {old} → {new} (action: update source link to point to {new})

## Outbound auth-links
- Total checked: {N}
- Broken: {M}
  - {url} → {source-id from AUTHORITY-SOURCES.md} (action: replace)

## Orphans
- Total orphan pages: {N}
- {url} (action: add inbound from {logical parent} OR remove)

## Redirect chains
- Found: {N}
- Each fixed in `_redirects`: yes/no

## Redirect loops
- Found: 0 / {N} (FATAL if > 0)

## Soft 404s
- Found in GSC: {N}
- Action plan per URL

## `_redirects` file health
- Size: {N} lines
- Duplicates: 0 / {M}
- Conflicts: 0 / {M}
```

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Smoke test обязателен после каждого deploy.** Без проверки — деплой считается незавершённым.
2. **301, не 302** для permanent moves.
3. **Single-hop redirects.** Никаких A → B → C.
4. **Никаких redirect loops.** Это fatal.
5. **Orphan = блокер деплоя** новой страницы без plan'a inbound link.
6. **Internal links на финальный URL.** Не «через redirect — потерпит».
7. **Quarterly full audit обязателен.** Накопленные мелкие проблемы за 3 месяца = большая проблема.

---

## ЧТО ЗАПРЕЩЕНО

- 302 для permanent move.
- Soft 404 (200 + «not found» content).
- Redirect chains длиннее 1 hop.
- Redirect loops.
- Orphan pages в production sitemap.
- Internal link на URL, который через 301.
- Удалять страницу из деплоя без добавления 301 на её замену или родительский раздел.
- `_redirects` правки руками без коммита (потеря изменений при следующем generate_redirects).

---

## АНТИПАТТЕРНЫ

1. **«Опубликовали — поправили битые ссылки потом»** — потом не наступает.
2. **301 на homepage всех удалённых страниц** — теряются rankings (URL-уровень canonical signals).
3. **`_redirects` накопил 500+ legacy entries** — неконтролируемый legacy.
4. **Wildcard перед specific rule** в Cloudflare `_redirects` — wildcard выигрывает, specific игнорируется.
5. **Quarterly audit «когда-нибудь сделаем»** — никогда не сделаем.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-404-REDIRECTS.md](RULE-404-REDIRECTS.md) | Структура и правила. |
| [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md) | Где живут `_redirects` (Cloudflare Pages). |
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | `generate_redirects.js` — источник правды. |
| [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) | Orphan check связан с silo. |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Outbound link health = quarterly refresh whitelist. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Smoke test встроен в pre-deploy блокеры. |
| [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md) | Monthly audit включает link health. |

---

*Этот файл — обязательный. Smoke test после каждого deploy, weekly automated check, quarterly full audit.*
