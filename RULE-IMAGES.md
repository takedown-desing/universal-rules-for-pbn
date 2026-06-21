# RULE: Images — Sourcing (Pexels), Formats, Optimization, Alt Text

Use when: adding images to any page.

Related rules: [HTML-STRUCTURE](RULE-HTML-STRUCTURE.md), [SEO](RULE-SEO.md), [IMAGE-BRIEFS](RULE-IMAGE-BRIEFS.md), [INFOGRAPHICS](RULE-INFOGRAPHICS.md) (HTML/SVG-инфографика — отдельно от фото), [COMMON-PITFALLS §3 Foreign city filename spelling](RULE-COMMON-PITFALLS.md#3-germanforeign-city-names--filename-vs-url-slug-mismatch)

---

## Pexels image sourcing (ОБЯЗАТЕЛЬНО, после дизайна)

**После того как дизайн готов** ([RULE-PAGE-CREATION-PIPELINE §ШАГ 2.5/3](RULE-PAGE-CREATION-PIPELINE.md)) и перед/во время вёрстки — AI **скачивает тематические фотографии из [Pexels](https://www.pexels.com/api/)**.

- **Количество: 2 контентных фото на страницу + 1 для hero-блока** (итого 3 фото на страницу).
- **Только тематичные** — строго в тему страницы/услуги/статьи и в тон страны (см. [RULE-THEMATIC-DESIGN.md](RULE-THEMATIC-DESIGN.md)). Никаких generic-стоков («handshake», «businessman pointing at chart», «globe in hands», «light bulb»).
- Фото перед публикацией прогоняются через optimization pipeline (Sharp → AVIF/WebP, ресайз под спеки ниже).
- **Инфографика — это НЕ фото:** 2 инфографики/страница делаются в HTML/SVG по [RULE-INFOGRAPHICS.md](RULE-INFOGRAPHICS.md), Pexels к ним не относится.
- **Персоны — НЕ из Pexels:** портреты представителей генерируются (consistent face, не реальное лицо) по [RULE-PERSONAS.md](RULE-PERSONAS.md)/[RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md).

### Ключ и запрос

Ключ — в `pexels-credentials.txt` (в `.gitignore`) → в env проекта как `PEXELS_API_KEY`. Запрос:

```bash
# Поиск тематичных фото (landscape, large)
curl -s -H "Authorization: $PEXELS_API_KEY" \
  "https://api.pexels.com/v1/search?query=<thematic+query>&orientation=landscape&per_page=15&size=large" \
  | jq -r '.photos[].src.original'
# Скачать выбранные → output/assets/images/, затем оптимизировать (Sharp, см. ниже)
```

**Query-подход:** брать запрос из image-плана структуры (тема страницы + страна, без стереотипов). Пул country-themed запросов — [RULE-THEMATIC-DESIGN.md §Pexels query templates](RULE-THEMATIC-DESIGN.md). Из выдачи выбирать кадр, проходящий negative-constraints (не клише, в тему). Атрибуция Pexels — где требуется лицензией.

### Поток

1. Из плана структуры (Шаг 3) взять image inventory: hero + 2 inline + queries.
2. Скачать кандидатов через Pexels API, выбрать по теме + negative-constraints.
3. Переименовать в descriptive slug, оптимизировать (Sharp → AVIF/WebP), прописать `<img>` теги (спеки ниже).
4. Pre-deploy: все 3 фото тематичны, оптимизированы (<спеки), с alt; 2 инфографики (HTML/SVG) на месте.

---

## Image Formats

| Format | Use case |
|--------|----------|
| JPG | Photos, hero images, backgrounds |
| WebP | Modern browsers (serve alongside JPG) |
| SVG | Logos, icons, simple graphics |
| PNG | Favicon set, images requiring transparency |

Default: **JPG** for photos. Convert to WebP using Sharp if project uses image optimization pipeline.

## Image Locations

```
output/assets/
├── images/          # All content images
│   ├── hero-*.jpg   # Hero section images
│   ├── blog-*.jpg   # Blog article images
│   ├── og-*.jpg     # Open Graph social images (1200x630)
│   └── [topic].jpg  # Topic/city/service images
├── authors/         # Author headshots
├── icons/           # SVG icons (if not inline)
├── favicon.svg
├── favicon.ico
├── favicon-32x32.png
├── apple-touch-icon.png
└── logo.svg
```

## Image Naming Convention

Format: `[descriptive-slug].jpg`

Good:
- `zurich-skyline-evening.jpg`
- `company-registration-documents.jpg`
- `team-alexander-rohrer.jpg`

Bad:
- `IMG_0472.jpg`
- `photo1.jpg`
- `hero.jpg` (too generic)

Rules:
- Lowercase only
- Hyphens between words
- Descriptive of image content
- No spaces, underscores, or special characters

## Image HTML Patterns

### Hero Image (Above the Fold)

```html
<img src="/assets/images/hero-[page].jpg"
     alt="[Descriptive text] — [Brand Name]"
     width="1400" height="480"
     loading="eager"
     decoding="async"
     style="width:100%; height:480px; object-fit:cover; display:block;">
```

### Content Image (Below the Fold)

```html
<img src="/assets/images/[name].jpg"
     alt="[Descriptive alt text]"
     width="[actual-width]" height="[actual-height]"
     loading="lazy"
     decoding="async"
     style="width:100%; height:auto; display:block;">
```

### Responsive Image with srcset

```html
<img src="/assets/images/[name].jpg"
     alt="[Alt text]"
     width="800" height="500"
     sizes="(max-width: 480px) 100vw, (max-width: 900px) 100vw, 800px"
     srcset="/assets/images/[name]-400.jpg 400w,
            /assets/images/[name]-800.jpg 800w,
            /assets/images/[name].jpg 1200w"
     loading="lazy"
     decoding="async">
```

### Author Headshot

```html
<img src="/assets/authors/[name].jpg"
     alt="[Full Name] — [Title]"
     width="80" height="80"
     loading="lazy"
     decoding="async"
     style="border-radius:50%; object-fit:cover;">
```

### OG Image

```html
<meta property="og:image" content="https://[domain]/assets/images/og-[page].jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
```

## Image Size Guidelines

| Image type | Dimensions | File size target |
|-----------|-----------|-----------------|
| Hero image | 1400×480px | <150KB (JPG quality 80) |
| Content image | 800×500px | <100KB |
| Card thumbnail | 400×250px | <50KB |
| Author headshot | 200×200px | <30KB |
| OG social image | 1200×630px | <150KB |
| Favicon SVG | Any (vector) | <5KB |
| Logo SVG | Any (vector) | <10KB |

## Alt Text Rules

### Formula

```
[What the image shows] + [Context relevance]
```

### Examples

Good:
- `"[City] business district at dusk — [industry] hub"`
- `"[Person Name], [Job Title] at [Company Name]"`
- `"Step-by-step [service] process diagram"`

Bad:
- `"image"` (meaningless)
- `"hero banner"` (describes element, not content)
- `"[keyword] [keyword] [keyword]"` (keyword stuffing)

### Rules

- Every `<img>` MUST have `alt` attribute
- Decorative images: `alt=""` (empty, not omitted)
- Max 125 characters
- Natural language, not keyword lists
- Include brand name in hero/og images only
- Describe what user would miss if image didn't load

## Image Optimization Pipeline

### Using Sharp (Node.js)

```javascript
const sharp = require('sharp');

// JPG optimization
await sharp(input)
  .resize(1400, 480, { fit: 'cover' })
  .jpeg({ quality: 80, progressive: true })
  .toFile(output);

// WebP conversion
await sharp(input)
  .resize(1400, 480, { fit: 'cover' })
  .webp({ quality: 80 })
  .toFile(output.replace('.jpg', '.webp'));
```

## Favicon Set

Every project MUST have:
- `favicon.svg` — scalable (primary)
- `favicon.ico` — legacy browsers
- `favicon-32x32.png` — standard
- `apple-touch-icon.png` — iOS (180×180)

## NEVER

- Never omit `alt` attribute (use `alt=""` for decorative)
- Never use images without explicit `width` and `height` attributes (CLS prevention)
- Never use `loading="lazy"` on above-the-fold hero images — use `loading="eager"`
- Never use unoptimized images larger than 200KB
- Never use BMP or TIFF formats on web
- Never hotlink images from external domains
- Never use generic filenames like `image1.jpg`
- Never use `<figcaption>` elements (project convention)
- Never embed text in images (hurts SEO and accessibility)
- Never use images without `display:block` (prevents gap below)
