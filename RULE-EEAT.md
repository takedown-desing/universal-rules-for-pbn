# RULE: EEAT EXECUTION
# Универсальное правило: операционализация Experience / Expertise / Authoritativeness / Trustworthiness на каждой странице.
# Применять при структурировании (Шаг 3 PIPELINE) и при QA перед деплоем.

> **Принцип:** EEAT — это не «слова о доверии», а конкретные блоки на странице, которые можно проверить чек-листом. Если блока нет в HTML и в schema — сигнала нет.
>
> **Связанные правила:** [RULE-PERSONAS.md](RULE-PERSONAS.md) (Expertise источник) · [RULE-AUTHORS.md](RULE-AUTHORS.md) (Author/Reviewer attribution) · [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) (Authority sources) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 3.5 EEAT closure) · [SEO-CHECKLIST.md](SEO-CHECKLIST.md) (pre-deploy QA)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Любая YMYL-страница (legal, financial, medical, tax) | **ДА — полный EEAT** |
| Pillar / hub / комплексный гайд | **ДА — полный EEAT** |
| Service / landing | **ДА** — упрощённый набор (Experience + Authority обязательны) |
| Supporting guide | **ДА** — минимальный набор (Author byline + 2 outbound auth) |
| Privacy / Terms / Cookie / 404 / Sitemap | НЕТ |
| Homepage | частично (Org schema + Trust badges, без author byline) |

---

## ЧЕТЫРЕ СИГНАЛА — ОПЕРАЦИОНАЛИЗАЦИЯ

### E¹ — EXPERIENCE («мы это делали»)

**Что это:** доказательства практического выполнения работы (не теоретическое знание).

**Как реализуется на странице:**
1. **«From our practice» блок** — числа компании, не персональные.
   - Кумулятивные: «Our office filed 200+ AG registrations since 2018»
   - Median timelines: «Median time from KYC start to commercial-register entry: 11 working days»
   - Common rejections: «In our practice, the most frequent rejection cause is ...»
2. **Case-mention** (без раскрытия клиента): «We assisted a German fintech holding through ...»
3. **Process screenshots / templates** — UI регистра, blank application form, sample certificate (с замазанными данными).

**Запрещено:** псевдо-числа без подтверждения в реальной CRM/practice. Если у проекта нет реальной практики — Experience-блок ставить только после первого месяца реальной работы либо вообще не ставить.

### E² — EXPERTISE («у нас есть квалифицированные люди»)

**Что это:** видимые специалисты с темо-релевантной специализацией.

**Как реализуется:**
1. **Visible byline** — author + role + дата (см. [RULE-AUTHORS.md](RULE-AUTHORS.md)).
2. **Author landing page** `/about/experts/{slug}/` — биография по [RULE-PERSONAS.md](RULE-PERSONAS.md).
3. **`Person` schema** на landing + `author` reference в Article schema.
4. **Reviewed-by** (для YMYL обязательно).
5. **Expert quotes** в теле статьи: «{Author name} notes: ...» — короткие inline-вставки от автора.

**Запрещено:** invented credentials (см. [RULE-PERSONAS.md §Universal forbidden](RULE-PERSONAS.md)).

### A — AUTHORITATIVENESS («нас цитирует/принимает экосистема»)

**Что это:** признание извне.

**Как реализуется:**
1. **Outbound auth-links** на регуляторов / статуты (минимум 6 на YMYL — см. [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md)).
2. **Inbound от тематически релевантных доменов** (не наша задача — задача link-building, но факт ссылок укрепляет Authority).
3. **`sameAs` в Organization schema** — линки на нашу регистрацию у регулятора (если есть и публично проверяемо), на профиль в каталоге торговой палаты.
4. **Mentions без ссылки** — Brand mentions работают (Google measures branded queries).

### T — TRUSTWORTHINESS («нам можно доверять как бизнесу»)

**Что это:** видимые элементы trust-signaling и technical hygiene.

**Как реализуется:**
1. **Footer hygiene:**
   - Legal entity name + registration number
   - Registered address
   - Public email + form link
   - Privacy / Terms / Cookie links
2. **HTTPS + HSTS** (см. [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md)).
3. **Cookie banner** + visible privacy controls.
4. **Disclaimer** для legal/financial/medical контента: «This is general information, not legal advice. Consult licensed counsel for your specific case.»
5. **Last updated date** видимый возле H1 и в Article schema `dateModified`.
6. **Contact-страница с реальными данными** — не «hello@ + form-only».
7. **Schema.org `Organization`** глобально, с `address`, `contactPoint`, `legalName`, `vatID` (если есть), `sameAs`.

---

