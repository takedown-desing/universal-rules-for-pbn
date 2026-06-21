# RULE: NEVER DO — Anti-Patterns & Forbidden Practices

Use when: always. Check this list before any action.

Related rules: ALL other rules — particularly [PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md), since most anti-patterns below stem from skipping the 4-step research→brief→structure→page pipeline.

---

## HARD GATES — Violations That Break Projects

These are non-negotiable. If any of these are violated, stop and fix immediately.

### HTML

- **NEVER** hand-duplicate headers, footers, nav, SVG sprites, or any block that appears on more than one page. Every shared block lives in `partials/` and is inlined by `scripts/build-partials.js` via `<!-- partial:NAME -->...<!-- /partial:NAME -->` marker pairs. See [RULE-PARTIALS](RULE-PARTIALS.md). *Rationale: one change, one place; no drift.*
- **NEVER** omit `<!DOCTYPE html>` declaration
- **NEVER** omit `<meta charset="UTF-8">`
- **NEVER** omit `<meta name="viewport">`
- **NEVER** omit `<link rel="canonical">`
- **NEVER** omit `<meta property="og:image">` — every page must have one
- **NEVER** have more than one `<h1>` per page
- **NEVER** skip heading levels (h1 → h3 without h2)
- **NEVER** use `<figcaption>` elements (project convention, forbidden everywhere)
- **NEVER** use `<marquee>`, `<blink>`, or deprecated HTML elements
- **NEVER** omit `alt` attribute on `<img>` tags (use `alt=""` for decorative)
- **NEVER** put `<script>` in `<head>` without `async` or `defer`

### CSS

