# RULE: SCHEMA DECISION TREE
# Универсальное правило: какой schema-тип использовать на каком типе страницы.
# Применять при структурировании (Шаг 3.4 PIPELINE) и при автогенерации schema (RULE-AUTOMATION).

> **Принцип:** Schema — это явная аннотация типа страницы. Кто-то одно решение принимает за нас (Article на blog), кто-то спорный (Service vs LegalService). Этот rule — единое дерево решений.
>
> **Связанные правила:** [RULE-SEO.md](RULE-SEO.md) (общие schema rules) · [RULE-AUTOMATION.md](RULE-AUTOMATION.md) (`add_schema.js`) · [RULE-PERSONAS.md](RULE-PERSONAS.md) (Person schema) · [RULE-AUTHORS.md](RULE-AUTHORS.md) (Article author) · [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) (BreadcrumbList)

---

## ОБЯЗАТЕЛЬНЫЙ МИНИМУМ (на КАЖДОЙ странице)

1. **`Organization`** (через global `#organization`) — определена один раз в global schema, везде ссылается через `@id`.
2. **`WebSite`** (через global `#website`) — определена один раз.
3. **`WebPage`** (или type-specific override) — определяет страницу.
4. **`BreadcrumbList`** — на всех страницах кроме homepage.

---

## ДЕРЕВО ВЫБОРА — TYPE-SPECIFIC SCHEMA

### Homepage `/`
- `WebPage` + `@type: WebSite` (с `potentialAction: SearchAction` если есть on-site search)
- `Organization` (полная, не через `@id`)
- BreadcrumbList — НЕТ (это корень)

### Service / commercial landing `/services/{slug}/`, `/{service-slug}/`
- **`Service`** (главный) + `WebPage`
  - `serviceType`: «Company formation», «Tax accounting» и т.д.
  - `provider`: `@id` Organization
  - `areaServed`: «Switzerland», «Zurich», и т.д.
  - `offers` (если есть конкретные пакеты с ценами): `Offer` или `AggregateOffer`
- Если нужна **локализация** (один офис обслуживает регион): добавить `LocalBusiness` (см. ниже).
- BreadcrumbList
- FAQPage (если есть FAQ блок)

### Legal/finance specialised service
- Вместо `Service`: **`ProfessionalService`** или более специфический подтип:
  - `LegalService` (юридические услуги)
  - `AccountingService` (бухгалтерия)
  - `FinancialService` (финансовый advisory)
- Все остальные поля как у `Service`.

### Pillar / hub guide `/guides/{topic}/`
- **`Article`** (subtype `TechArticle` если технический, или плоский `Article`)
- `headline`, `datePublished`, `dateModified`
- `author`: `@id` Person
- `reviewedBy`: `@id` Person (на YMYL обязательно)
- `publisher`: `@id` Organization
- `mainEntityOfPage`: `WebPage` self-id
- BreadcrumbList
- FAQPage (если есть FAQ)

### Supporting guide / blog post `/guides/{slug}/` или `/blog/{slug}/`
- **`Article`** или **`BlogPosting`** (для блога)
- Те же поля что pillar.

### Comparison / vs page `/compare/{a}-vs-{b}/`
- **`Article`** + опционально **`ItemList`** в `mainEntity` если страница перечисляет N сущностей в сравнении.

### Author landing `/about/experts/{slug}/`
- **`ProfilePage`** + `mainEntity: Person`
- Person с `name`, `jobTitle`, `worksFor`, `knowsAbout`, `image`, `url`
- BreadcrumbList

### Team / about page `/about/`
- **`AboutPage`** + `WebPage`
- `mainEntity: Organization` (расширенный)

### Contact `/contact/`
- **`ContactPage`** + `WebPage`
- `Organization` с `contactPoint` (тип «customer service» / «sales»), `address`, `email`, `telephone`
- НЕ дублируем Person'ов

### Local presence `/offices/{city}/`
- **`LocalBusiness`** (или специфичный подтип: `LegalService`, `AccountingService`, etc.)
- Полный адрес: `address` (PostalAddress)
- `geo` (GeoCoordinates) — если есть
- `openingHoursSpecification`
- `telephone`, `email`
- BreadcrumbList

### Privacy / Terms / Cookie `/privacy/`, `/terms/`, `/cookie-policy/`
- `WebPage` базовый
- BreadcrumbList
- НЕТ Article, FAQPage и подобного — это служебные страницы.

### 404 `/404/`
- НЕТ schema (или минимальный `WebPage` без attribution).

### Sitemap (HTML) `/sitemap/`
- `WebPage` + опционально `SiteNavigationElement` для каждой ссылки.

---

## КОМБИНАЦИИ И ВЛОЖЕННОСТЬ

**Когда страница покрывает 2 типа:**
- Service + Article (длинный service-pillar): **`Service`** как primary + `mainEntityOfPage: WebPage` + Article information в виде `description` и `BreadcrumbList`. НЕ добавлять `Article` отдельно — путаница для Google.
- LocalBusiness + Service: использовать `LocalBusiness` (он inherit от `Service`/`Organization`).
- ProfessionalService + LocalBusiness: использовать **`LegalService` / `AccountingService`** (они multi-inherit).

