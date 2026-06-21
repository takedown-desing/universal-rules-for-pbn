# RULE: VIDEO SEO
# Универсальное правило: VideoObject schema, embed, transcripts, hosting decisions.
# Применять при любом размещении видео на странице (hero, inline, embed).

> **Принцип:** видео без schema = просто медиафайл. Видео с правильной разметкой и transcript = индексируется отдельно в Google Video search + дополнительный snippet capture + accessibility win.
>
> **Связанные правила:** [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) (VideoObject) · [RULE-IMAGES.md](RULE-IMAGES.md) (poster image) · [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) (poster brief) · [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md) (captions, transcripts) · [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md) (video snippet)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Hero video на homepage / landing | **ДА** |
| Tutorial / how-to video в guide | **ДА** |
| Embedded YouTube / Vimeo | **ДА** |
| Self-hosted MP4 | **ДА** |
| Background loop (decorative) | частично — без VideoObject schema (decorative), но с captions / aria-hidden |
| Video в FAQ-ответе | **ДА** |

---

## HOSTING — РЕШЕНИЕ

| Платформа | Плюсы | Минусы | Когда |
|---|---|---|---|
| **YouTube** (default) | Бесплатно, индексируется в Google Video, CDN, captions auto-gen | Branding YouTube, suggested videos в конце (можно отключить через `?rel=0`) | Большинство случаев |
| **Vimeo** | Чище UI, без рекламы, professional look | Платно для коммерческого использования | Premium positioning |
| **Self-hosted MP4** | Полный контроль, нет third-party scripts | Bandwidth-затратно, нужен CDN, нет auto-captions | Очень короткие clips (< 10s, hero loops) |
| **Cloudflare Stream** | $1/1000 минут, CDN включён, HLS/DASH | Дополнительный сервис | High-volume video (> 10 видео на сайте) |

**Default:** YouTube для контентных видео, self-hosted MP4 для короткого decorative loop (без аудио).

---

## EMBED — YOUTUBE

### Lazy-load (предпочтительно)
YouTube iframe тяжёлый (300+ KB JS). Используем lite-youtube или facade pattern.

```html
<!-- Lite YouTube embed -->
<lite-youtube videoid="dQw4w9WgXcQ" playlabel="Play: Title of video"></lite-youtube>
```

Подключить `lite-youtube-embed` (~3 KB) — load actual iframe только при click.

### Прямой embed (если facade не подходит)
```html
<iframe
  src="https://www.youtube-nocookie.com/embed/{videoId}?rel=0&modestbranding=1"
  title="{descriptive title}"
  frameborder="0"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
  loading="lazy"
  width="560"
  height="315">
</iframe>
```

**Правила:**
- **`youtube-nocookie.com`** (а не `youtube.com`) — privacy-friendly, не ставит cookies до play.
- **`?rel=0`** — не показывать suggested videos других каналов в конце.
- **`?modestbranding=1`** — минимальный YouTube logo.
- **`title` обязателен** на iframe (accessibility).
- **`loading="lazy"`** — defer.
- **`width`/`height`** атрибуты — предотвращают CLS.

**Запрещено:**
- Embed без `title` атрибута.
- Embed без `loading="lazy"` (если ниже viewport).
- Cookie-устанавливающий `youtube.com` без consent banner (GDPR risk в EU).

---

## SELF-HOSTED VIDEO

```html
<video
  controls
  preload="metadata"
  poster="/images/{slug}/video-poster.jpg"
  width="1280"
  height="720"
  playsinline>
  <source src="/videos/{slug}.mp4" type="video/mp4">
  <source src="/videos/{slug}.webm" type="video/webm">
  <track kind="captions" src="/videos/{slug}-captions.vtt" srclang="en" label="English" default>
  <p>Your browser doesn't support video. <a href="/videos/{slug}.mp4">Download the video</a>.</p>
</video>
```

