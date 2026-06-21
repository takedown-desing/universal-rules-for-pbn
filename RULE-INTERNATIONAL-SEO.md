# RULE: INTERNATIONAL SEO
# Универсальное правило: hreflang, выбор архитектуры (ccTLD / subdir / subdomain), language switcher.
# Применять при bootstrap multilang-проекта и при добавлении новой локали.

> **Принцип:** язык и страна — два разных сигнала. Один контент на разных URL для разных локалей = `hreflang`. Язык всегда явно объявлен; geo-IP redirect — антипаттерн (cloaking).
>
> **Связанные правила:** [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) (locale в URL) · [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) (canonical per-locale) · [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) (inLanguage) · [RULE-LOCAL-SEO.md](RULE-LOCAL-SEO.md) (per-country presence) · [RULE-SUPERPOWERS.md §Track 3](RULE-SUPERPOWERS.md) (массовая локализация через `dispatching-parallel-agents`, template [`templates/translation-subagent-prompt.md`](templates/translation-subagent-prompt.md), батч 2–3; требует `locales/_glossary-{locale}.md` + `locales/_locale-rules-{locale}.md`)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Старт проекта с ≥ 2 языков | **ДА** — выбрать архитектуру до первой публикации |
| Добавление новой локали | **ДА** |
| Один язык, но несколько стран (en-US + en-GB + en-AU) | **ДА** — hreflang для country-targeting |
| Один язык, одна страна | НЕТ |

---

## АРХИТЕКТУРА — ВЫБОР

| Стратегия | URL pattern | Плюсы | Минусы | Когда |
|---|---|---|---|---|
| **Subdirectory** (рекомендуем по умолчанию) | `example.com/en/`, `example.com/de/` | один домен, общий backlink-профиль, легко настраивается | требует server-routing | большинство случаев |
| **Subdomain** | `en.example.com`, `de.example.com` | изолированные стеки, разные CMS | разделённый backlink-профиль (Google трактует как разные сайты) | разные команды, разные CMS, гео-инфраструктура |
| **ccTLD** | `example.ch`, `example.de`, `example.fr` | сильнейший local trust signal, локальная legal-jurisdiction | дорого (домены, hosting), нет shared authority, требует local SEO для каждого | сильный local-brand approach, регулируемые ниши с jurisdictional separation |

**Decision matrix:**
- Default → **subdirectory**.
- ccTLD → если local presence критичен (legal/financial license per country, locality в core proposition).
- Subdomain → редко оправдано в 2026, обычно legacy.

**Закрепить в `CLAUDE.md`:** `International strategy: subdirectory` + список локалей.

---

## LOCALE CODES

| Code | Что значит |
|---|---|
| `en` | English (any country) |
| `en-US` | English, United States |
| `en-GB` | English, United Kingdom |
| `de` | German (any) |
| `de-CH` | German, Switzerland |
| `de-DE` | German, Germany |
| `de-AT` | German, Austria |
| `fr` | French (any) |
| `x-default` | Fallback для всех несоответствующих локалей |

**Правила:**
- Используем **language-only код** (`en`, `de`, `fr`), если контент не различается по странам.
- **language-COUNTRY** (`en-GB`, `de-CH`), если есть country-specific content (price, legal, services).
- `x-default` обязателен — указывает «дефолтную» страницу для пользователей вне целевых локалей.
- Country code = ISO 3166-1 alpha-2 (UPPERCASE). Language code = ISO 639-1 (lowercase). Регистр **важен**.

---

## HREFLANG — РЕАЛИЗАЦИЯ

На КАЖДОЙ странице во ВСЕХ локализованных версиях — полный набор `<link rel="alternate" hreflang>`:

```html
<link rel="alternate" hreflang="en" href="https://example.com/en/company-formation/">
<link rel="alternate" hreflang="de-CH" href="https://example.com/de/firmengruendung/">
<link rel="alternate" hreflang="fr-CH" href="https://example.com/fr/creation-entreprise/">
<link rel="alternate" hreflang="x-default" href="https://example.com/en/company-formation/">
<link rel="canonical" href="https://example.com/en/company-formation/">
```

**Правила hreflang:**
1. **Reciprocity:** если A указывает на B как альтернативу, то B обязан указывать на A. Иначе Google игнорирует hreflang.
2. **Self-reference:** страница указывает себя в hreflang (английская версия имеет `hreflang="en"` ссылающийся на себя).
3. **Полный набор на каждой странице:** все локализованные версии указаны на каждой версии.
4. **Absolute URLs.** Не relative.
5. **Canonical per-locale = self.** Не «все локали → canonical английская» (это деиндексирует не-английские).
6. **x-default обязателен.**

---

## ALTERNATIVE: HREFLANG В SITEMAP

Для крупных сайтов — hreflang в `sitemap.xml`:

```xml
<url>
  <loc>https://example.com/en/company-formation/</loc>
  <xhtml:link rel="alternate" hreflang="en" href="https://example.com/en/company-formation/"/>
  <xhtml:link rel="alternate" hreflang="de-CH" href="https://example.com/de/firmengruendung/"/>
  <xhtml:link rel="alternate" hreflang="fr-CH" href="https://example.com/fr/creation-entreprise/"/>
  <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/en/company-formation/"/>
</url>
```

**Когда выбирать:** ≥ 1000 страниц × ≥ 3 локали (на каждой странице 4+ `<link>` тегов раздувают HTML).

---

## LANGUAGE SWITCHER (UX)

Виджет переключения локали. Обязателен, если есть несколько локалей.

