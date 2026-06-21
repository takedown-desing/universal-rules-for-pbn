# RULE: LOCAL SEO
# Универсальное правило: NAP-consistency, Google Business Profile, local citations, локализованная schema.
# Применять при bootstrap проекта с физическим присутствием и при добавлении нового офиса.

> **Принцип:** локальная выдача = matching между NAP (Name/Address/Phone) на сайте, в Google Business Profile, и в каталогах. Любое несоответствие = размытие сигнала. Один источник правды → копируется без вариаций.
>
> **Связанные правила:** [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) (LocalBusiness) · [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) (`/offices/{city}/`) · [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) (multi-country) · [RULE-EEAT.md](RULE-EEAT.md) (Trust signals)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Бизнес имеет физический офис | **ДА** |
| Бизнес работает по локальной услуге (legal / accounting / consulting / medical / repair) | **ДА** |
| Multi-office проект (несколько городов) | **ДА** — отдельная local-страница на офис |
| Pure online / SaaS / e-commerce без физ. адреса | НЕТ (но Organization schema + footer info всё равно нужны) |
| Multi-country проект | **ДА** + см. [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) |

---

## АРТЕФАКТ: `LOCAL-PRESENCE.md`

Лежит в корне (или `context/LOCAL-PRESENCE.md`). Источник правды по NAP всех офисов.

```markdown
# Local presence — {project}
**Updated:** YYYY-MM-DD

## Office index

| office_id | city | country | url | NAP_status | GBP_status |
|---|---|---|---|---|---|
| OFC-01 | Zurich | CH | /offices/zurich/ | published | claimed-verified |
| OFC-02 | Zug | CH | /offices/zug/ | brief-pending | not-claimed |

## OFC-01 — Zurich (master record)

### NAP — exact wording (canonical)
- **Name:** [Company Name]
- **Address (single-line):** Bahnhofstrasse 10, 8001 Zürich, Switzerland
- **Address (structured):**
  - streetAddress: Bahnhofstrasse 10
  - postalCode: 8001
  - addressLocality: Zürich
  - addressRegion: ZH
  - addressCountry: CH
- **Phone (E.164):** +41 44 123 45 67
- **Phone (display):** +41 44 123 45 67
- **Email:** info@example.com (NOT a personal email)
- **Hours:** Mon–Fri 09:00–18:00 (closed weekends, public holidays per CH calendar)

### Geo coordinates
- Latitude: 47.3719
- Longitude: 8.5403
- Source: {Google Maps / verified manually / business registry}

### Google Business Profile
- Profile URL: {URL}
- Status: claimed / verified / pending
- Categories (primary + secondary): Legal Services, Business Service
- Owner email: {separate ops account, not personal}

### Local citations (where this NAP is published)
| platform | URL | NAP match | last_verified |
|---|---|---|---|
| Local Chamber of Commerce | https://... | exact | 2026-04-15 |
| Industry directory | https://... | exact | 2026-04-15 |
| ... |

### Reviews
| platform | URL | rating | review_count | last_response |
|---|---|---|---|---|
| Google | {URL} | 4.7 | 23 | 2026-04-10 |
| Trustpilot | {URL} | 4.5 | 11 | 2026-04-12 |
```

---

## NAP CONSISTENCY — ЖЁСТКИЙ ИНВАРИАНТ

**N**ame, **A**ddress, **P**hone должны быть **слово-в-слово, символ-в-символ** идентичны на:
1. Странице офиса `/offices/{city}/`
2. Footer всех страниц (если показываем NAP в footer)
3. `LocalBusiness` schema на странице офиса
4. `Organization` schema globally
5. Google Business Profile
6. Каждой local citation
7. Социальных профилях
8. Email signature
9. Печатных материалах

**Что считается mismatch:**
- «Bahnhofstrasse 10» vs «Bahnhofstr. 10» — mismatch
- «+41 44 123 45 67» vs «044 123 45 67» — mismatch
- «Zürich» vs «Zurich» — mismatch
- «[Company Name]» vs «[Company Name short]» — mismatch