**Правила:**
- **MP4 + WebM** для cross-browser.
- **`poster` обязателен** — заглушка до play (см. [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) для poster brief).
- **`preload="metadata"`** — не качаем весь файл сразу.
- **`<track kind="captions">`** обязателен (см. §Captions).
- **`width`/`height`** атрибуты.
- **`playsinline`** — на iOS воспроизводит inline, не fullscreen.
- **Fallback `<a>` ссылка** в `<p>` для accessibility.

### Decorative background video
```html
<video autoplay loop muted playsinline aria-hidden="true">
  <source src="/videos/hero-loop.webm" type="video/webm">
  <source src="/videos/hero-loop.mp4" type="video/mp4">
</video>
```

- **`muted`** обязательно (autoplay только muted в современных browsers).
- **`aria-hidden="true"`** — decorative.
- **Не заменяет `<picture>`** для статичного hero-image (в `prefers-reduced-motion` показываем static).
- **Уважаем `prefers-reduced-motion`:**
  ```css
  @media (prefers-reduced-motion: reduce) {
    .hero-video { display: none; }
    .hero-static-fallback { display: block; }
  }
  ```

---

## VIDEOOBJECT SCHEMA

Обязательно для контентных видео (не для decorative loops).

```json
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "@id": "https://example.com/{slug}/#video-1",
  "name": "How to [complete the main service process]: Step-by-step guide",
  "description": "Walkthrough of the [service name] process: [step 1], [step 2], [step 3], and [step 4]. Duration: [X] minutes.",
  "thumbnailUrl": [
    "https://example.com/images/{slug}/video-poster.jpg",
    "https://example.com/images/{slug}/video-poster-1x1.jpg",
    "https://example.com/images/{slug}/video-poster-4x3.jpg",
    "https://example.com/images/{slug}/video-poster-16x9.jpg"
  ],
  "uploadDate": "2026-04-18T00:00:00Z",
  "duration": "PT8M30S",
  "contentUrl": "https://example.com/videos/{slug}.mp4",
  "embedUrl": "https://www.youtube.com/embed/{videoId}",
  "publisher": { "@id": "https://example.com/#organization" },
  "transcript": "Full transcript text here..."
}
```

**Обязательные поля:**
- `name` — заголовок видео
- `description` — 1–3 предложения
- `thumbnailUrl` — минимум 1, рекомендуется 3 ratios (1:1, 4:3, 16:9), минимум 1200px wide
- `uploadDate` — ISO 8601
- `duration` — ISO 8601 duration (`PT{H}H{M}M{S}S`)
- `contentUrl` или `embedUrl` (минимум один)

**Опциональные но желательные:**
- `transcript` — full text (для AI-citability)
- `publisher` — `@id` Organization
- `interactionStatistic` (для популярных видео): views count

---

## CAPTIONS / TRANSCRIPTS

**Обязательны для:**
- Любое видео с диалогом / voice-over.
- Любое видео > 30 секунд.

**Captions (для слабослышащих):**
- WebVTT формат (`.vtt`).
- Точное соответствие звуку.
- Sound effects описаны в скобках: `[door slams]`, `[gentle music]`.
- Speaker identification если несколько голосов: `Anna: Welcome to ...`.
- Скрытые captions (через `<track>`) предпочтительнее burned-in (можно выключить).

**Transcript (для AI + SEO + accessibility):**
- Полный текст видео под видео-элементом или в `<details>` collapsible.
- Time-stamps опционально (для long videos > 5 мин).
- В `VideoObject.transcript` schema field.
- В HTML видимый блок:

```html
<details>
  <summary>Read the full transcript</summary>
  <article class="transcript">
    <p><strong>00:00</strong> — Welcome to our guide on [service name]. In this video, we'll walk through the [N] key steps...</p>
    <p><strong>00:45</strong> — The first step is [step 1 name]. You need to [brief description of what's required]...</p>
    ...
  </article>
</details>
```

**Почему transcript критичен:**
- AI-движки парсят transcript как text content (см. [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md)).
- Google Video может ranking видео по словам из transcript.
- Accessibility (deaf users + non-native speakers).
- Позволяет ranking по long-tail из видео.

