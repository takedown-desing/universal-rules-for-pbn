# SEO-CHECKLIST.md — Полный SEO чек-лист для каждой страницы
# Ссылка на центральный файл: → MASTER.md
# Проверять ПО КАЖДОЙ СТРАНИЦЕ перед деплоем!

---

> **Дополнительный технический чеклист (RU):** [Чек лист на технический, SEO аудит сайта и аудит индексации.md](Чек%20лист%20на%20технический,%20SEO%20аудит%20сайта%20и%20аудит%20индексации.md) — индексация (GSC coverage / `site:` оператор / Screaming Frog), серверные редиректы, robots/canonical конфликты. Использовать при полном техаудите сайта (раз в квартал) параллельно с [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md).

## БЛОК 0: PAGE CREATION PIPELINE (обязательно ДО написания страницы)

> Для любой коммерческой страницы — следовать полному 4-шаговому pipeline из [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md): research → brief → structure → page.
> Детали SERP-исследования (шаг 3.4) — [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md).

- [ ] Шаг 1 (research): первоисточники (regulator + statute + tax) получены через WebFetch, источники задокументированы
- [ ] Шаг 2 (brief): файл `drafts/briefs/{slug}.md` заполнен по шаблону, все цифры/даты с URL-цитатами
- [ ] Шаг 3.1 (SERP): top-10 собрана, top-3 competitor scrape, PAA выписаны → `drafts/serp-research/{slug}.md`
- [ ] Шаг 3.2 (structure): H2-карта (≥8 H2), FAQ 10–15 тем, schema-карта, internal links plan, images plan, word count target
- [ ] Шаг 3.3 (EEAT): «From our practice» plan, byline+reviewer, outbound auth-links 6–12, disclaimer link
- [ ] Только после всех шагов → переход к БЛОКУ 1 (HTML implementation)

---

## БЛОК 1: META & HEAD

- [ ] `<html lang="en">`
- [ ] `<meta charset="UTF-8">`
- [ ] `<meta name="viewport" content="width=device-width, initial-scale=1.0">`
- [ ] **Title tag:** 50-60 символов, primary keyword в начале, separator только `|`, **без длинного тире `—`**
- [ ] **Meta description:** 150-160 символов, primary keyword + CTA, **без длинного тире `—`**
- [ ] **Все meta-теги (OG/Twitter) без длинного тире `—`**
- [ ] **Canonical:** `<link rel="canonical" href="https://legal-support.example/[path]/">` (self-referencing, trailing slash, https, без www)
- [ ] **Favicon:** svg + png fallback
- [ ] **OG tags:** og:title, og:description, og:url, og:type, og:image, og:site_name, og:locale
- [ ] **Twitter cards:** card, title, description, image
- [ ] **Preconnect:** Google Fonts

---

## БЛОК 2: СТРУКТУРА КОНТЕНТА

- [ ] **H1:** ровно один, primary keyword
- [ ] **H2:** 3-8 штук, семантические ключевые слова
- [ ] **Иерархия:** H1 → H2 → H3 (не прыгать)
- [ ] **Первые 100 слов:** содержат primary keyword
- [ ] **Keyword density:** 1-2%
- [ ] **Word count:** соответствует типу (см. RULES-SEO.md → Section 7)

---

## БЛОК 3: ССЫЛКИ

### Внутренние
- [ ] Минимум **5 внутренних ссылок** (не считая header/footer)
- [ ] Якоря **вариативные** и содержат **ключевые слова**
- [ ] Есть CTA на `/contact/`
- [ ] Есть Expert block → `/team/[expert-slug]/`
- [ ] Есть Related Services (3-4 ссылки)
- [ ] Breadcrumbs корректны
- [ ] Support page ссылается на свой Pillar в первых 300 словах (правило R1)

### Внешние
- [ ] Все: `rel="nofollow noopener noreferrer" target="_blank"`
- [ ] Ссылки на авторитетные бельгийские источники (economie.fgov.be, finances.belgium.be, fsma.be)
- [ ] Нет битых ссылок

---

## БЛОК 4: SCHEMA.ORG

- [ ] **Organization / LegalService** schema
- [ ] **BreadcrumbList** (кроме homepage)
- [ ] **Service** (сервисные страницы)
- [ ] **Article** (блог) — с author → Person
- [ ] **FAQPage** (если есть FAQ)
- [ ] FAQ JSON-LD **синхронизирован** с HTML FAQ
- [ ] **Title в JSON-LD (`name`/`headline`) совпадает с `<title>` слово-в-слово** (правишь одно — синхронизируй второе)
- [ ] **Person** schema на `/team/[name]/` страницах
- [ ] JSON-LD валиден

---

## БЛОК 5: ИЗОБРАЖЕНИЯ И ИНФОГРАФИКА