- **NEVER** place `<style>` blocks inline in HTML. All CSS lives in external files under `/css/` (tokens / base / components / pages). Pages link stylesheets via `<link rel="stylesheet">` only. See [RULE-CSS-DESIGN § CSS Delivery Strategy](RULE-CSS-DESIGN.md#css-delivery-strategy). *Rationale: cacheability, single source of truth, reviewability, audit-ability.*
- **NEVER** use inline `style="..."` attributes on HTML or SVG elements. Zero exceptions. Every declaration must live in an external stylesheet as a named class. If a rescue extraction is needed, use `scripts/extract-inline-styles.js` (idempotent; names via LUT, hash fallback). *Rationale: inline styles bypass the design system, can't be cached, can't be overridden.*
- **NEVER** leave `u-<hash>` utility class names in production. Rename to semantic names (see [RULE-CSS-DESIGN § Utility class naming](RULE-CSS-DESIGN.md#utility-class-naming)).
- **NEVER** use `!important` (exception: border-radius override in angular designs)
- **NEVER** use `float` for layout — use Grid or Flexbox
- **NEVER** set fixed pixel height on text containers
- **NEVER** use pixel values for body font-size — use rem/clamp()
- **NEVER** embed Bootstrap, Bulma, or other CSS frameworks
- **NEVER** omit mobile responsive styles

### JavaScript

- **NEVER** place `<script>` blocks with executable JavaScript inline in HTML. All JS lives in external files or framework-native component scripts. *Exception:* `<script type="application/ld+json">` for schema data is required by Google to be inline.
- **NEVER** add a JS framework not declared in `CLAUDE.md §Framework`
- **NEVER** use `document.write()`
- **NEVER** use inline `onclick` handlers (exception: navigation-burger toggle where no alternative exists and the handler is a one-liner; see [RULE-HTML-STRUCTURE § Navigation](RULE-HTML-STRUCTURE.md#navigation-structure))
- **NEVER** use `alert()`, `prompt()`, or `confirm()`
- **NEVER** leave `console.log()` in production
- **NEVER** use `var` — use `const` or `let`

### SEO

- **NEVER** have duplicate title tags across pages
- **NEVER** have duplicate meta descriptions across pages
- **NEVER** have a page without canonical URL
- **NEVER** include noindex pages in sitemap.xml
- **NEVER** block CSS/JS in robots.txt
- **NEVER** use meta keywords tag (obsolete, ignored by all engines)
- **NEVER** stuff keywords in alt text or headings unnaturally
- **NEVER** create orphan pages (pages with no internal links to them)

### Forms

- **NEVER** send forms to an email not declared in `CLAUDE.md §Contact Email`
- **NEVER** use Google Forms, Typeform, or embedded form services
- **NEVER** omit honeypot field for spam protection
- **NEVER** omit privacy policy link near form submit button
- **NEVER** make phone field required

### Images

- **NEVER** use images without `width` and `height` attributes (CLS)
- **NEVER** use `loading="lazy"` on above-the-fold hero images
- **NEVER** use unoptimized images >200KB
- **NEVER** use generic filenames (image1.jpg, photo.png)
- **NEVER** embed text in images
- **NEVER** hotlink images from external domains

### Deployment

- **NEVER** commit .env files with real credentials
- **NEVER** commit API keys or tokens to repository
- **NEVER** deploy without sitemap.xml
- **NEVER** deploy without 404.html
- **NEVER** deploy without robots.txt
- **NEVER** deploy without testing forms
- **NEVER** use `--force` push to production branch
- **NEVER** manually edit sitemap.xml (always regenerate)

### Architecture

- **NEVER** start coding without `CLAUDE.md` (with `## Framework` declared) and `DESIGN.md` in place
- **NEVER** mix framework paradigms within a single project

### Content

- **NEVER** publish without at least 2 internal links on the page
- **NEVER** publish without schema.org JSON-LD
- **NEVER** publish blog articles without author attribution
- **NEVER** publish service pages without FAQ section
- **NEVER** use placeholder text (Lorem ipsum) in production
- **NEVER** use em-dashes (`—`, U+2014) in visible copy — it's the most reliable AI-generation tell. Rephrase with commas, periods, colons, semicolons or parentheses. Keep en-dash (`–`, U+2013) ONLY for numeric ranges (`3–6 months`). Hyphen (`-`) is fine in compound words. See [Writing — natural human tone](#writing--natural-human-tone) below.
- **NEVER** overuse "we", "our", "it is important to note", "in summary", "comprehensive", "robust", "seamless", "leverage", "utilize", "delve into", "landscape", "navigate", "ever-evolving", "cutting-edge" — these phrases mark AI-generated copy. Prefer direct, specific, practitioner voice.
- **NEVER** start paragraphs with "In today's" / "In the world of" / "As a [role]" — generic AI openers.
- **NEVER** use three-item lists as the default ("fast, reliable, and secure") — vary with 2, 4, 5 items; pair them asymmetrically.

### Shelf companies (`Mantelgesellschaften`) — central-brand inventory

Применяется ко всем сайтам, продающим Swiss/EU shelf companies (`swiss-company.example`, `german-company.example`, `business-formation.example`, future central-brand satellites). Источник инвентаря — `knowledge-base/raw/swiss-shelf-companies/shelf-inventory-YYYY-MM-DD.md`.

- **NEVER** publish the verbatim "Type of activity" (`Zweck`) of a specific shelf company on any public surface (HTML, OG-image, PDF brochure, JSON-LD, blog, llms.txt). Verbatim instruction from the source: «никогда не пишем в интернете виды деятельности!». *Rationale:* trade register lookup against canton + year + capital + activity uniquely identifies the entry — buyer goes around central-brand.
- **NEVER** publish the joint tuple `canton + year + capital + activity` even if "activity" is a paraphrase. Two strong identifiers (year + capital) plus a narrow activity de-anonymize the company. Drop one of the three on every public listing card.
- **NEVER** ship a `ShelfCompaniesPage` (or equivalent) without a sanitization step that maps each entry's `Zweck` to a **broad category** label (e.g. "Holding / financial services", "Trade & import-export", "Manufacturing", "Media & advertising", "Hospitality"). Categorical groups are documented in the KB source file under "Categorical groupings of activity".
- **NEVER** include a per-entry "Type of activity" string in a sitemap-discoverable JSON file (`/api/shelf-companies.json`, `data/shelf.json`, etc.) — anything reachable by HTTP is a public surface.
- **NEVER** place a per-entry phone, email, or `mailto:` next to a shelf-company card — buyer must go through the standard contact form (`/contact/`) so central-brand routes the inquiry.
- **OK to publish:** aggregate counts ("29 AG companies available"), year-of-registration ranges ("1933–2023"), canton list, capital range ("CHF 50,000–1,300,000"), price range ("from CHF 17,000"), 1-day ownership transfer timeframe, broad activity categories, generic "all reconfigurable" guarantee.
- **OK in internal CMS / drafts:** verbatim per-entry data, since it is not crawlable.

When auditing a shelf-company page, the leak check reads phrases from the auto-generated file emitted by `scripts/sync-shelf-inventory.mjs` (template at `universal-rules-pbn/scripts/sync-shelf-inventory.mjs`). This way the check stays in sync with the latest inventory automatically — no hardcoded list to forget about when the offer changes.

```bash
# Pre-deploy leak check (POSIX/bash). Reads each Zweck phrase one per line.
phrases="data/shelf-zweck-phrases.txt"   # path emitted by sync script
[ -f "$phrases" ] || { echo "FAIL: missing $phrases — run sync-shelf-inventory.mjs"; exit 1; }
while IFS= read -r zweck; do
  case "$zweck" in '#'*|'') continue ;; esac
  if grep -ril "$zweck" output/ --include="*.html" >/dev/null 2>&1; then
    echo "FAIL: shelf-company Zweck leaked into public HTML: $zweck"
    exit 1
  fi
done < "$phrases"
```

**PowerShell вариант (Windows-проекты):**
```powershell
$phrases = "data/shelf-zweck-phrases.txt"
if (-not (Test-Path $phrases)) { Write-Error "missing $phrases — run sync-shelf-inventory.mjs"; exit 1 }
Get-Content $phrases | Where-Object { $_ -and -not $_.StartsWith('#') } | ForEach-Object {
  $zweck = $_
  $hit = Get-ChildItem -Path output -Recurse -Filter *.html -ErrorAction SilentlyContinue |
         Select-String -SimpleMatch -CaseSensitive:$false -Pattern $zweck -List
  if ($hit) { Write-Error "FAIL: shelf-company Zweck leaked: $zweck"; exit 1 }
}
```

### Security

- **NEVER** expose server-side paths or credentials in HTML
- **NEVER** use HTTP links (always HTTPS)
- **NEVER** omit `rel="noopener noreferrer"` on external links
- **NEVER** include hidden admin/debug pages in production

## WRITING — NATURAL HUMAN TONE

Профессиональная аудитория (B2B, специалисты в своей области) сразу узнаёт AI-генерёжку и закрывает вкладку. Правила письма обязательны.

### Punctuation rules

- **Em-dash (`—`, U+2014) запрещён.** Это главный AI-signal. Вместо него:
  - Для аппозиции/пояснения: запятая (`, `) или скобки (`( )`).
  - Для вводного/отступа: двоеточие (`: `).
  - Для смены темы в предложении: точка (`. `) — закрой предложение и начни новое.
  - Для контраста: «but/however/yet» + запятая.
- **En-dash (`–`, U+2013) разрешён ТОЛЬКО** для числовых диапазонов: `3–6 months`, `SGD 100,000–250,000`, `pages 45–67`.
- **Hyphen (`-`) разрешён** для составных прилагательных: `single-currency`, `fit-and-proper`, `end-to-end`.

### Vocabulary blacklist (не использовать)

Эти слова и фразы — немедленный AI-tell:
- `comprehensive`, `robust`, `seamless`, `cutting-edge`, `state-of-the-art`, `ever-evolving`, `dynamic landscape`
- `leverage`, `utilize` (используй `use`)
- `delve into`, `navigate the complexities`, `explore the intricacies`
- `in today's ...`, `in the world of ...`, `as a leading ...`
- `it is important to note that`, `it is worth mentioning`
- `in summary`, `to summarize`, `in conclusion`
- `tapestry`, `realm`, `journey`, `insights`, `game-changer`
- Любая форма «мы предоставляем решения, которые позволяют клиентам...» — это не практика, это маркетинг-бот.

### Sentence-level rules

- Не начинай абзац с `This is`, `There is`, `It is`. Начни с конкретного существительного/факта.
- Не все списки = три пункта. Варьируй: 2, 4, 5, 6. Асимметрия — признак живого автора.
- Не заканчивай абзац фразой «overall», «in essence», «all in all».
- Длина предложений должна варьироваться: короткое (5 слов), затем длинное (25), затем среднее (15). AI-текст имеет равномерную длину предложений.
- Вставляй конкретику вместо обобщений: вместо «we've handled many cases» — конкретное число из брифа или EEAT-блока.
- Добавляй признаки real-world practice: «in our experience», «the common trap is», «what practitioners typically encounter», «contrast this with [alternative approach]».

### Tone

- **Practitioner, не marketing.** Пиши как специалист-практик из отрасли, который реально работал с этой темой, а не как копирайтер, который читал пресс-релизы.
- **Конкретные цифры > общие утверждения.** Вместо «services cost a lot» — конкретная сумма/срок/доля из брифа с первоисточником.
- **Признавай сложность.** AI-генерёжка всё упрощает и всё «seamless». Реальная практика полна исключений — упомяни их с конкретным примером из отрасли.
- **Цитируй источники.** Если утверждение проверяемое, сошлись на закон, регулятора или официальный документ с inline-ссылкой.

### Checklist перед публикацией

- [ ] Ноль em-dashes `—` в видимом тексте (`grep -c '—' output/...html` = 0)
- [ ] Нет ни одного слова из blacklist (grep по списку)
- [ ] Есть хотя бы 1 конкретная цифра в первых 100 словах
- [ ] Есть хотя бы 1 упоминание практического опыта (цифры кейсов, медианы, частые ошибки)
- [ ] Длина предложений варьируется (самое длинное > 2× самого короткого в статье)

### Bulk cleanup

Скрипт `output/../remove_emdashes.js` (референс — в another-project проекте) применяет контекстную замену em-dash → запятая/точка/двоеточие по правилам выше. Работает на любом проекте после адаптации пути.

---

## VERIFICATION TOOLS

Before declaring any page or site "ready":
- **Per-page:** [SEO-CHECKLIST.md](SEO-CHECKLIST.md) — 11 critical blockers must pass
- **Full-site:** [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md) — T.E.E.A. audit (monthly)
- **Competitors:** [seo_competitor_analysis.py](seo_competitor_analysis.py) — keyword gap analysis (quarterly)

## WARNING SIGNS — Check Before Proceeding

These aren't hard stops but indicate something is likely wrong:

- Page has no FAQ section → Is this intentional? Service pages should have FAQs
- Page has only 1 internal link → Add more cross-links
- CSS file is >500KB → Audit for unused styles
- More than 50 redirect rules → Check for URL structure problems
- Title tag >60 characters → Truncated in SERP
- Meta description >160 characters → Truncated in SERP
- Image >200KB → Optimize before deploy
- Page loads >3 seconds → Investigate bottleneck
- No og:image → Social sharing will look broken
- Mixed http/https links → Fix to all HTTPS