**Strategy:** один canonical wording в `LOCAL-PRESENCE.md`, все остальные источники копируют **дословно**.

---

## ОТДЕЛЬНАЯ СТРАНИЦА НА ОФИС

URL pattern: `/offices/{city-slug}/` (см. [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md)).

**Обязательные блоки страницы офиса:**

1. **H1** — `{Service} in {City}` или `{Brand} {City} office`
2. **NAP block visible** — name, address (structured), phone (clickable `tel:`), email (form-link), hours
3. **Embedded map** — Google Maps embed либо OpenStreetMap (OSM проще без API key, но Google = сильнее local signal)
4. **Directions / nearest landmarks** — «3 minutes from Zürich HB», «opposite Paradeplatz»
5. **Local team / persons** — линки на персон с этого офиса (см. [RULE-PERSONAS.md](RULE-PERSONAS.md))
6. **Local services** — что именно offered в этом офисе
7. **Local case-mentions / numbers** — «Our Zurich office handled 120 AG registrations in 2025»
8. **Reviews / testimonials** — embedded или ссылка на платформу
9. **Local schema:** `LocalBusiness` (или подтип) с полным набором полей (см. ниже)

---

## SCHEMA — LocalBusiness

```json
{
  "@context": "https://schema.org",
  "@type": "LegalService",
  "@id": "https://example.com/offices/zurich/#localbusiness",
  "name": "[Company Name] — [City] Office",
  "url": "https://example.com/offices/zurich/",
  "image": "https://example.com/images/offices/zurich-exterior.jpg",
  "logo": "https://example.com/images/logo.svg",
  "telephone": "+41 44 123 45 67",
  "email": "info@example.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Bahnhofstrasse 10",
    "addressLocality": "Zürich",
    "addressRegion": "ZH",
    "postalCode": "8001",
    "addressCountry": "CH"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 47.3719,
    "longitude": 8.5403
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
      "opens": "09:00",
      "closes": "18:00"
    }
  ],
  "priceRange": "$$",
  "areaServed": [
    { "@type": "City", "name": "Zürich" },
    { "@type": "Country", "name": "Switzerland" }
  ],
  "parentOrganization": { "@id": "https://example.com/#organization" }
}
```

**Тип:** использовать наиболее specific подтип:
- `LegalService`, `AccountingService`, `FinancialService` — для professional services
- `MedicalBusiness` — медицинские
- `Restaurant`, `Store`, `AutoRepair` — для соответствующих
- `LocalBusiness` — generic fallback

**Запрещено в schema:**
- `aggregateRating` без реальных reviews с источником.
- Inflated `priceRange`.
- Координаты «приблизительно» (должны соответствовать фактическому адресу).

---

## GOOGLE BUSINESS PROFILE (GBP)

**Минимум для каждого офиса:**

1. **Claim + verify** профиль (postcard / phone / email).
2. **Categories:** один primary + 2–4 secondary (специфичные).
3. **NAP exact match** с сайтом.
4. **Hours** + special hours (holidays).
5. **Photos:** exterior + interior + team + work-in-action (минимум 10, обновлять ежеквартально).
6. **Services / Products** — заполнить с описаниями.
7. **Posts** — публиковать минимум 1/мес (updates, offers, events).
8. **Q&A** — отвечать на каждый вопрос в течение 48 часов.
9. **Reviews** — отвечать на КАЖДЫЙ отзыв (положительный 1-2 предложения, отрицательный — конструктивно, без agression).
10. **Booking link / website link** — на page офиса, не на homepage.

**GBP — отдельная operational задача**, не часть SEO-pipeline статичного сайта. Контролируется отдельным процессом, но синхронизация NAP — обязательна.

---

## LOCAL CITATIONS

**Что:** упоминания NAP на сторонних платформах. Сильный local-trust signal.

**Где (приоритет):**