## ПЕР-СТРАНИЦА МИНИМАЛЬНЫЕ БЛОКИ

| Блок | YMYL pillar / service | Non-YMYL pillar | Supporting | Service landing |
|---|---|---|---|---|
| Visible byline (E²) | ✅ | ✅ | ✅ | ✅ |
| Reviewed-by (E²/A) | ✅ | ✅ | optional | ✅ |
| `Person` + `Article` schema with author/reviewedBy `@id` | ✅ | ✅ | ✅ | ✅ |
| «From our practice» block (E¹) | ✅ | optional | optional | ✅ |
| Outbound auth-links (A) | ≥ 6 | ≥ 4 | ≥ 2 | ≥ 4 |
| Disclaimer (T) | ✅ | optional | optional | optional |
| Last-updated date visible (T) | ✅ | ✅ | ✅ | optional |
| FAQ 10–15 with FAQPage schema (covers PAA → trust) | ✅ | ✅ | optional | optional |
| Footer with legal entity + address + Privacy/Terms (T) | ✅ глобально | ✅ глобально | ✅ глобально | ✅ глобально |

---

## EEAT АУДИТ-ЧЕКЛИСТ (per-page)

Прогонять перед деплоем. 11 пунктов. Любой ❌ = не деплоим.

```
[ ] E¹ Experience block present (or explicitly waived for new project)
[ ] E² Author byline visible with name + role + date
[ ] E² Author has /about/experts/{slug}/ page with Person schema
[ ] E² Reviewed-by visible (YMYL only)
[ ] A  Outbound auth-links ≥ minimum (per page type table)
[ ] A  All outbound auth-links from AUTHORITY-SOURCES.md whitelist
[ ] A  Outbound have rel="nofollow noopener" target="_blank"
[ ] T  Footer has legal entity + address + Privacy/Terms/Cookie links
[ ] T  Last-updated date visible near H1 and in dateModified schema
[ ] T  Disclaimer present (YMYL)
[ ] T  HTTPS + valid SSL + HSTS header
```

---

## ANTI-PATTERN HALL OF SHAME

1. **«Years of experience: 20+» без указания людей** — generic claim, ноль EEAT.
2. **«Our team of experts»** без перечисления имён.
3. **«As featured in [logos]» без ссылок и без реальных публикаций.**
4. **Trust badges (PCI / ISO / GDPR) без верификации** — Google проверяет, фейковый badge палится.
5. **«Best [service] in [country]»** без обоснования.
6. **Disclaimer спрятан в `display:none`.**
7. **Outbound auth-links все на homepage регулятора, ни одного deep-link.**
8. **Reviewed-by без даты.**
9. **Two-author blogpost с одним и тем же человеком в author и reviewer.**
10. **Article schema без `author` или с inline plain string** — должен быть `@id` reference на Person.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **EEAT блоки = HTML + schema.** Только в schema без visible HTML — нерабочий сигнал. Только в HTML без schema — слабый сигнал. Нужно оба.
2. **Каждый Experience-факт трассируется.** Если «80+ filings», то существует CRM-выборка. Не пишем числа из головы.
3. **Reviewer на YMYL обязателен.** Без reviewed-by YMYL не публикуется.
4. **Last updated отражает реальное обновление.** Не «date freshness gaming».
5. **Disclaimer на YMYL обязателен.** Один шаблонный, в footer + при необходимости inline в начале статьи.
6. **Outbound auth — только из whitelist** ([RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md)).

---

## ЧТО ЗАПРЕЩЕНО

- Generic «we are experts / we are trusted» без сущностного контента.
- Скрывать EEAT блоки от пользователя через CSS / off-screen positioning.
- Использовать stock-фотографии «команды» без указания, что это иллюстрация.
- Award/credential schema без публично-проверяемого источника.
- Trust badges без права использования (логотипы регуляторов / СМИ без согласия).
- Дублировать byline блок в формате «10 авторов на одну страницу» — это один из паттернов LLM-detection.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-PERSONAS.md](RULE-PERSONAS.md) | Источник Expertise — кто пишет, кто review. |
| [RULE-AUTHORS.md](RULE-AUTHORS.md) | Маппинг автор/ревьюер на тему, byline HTML. |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Authority outbound links — whitelist. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 3.5 — план EEAT-блоков ДО написания. |
| [RULE-SEO.md](RULE-SEO.md) / [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | Schema attribution для author/reviewer/organization. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | EEAT 11-point checklist встроен в pre-deploy QA. |
| [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md) | T.E.E.A. monthly audit — расширенная версия. |

---

*Этот файл — обязательный элемент. EEAT встраивается на этапе структуры, не довешивается перед деплоем.*