**Правила:**
1. **Видимый, не скрытый в footer** — обычно в header.
2. **Каждая локаль на своём языке** (не «German», а «Deutsch»).
3. **Ссылка ведёт на ту же страницу в другой локали** (не на homepage). Это значит: знание соответствия URL en↔de.
4. **`hreflang` атрибут на каждой ссылке** в switcher:
   ```html
   <a href="/de/firmengruendung/" hreflang="de-CH" lang="de">Deutsch</a>
   ```
5. **Без auto-redirect** на основе IP / browser language (см. ниже).

---

## АВТО-РЕДИРЕКТ ПО ЛОКАЛИ — ЗАПРЕЩЁН

Geo-IP redirect / Accept-Language redirect для контентного routing — **soft cloaking**. Google bot заходит из США → видит EN → не видит DE контент → DE не индексируется.

**Альтернативы:**
1. **Banner / soft suggestion:** «It looks like you're in Switzerland. Visit the German version?» с кнопкой (не автоматический redirect).
2. **Cookie-based preference:** запоминаем выбор пользователя на client-side.
3. **`hreflang` + browser sees alternates:** Google автоматически показывает в SERP правильную локаль.

**Что разрешено:**
- Подсветить текущую локаль в switcher (visual cue).
- Banner с предложением (с явной кнопкой).
- Set cookie после первого выбора, использовать для default-показа language switcher.

**Что запрещено:**
- 301/302 на основе IP / Accept-Language.
- Server-side rendering разного контента для одного URL в зависимости от Accept-Language (cloaking).

---

## CONTENT ЛОКАЛИЗАЦИИ

1. **НЕ machine-translated.** Локализация = native-speaker, не Google Translate. Machine-translated content — Google Helpful Content System negative signal.
2. **Локализован URL slug** (не только `lang` атрибут):
   - ✅ `/en/company-formation/` + `/de/firmengruendung/`
   - ❌ `/en/company-formation/` + `/de/company-formation/`
3. **Локализован title, meta, OG, alt-тексты, schema fields.**
4. **Локализованы числа, даты, валюты, единицы измерения** (e.g. EN-US: `$1,000.00`, DE-CH: `CHF 1'000.00`).
5. **Локализованы примеры, имена, адреса** в контенте (не «John from California» в немецкой версии).

---

## SCHEMA & HREFLANG

В schema:
- `inLanguage` — обязательно для `Article`, `WebPage`, `Service`:
  ```json
  "inLanguage": "de-CH"
  ```
- `Organization.address` per-locale если адрес различается по странам.
- `LocalBusiness` для каждого офиса в каждой стране (см. [RULE-LOCAL-SEO.md](RULE-LOCAL-SEO.md)).

---

## ВАЛИДАЦИЯ

1. **GSC → International Targeting** — указать целевую страну (для country-targeted ccTLD не нужно, для subdir опционально).
2. **GSC → Coverage → Hreflang errors** — мониторить ежемесячно.
3. **Online hreflang validator** (e.g. merkle.com hreflang test, hreflang.org) — прогнать после каждого нового locale launch.
4. **Reciprocity audit** — для каждой страницы проверить, что все указанные альтернативы указывают обратно.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Default архитектура — subdirectory.** ccTLD только при сильном local-trust requirement. Subdomain — редко.
2. **Hreflang reciprocity обязательна.**
3. **Self-reference в hreflang обязателен** (страница указывает себя).
4. **`x-default` обязателен.**
5. **Canonical per-locale = self.** Никаких canonical через локали.
6. **Slug локализован**, не только meta `lang`.
7. **Никакого geo-IP redirect для контента.**
8. **Native translation only**, не machine-translated.
9. **Language switcher на каждой странице**, видимый.

---

## ЧТО ЗАПРЕЩЕНО

- Auto-redirect по Accept-Language / Geo-IP на основной контент.
- Canonical всех локалей на одну версию (deindexing).
- Hreflang без reciprocity (Google ignores).
- `hreflang="en-uk"` (правильно `en-GB` — ISO 3166).
- Один и тот же URL для разных языков (один URL = одна локаль).
- Machine-translated content без disclosure.
- Locale switcher, ведущий всегда на homepage другой локали.
- Использование `<meta http-equiv="content-language">` (deprecated, заменено на `<html lang>`).

---

## АНТИПАТТЕРНЫ

1. **«Один URL, контент меняется по Accept-Language»** — cloaking, deindexing.
2. **Hreflang только на homepage** — Google не видит alternative для inner pages.
3. **Switch-to-homepage** — пользователь жмёт «Deutsch» из article page → попадает на DE homepage, теряет контекст.
4. **Half-translated:** UI на DE, контент на EN — Google запутался, ranks одну версию плохо.
5. **Non-reciprocal hreflang** — половина страниц указывает альтернативы, половина — нет → инвалидация всего hreflang графа.
6. **`hreflang="x"` через JS-injection** — некоторые crawlers не выполнят, не видят hreflang.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) | URL pattern для locale (subdir / subdomain). |
| [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) | Canonical per-locale (не cross-locale). |
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | `inLanguage` field в schema. |
| [RULE-LOCAL-SEO.md](RULE-LOCAL-SEO.md) | Per-country LocalBusiness, NAP. |
| [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) | `<html lang>`, language switcher в header, hreflang в head. |
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | Sitemap с hreflang per-locale. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: hreflang reciprocity + self-reference + x-default. |

---

*Этот файл — обязательный для multilang проектов. Архитектура фиксируется в `CLAUDE.md` при bootstrap.*