---

## VIDEO POSTER (THUMBNAIL)

Картинка-заглушка перед play. Бриф через [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md).

**Спецификация:**
- **Dimensions:** 16:9 минимум 1280×720 (для thumbnailUrl в schema). Дополнительно 1:1 (640×640) и 4:3 (960×720) для разных feature-cards.
- **Format:** JPEG (PNG если нужна прозрачность).
- **Optimized:** ≤ 200 KB.
- **Контент:** ясный focal point + readable если в нём текст; уникальный (не frame из видео автогенерированный).

---

## VIDEO SITEMAP (опционально)

Для сайтов с ≥ 10 видео — отдельный `video-sitemap.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">
  <url>
    <loc>https://example.com/{slug}/</loc>
    <video:video>
      <video:thumbnail_loc>https://example.com/images/{slug}/video-poster.jpg</video:thumbnail_loc>
      <video:title>How to [complete the main service process]</video:title>
      <video:description>Step-by-step walkthrough...</video:description>
      <video:content_loc>https://example.com/videos/{slug}.mp4</video:content_loc>
      <video:duration>510</video:duration>
      <video:publication_date>2026-04-18T00:00:00+00:00</video:publication_date>
    </video:video>
  </url>
</urlset>
```

Reference в `robots.txt`:
```
Sitemap: https://example.com/video-sitemap.xml
```

---

## ВАЛИДАЦИЯ

1. **Google Rich Results Test** — VideoObject schema валидна.
2. **GSC → Search appearance → Videos** — видео индексируются.
3. **Lighthouse** — видео не блокирует LCP / не вызывает CLS.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Каждое контентное видео = `VideoObject` schema** + transcript + captions.
2. **YouTube embed через `youtube-nocookie.com`** + lazy-load.
3. **Self-hosted = MP4 + WebM**, captions via `<track>`, poster обязателен.
4. **Captions для всех видео > 30s с диалогом.**
5. **Transcript visible в HTML** (collapsible) + в schema field.
6. **`width`/`height` атрибуты** на iframe/video — предотвращают CLS.
7. **Decorative video — `aria-hidden="true"` + `muted`** + respect prefers-reduced-motion.
8. **Video poster уникальный**, не autogen frame.

---

## ЧТО ЗАПРЕЩЕНО

- Видео без VideoObject schema.
- Autoplay с unmuted audio.
- Embed YouTube без `title` атрибута.
- `youtube.com` (cookies) без consent banner в EU.
- Captions burned-in (нет возможности выключить).
- Транскрипт только в schema без visible HTML.
- Background video без static fallback для prefers-reduced-motion.
- Embed без lazy-load для below-fold видео.
- Self-hosted без caption track.
- Video с обрезанным `controls` (autoplay+nocontrols+nomute = WCAG fail).

---

## АНТИПАТТЕРНЫ

1. **«Просто вставим YouTube»** — 300 KB JS, нет schema, no transcript = 0 SEO benefit.
2. **Auto-captions без проверки** — Google YouTube auto-captions часто incorrect, transcribed как-есть в schema = misinformation.
3. **Один thumbnail на 5 видео** — split signals.
4. **Video в lightbox без direct URL** — Google не может index.
5. **Burned-in subtitles только** — no captions track для AT.
6. **Hero autoplay video на mobile** — eats data, blocks LCP.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | VideoObject в @graph. |
| [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) | Poster (thumbnail) брифится отдельно. |
| [RULE-IMAGES.md](RULE-IMAGES.md) | Poster spec (dimensions, alt). |
| [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md) | Captions + transcripts + prefers-reduced-motion. |
| [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md) | Video snippet capture для how-to queries. |
| [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md) | Transcript = AI-extractable text. |
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | video-sitemap.xml автогенерация если ≥ 10 видео. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: VideoObject валидна, captions присутствуют. |

---

*Этот файл — обязательный для всех страниц с видео.*