### Tier 1 — обязательно
- Local Chamber of Commerce (Торгово-промышленная палата страны / города)
- Government business registry (commercial register выписка с публичной страницей)
- Industry-specific authoritative directory (e.g. для legal: lawyer registries; для accounting: chartered accountant register)

### Tier 2 — рекомендуется
- Yellow Pages эквивалент в стране (LocalSearch, local.ch — для CH; YP.com — для US)
- Yelp (особенно для US, EU зависит от ниши)
- Bing Places
- Apple Maps (через Apple Business Connect)

### Tier 3 — по нише
- Industry trade body member directory
- Local newspaper business listings
- Niche review platforms (Trustpilot, G2, Capterra — зависит от ниши)

**Запрещено:**
- Mass-citation сервисы (BrightLocal automation OK, spam-services с 500 каталогов — нет).
- Inconsistent NAP в citation (NAP ИДЕНТИЧЕН canonical wording).
- Дубликаты в citation платформах (один профиль на платформу).

---

## REVIEWS — ПОЛИТИКА

1. **Активный сбор отзывов** — после успешной услуги direct-link на Google Review.
2. **Отвечать на ВСЕ отзывы** (положительные + отрицательные).
3. **Не покупать отзывы** — Google detection + legal risk + reputation collapse.
4. **Не stuff'ить keyword в response** («Thank you for choosing our [keyword] services in [city]» — выглядит спамно).
5. **Negative review handling:**
   - Public response: empathy + invitation to discuss offline + brief facts.
   - Не спорить публично.
   - Если отзыв fraudulent (no business relationship) — flag через GBP.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **NAP consistency = строгий инвариант.** Любое отклонение от canonical wording = блокер деплоя.
2. **Один офис = одна страница** `/offices/{city}/`. Не объединяем 5 офисов на одной странице.
3. **`LocalBusiness` schema** на каждой office-странице, со всеми обязательными полями.
4. **GBP claimed + verified** для каждого офиса до запуска local-промо.
5. **Tier 1 citations обязательны** (Chamber + registry + industry directory).
6. **Reviews response time ≤ 48h.**
7. **Photos в GBP обновляются ежеквартально** (10+ актуальных фото).

---

## ЧТО ЗАПРЕЩЕНО

- Разный wording NAP на разных страницах сайта.
- Использовать virtual office address без disclosure (Google detects + suspends GBP).
- GBP с категорией, не соответствующей реальному бизнесу.
- Покупать отзывы / fake reviews.
- Stock-фото в GBP photos.
- Один phone number на 5 разных GBP (несколько filiations с одним номером — допустимо если они юридически связаны).
- Schema `aggregateRating` без реальных публичных отзывов.
- Embed Google Maps без consent (GDPR for EU) — использовать lazy-load с consent banner.

---

## АНТИПАТТЕРНЫ

1. **«Все офисы на одной странице /contact/»** — ноль local ranking signal по конкретному городу.
2. **NAP в footer одной формулировкой, в schema — другой** — split signal.
3. **GBP без owner verification** — кто-то другой может claim'нуть.
4. **Photos = stock** — Google detects (photos must look like real biz).
5. **Игнорировать negative reviews** — сильный negative signal.
6. **Hours: «By appointment»** — пользователи не приходят, GBP ranking хуже.
7. **Service area = «Worldwide»** для local biz — теряется local relevance.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | LocalBusiness / типы. |
| [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) | `/offices/{city}/` URL pattern. |
| [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) | Per-country GBP + hreflang для multilang office pages. |
| [RULE-PERSONAS.md](RULE-PERSONAS.md) | Линки на персон с офиса. |
| [RULE-EEAT.md](RULE-EEAT.md) | NAP в footer + local schema = Trust signal. |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Local commercial register = Tier-1 outbound + citation. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: NAP exact match, schema валидна. |

---

*Этот файл — обязательный для проектов с физ. присутствием. `LOCAL-PRESENCE.md` создаётся при bootstrap.*