**FAQPage всегда отдельный объект**, не вложенный в Article. Через `@graph` массив:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "Service", "@id": "...#service", ... },
    { "@type": "WebPage", "@id": "...#webpage", ... },
    { "@type": "BreadcrumbList", "@id": "...#breadcrumbs", ... },
    { "@type": "FAQPage", "@id": "...#faq", "mainEntity": [...] }
  ]
}
```

---

## SCHEMA-PER-TYPE QUICK MATRIX

| Page type | Primary | Required | Optional |
|---|---|---|---|
| Homepage | `WebPage` + `WebSite` + `Organization` | — | `SearchAction`, `SiteNavigationElement` |
| Service / service-landing | `Service` (or `ProfessionalService` subtype) | `WebPage`, `BreadcrumbList`, `Organization @id` | `FAQPage`, `Offer`, `AggregateRating` (если есть real reviews) |
| Pillar guide | `Article` | `WebPage`, `BreadcrumbList`, `Person author @id`, `Organization publisher @id` | `FAQPage`, `reviewedBy` |
| Supporting guide | `Article` / `BlogPosting` | `WebPage`, `BreadcrumbList`, `author`, `publisher` | `FAQPage`, `reviewedBy` |
| Author profile | `ProfilePage` + `Person` | `BreadcrumbList`, `Organization worksFor @id` | `sameAs` для public profiles |
| About | `AboutPage` + `Organization` | `WebPage`, `BreadcrumbList` | — |
| Contact | `ContactPage` | `WebPage`, `BreadcrumbList`, `Organization contactPoint` | — |
| Local office | `LocalBusiness` (or service-subtype) | `address`, `geo`, `openingHours`, `BreadcrumbList` | `aggregateRating` |
| Privacy / Terms / Cookie | `WebPage` | `BreadcrumbList` | — |
| 404 | — | — | — |

---

## ATTRIBUTION RULES

1. **`@id` для всего, что ре-используется.** Organization, Person, WebSite — определяются один раз, везде через `@id`.
2. **`@id` URL-style:** `https://{domain}/path/#fragment-id` (e.g. `https://example.com/#organization`).
3. **`mainEntityOfPage`** — связывает основной объект с WebPage. Article имеет `mainEntityOfPage: { "@id": "...#webpage" }`.
4. **`isPartOf`** — связывает WebPage с WebSite: `isPartOf: { "@id": "...#website" }`.
5. **Person `author` / `reviewedBy`** — через `@id`, не inline plain object.

---

## ВАЛИДАЦИЯ

Перед деплоем каждой страницы:
1. **Schema.org validator** (validator.schema.org) — нет structural errors.
2. **Google Rich Results Test** (search.google.com/test/rich-results) — eligible for rich result, нет critical issues.
3. **Все `@id` resolve** — нет dangling references.
4. **JSON-LD валидный JSON** — passes JSON.parse.
5. **Title-поле JSON-LD совпадает с `<title>` страницы** — `headline` (Article/BlogPosting) или `name` (WebPage/Service/Product/CollectionPage/ProfilePage) = `<title>` слово-в-слово (допустимо без хвоста `| Brand`). Правишь title — синхронизируй JSON-LD в том же коммите. Длинное тире `—` запрещено и здесь. См. [RULE-TITLE-META.md](RULE-TITLE-META.md) § Синхронизация TITLE ↔ JSON-LD.

См. также `add_schema.js` в [RULE-AUTOMATION.md](RULE-AUTOMATION.md).

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Каждая страница имеет минимум 4 schema-объекта** (Organization @id ref + WebSite @id ref + WebPage + BreadcrumbList), кроме homepage и 404.
2. **Type-specific schema выбирается из дерева выше**, не «WebPage везде и достаточно».
3. **`@graph`-массив** — стандарт. Не плодим N отдельных `<script type="application/ld+json">` блоков.
4. **Person и Organization** — определяются с полным набором полей на одной странице, везде иначе через `@id`.
5. **FAQPage** — только если на странице ВИДИМЫЙ FAQ-блок, и contents идентичны слово-в-слово.
5a. **Title-поле (`name`/`headline`) синхронизировано с `<title>`** — без расхождений, без длинного тире.
6. **Не использовать deprecated types** (e.g. `BlogPosting` deprecated не везде, но `BlogPost` — да; `Restaurant` ОК, `RestaurantReservation` deprecated).
7. **AggregateRating** — только если есть реальные подтверждаемые отзывы с источником. Иначе нарушение Google guidelines.

---

## ЧТО ЗАПРЕЩЕНО

- Schema на странице, которой нет в индексе (noindex + schema = противоречие).
- `FAQPage` без видимого FAQ HTML.
- `AggregateRating` без реальных reviews.
- `Article` на homepage.
- `Service` без `provider` или с inline plain object вместо Organization @id.
- `Person.email` персональный (см. [RULE-PERSONAS.md](RULE-PERSONAS.md)).
- Дублирование `@id` (один и тот же `@id` для двух разных объектов).
- Schema, которая утверждает факт, не подкреплённый видимым контентом (e.g. `priceRange: $$$` без видимых цен).

---

## АНТИПАТТЕРНЫ

1. **«WebPage везде»** — упускаем rich result eligibility.
2. **HowTo для service-страницы** (deprecated for Google rich results since 2024).
3. **FAQPage spam** — 30 FAQ дублируют содержимое статьи без visible HTML.
4. **`Article` + `Service` оба primary** — Google сбит с толку.
5. **Person inline в author** вместо `@id` reference на ProfilePage Person.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-SEO.md](RULE-SEO.md) | Базовые schema rules + global Organization/WebSite. |
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | `add_schema.js` использует это дерево для генерации. |
| [RULE-PERSONAS.md](RULE-PERSONAS.md) | Person schema для каждой персоны. |
| [RULE-AUTHORS.md](RULE-AUTHORS.md) | author/reviewedBy attribution в Article. |
| [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) | BreadcrumbList генерируется из silo-карты. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 3.4 — план schema до написания HTML. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: schema валидна, type-specific присутствует. |

---

*Этот файл — обязательный. Используется при структуре каждой страницы и при автогенерации.*