- [ ] **Hero + 2 inline фото скачаны с Pexels**, тематичные (не generic-сток), оптимизированы — см. [RULE-IMAGES §Pexels](RULE-IMAGES.md)
- [ ] **Hero image** (1200x630), `loading="eager"`
- [ ] Все `<img>` имеют **alt**, **width**, **height**
- [ ] `decoding="async"`, `object-fit: cover`
- [ ] OG:image мета-тег (1200x630)
- [ ] **Ровно 2 инфографики** на странице услуги/статье — в **HTML/SVG**, НЕ растром, тематично размещены в нужных абзацах, адаптивны (desktop row → mobile column), числа из брифа — см. [RULE-INFOGRAPHICS](RULE-INFOGRAPHICS.md)

---

## БЛОК 6: КОНТЕНТ

- [ ] **Факты проверены:** закон, регулятор, стоимость, сроки
- [ ] **Belgian specifics** правильные (BV/SRL capital, регуляторы SPF/FSMA/KBO)
- [ ] **Уникальный контент** — не дублирует другие страницы
- [ ] **Год 2026** где уместно
- [ ] **CTA:** hero + after key section + before footer (минимум 3)
- [ ] **Expert block** с профильным специалистом (см. MASTER.md → Автор-страница mapping)
- [ ] **Related Services** (3-4 ссылки)
- [ ] **Нет упоминаний** другого проекта (other-project и др.)

---

## БЛОК 7: FAQ

- [ ] **10-15 вопросов**, практические
- [ ] Ответы **2-4 предложения**
- [ ] Аккордеон **работает** (JS)
- [ ] **FAQPage JSON-LD** синхронизирован с HTML
- [ ] Вопросы содержат **ключевые слова**
- [ ] Вопросы покрывают People Also Ask из SERP

---

## БЛОК 8: ДИЗАЙН

- [ ] **Цвета** соответствуют палитре (красный + жёлтый + белый + тёмный footer)
- [ ] Шрифт подключён
- [ ] **Responsive:** все breakpoints работают (1200, 1024, 768, 480, 320)
- [ ] **Бургер-меню** на мобильном
- [ ] **Хедер-меню — дропдаун** для каждого пункта с подстраницами (Services, Locations, Blog→категории); plain link только для childless-страниц типа Contact
- [ ] **MOBILE_CSS блок** присутствует
- [ ] **Инфографики** адаптивны (desktop: row, mobile: column)
- [ ] Нет **горизонтальной прокрутки** на любом разрешении

---

## БЛОК 9: ТЕХНИЧЕСКИЕ

- [ ] **Responsive:** 320-1400px+
- [ ] **Нет console errors**
- [ ] **Формы** отправляют на email (info@legal-support.example) + Telegram
- [ ] **Навигация** и **Footer** корректны
- [ ] **box-sizing: border-box** глобально
- [ ] **overflow-x: hidden** на body

---

## БЛОК 10: URL & REDIRECTS

- [ ] URL **lowercase**, дефисы, primary keyword
- [ ] **Trailing slash** (`/company-registration-belgium/`)
- [ ] Глубина max **2 уровня**
- [ ] Canonical совпадает с реальным URL

---

## БЛОК 11: POST-DEPLOY

- [ ] Страница открывается (не 404/500)
- [ ] **sitemap.xml** содержит страницу
- [ ] **robots.txt** не блокирует
- [ ] Schema **валидна** (Rich Results Test)
- [ ] **Mobile** OK
- [ ] **Redirects** работают (no-slash → slash, index.html → clean)
- [ ] **Формы** работают (email + Telegram)

---

## КРИТИЧЕСКИЕ БЛОКЕРЫ (НЕ деплоить если)

1. Нет canonical URL
2. Title > 60 символов или пустой
3. Нет H1 или > 1 H1
4. FAQ JSON-LD не синхронизирован с HTML
5. Internal links < 3
6. External links без nofollow
7. Изображения без alt/width/height
8. Выдуманные данные (несуществующие законы, неверные суммы, неправильные регуляторы)
9. Нет OG tags
10. Упоминание другого проекта (other-project и др.)
11. Горизонтальная прокрутка на мобильном

---

## БЫСТРАЯ ПРОВЕРКА (bash)

```bash
grep -c '<link rel="canonical"' output/[path]/index.html  # = 1
grep -c '<h1' output/[path]/index.html                     # = 1
grep -c 'rel="nofollow noopener noreferrer"' output/[path]/index.html  # > 0
grep -c 'FAQPage' output/[path]/index.html                 # = 1
grep -c 'other-project' output/[path]/index.html     # = 0
grep -c 'overflow-x' output/[path]/index.html              # >= 1
```

---

*Ссылка: → MASTER.md | → RULES-SEO.md | → RULES-CONTENT.md | → RULES-DEPLOY.md*
