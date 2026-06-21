# RULE: INFOGRAPHICS — HTML/SVG-инфографика в теле страницы

Use when: создаёшь любую статью (`/blog/*`, `/guides/*`) или страницу услуги (`/services/*`, `/[service]/`).

> **Принцип:** на каждой статье и странице услуги — **ровно 2 инфографики**, которые визуализируют суть текста и стоят **внутри тематически подходящего абзаца** (не в начале и не свалкой в конце). Инфографика делается в **HTML + SVG** (не картинкой/растром), чтобы быть резкой на любом экране, доступной и индексируемой.

> **Связанные правила:** [RULE-IMAGES.md](RULE-IMAGES.md) (фото с Pexels — отдельно от инфографики) · [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 3 план, Шаг 4 сборка) · [RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md) (токены) · [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md) · [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md) (data-блоки цитируются AI) · [RULE-LAYOUT-DISCIPLINE.md](RULE-LAYOUT-DISCIPLINE.md) (адаптив).

**Референсы (как должна выглядеть инфографика):** [swiss-foundation.example](https://swiss-foundation.example/) · [italy-srl.example](https://italy-srl.example/) — смотреть, как данные/процессы/сравнения поданы визуально внутри контента.

---

## Что это и зачем

Инфографика = визуальный пересказ куска текста: процесс, сравнение, числа, структура, таймлайн. Она снимает «текстовое полотно», удерживает внимание и даёт AI-движкам extract-friendly data-блок (см. [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md)).

**Делается в HTML + inline SVG**, стилизуется токенами из `DESIGN.md` / `tokens.css`. НЕ растр (JPG/PNG), НЕ «картинка с текстом», НЕ скриншот.

---

## Сколько и куда

- **Ровно 2 инфографики** на статью и на страницу услуги.
- **Размещение тематическое** — каждая стоит внутри того раздела, суть которого визуализирует (после абзаца, который она резюмирует), а не в hero и не в подвале.
- Реком. позиции: первая — в верхней трети (после введения/ключевого определения), вторая — в середине-низу (процесс / сравнение / итоговые числа).
- На hub/category-страницах (сетка карточек, нет тела текста) и служебных (Contact/About/Privacy/Terms) — **не требуется**.

---

## Типы (выбирать под смысл абзаца)

| Тип | Когда | Визуальная форма |
|---|---|---|
| **Process / steps** | «как это работает», порядок действий, сроки | нумерованные ноды + соединители (SVG line/arrow) |
| **Comparison** | A vs B (форма компании, юрисдикция, тариф) | две колонки/карточки с иконками и параметрами |
| **Data / stats** | капитал, ставки, сроки, доли | bar/donut на SVG + подписи-числа |
| **Timeline** | этапы по времени (pre-app → review → ramp) | горизонтальная/вертикальная ось с вехами |
| **Structure / hierarchy** | оргструктура, состав требований | дерево/блоки со связями (SVG) |

Числа берутся **строго из брифа** ([RULE-PAGE-CREATION-PIPELINE §ШАГ 2](RULE-PAGE-CREATION-PIPELINE.md)) — не выдумывать.

---

## Технические требования

- **Разметка:** семантический контейнер `<figure class="infographic">` + inline `<svg>` (+ HTML-подписи). `role="img"` и `aria-label` с кратким описанием сути; декоративные SVG-части — `aria-hidden="true"`.
- **Стиль:** только токены проекта (цвета/шрифты/радиусы из `DESIGN.md`). Палитра — в тон страницы/страны (см. [RULE-THEMATIC-DESIGN.md](RULE-THEMATIC-DESIGN.md)), без чужеродных цветов.
- **Адаптив:** SVG `viewBox` + `width:100%;height:auto`; на мобиле горизонтальные схемы перестраиваются в колонку (desktop row → mobile column). Без горизонтального скролла. Touch-цели ≥44px если интерактив.
- **Текст — реальным текстом** (HTML/`<text>` в SVG), не «зашит» в картинку: иначе теряется SEO/доступность.
- **Без внешних библиотек** на статических проектах: чистый SVG + CSS. Анимация появления — по желанию через `IntersectionObserver`/`whileInView`, не блокирует SSG, уважает `prefers-reduced-motion`.
- **Компонент при наличии фреймворка** (React/Astro/Vue) — выносить в переиспользуемый компонент (`Infographic`, `ProcessSteps`, `CompareCards`), не копировать HTML вручную на каждой странице.

### Минимальный скелет

```html
<figure class="infographic" role="img" aria-label="Three-step company formation process: preparation, filing, registration">
  <figcaption class="infographic__title">How company formation works</figcaption>
  <svg viewBox="0 0 600 160" width="100%" height="auto" aria-hidden="true">
    <!-- nodes + connectors, fills/strokes from CSS custom properties -->
  </svg>
  <ol class="infographic__legend">
    <li><strong>1. Preparation</strong> — documents &amp; capital</li>
    <li><strong>2. Filing</strong> — submission to the registry</li>
    <li><strong>3. Registration</strong> — entry &amp; extract issued</li>
  </ol>
</figure>
```

---

## Поток работы

1. **Шаг 3 (структура):** в плане страницы указать **2 инфографики** — тип, какой раздел/абзац визуализируют, какие данные из брифа используют, позиция в outline. Это часть Gate 3.
2. **Шаг 4 (вёрстка):** собрать обе как HTML+SVG в нужных абзацах, числа — из брифа, стиль — из `DESIGN.md`.
3. **Pre-deploy:** обе присутствуют, в правильных разделах, адаптивны, текст не растровый, числа сверены с брифом.

---

## NEVER

- Никогда не делать инфографику растром (JPG/PNG) или скриншотом — только HTML/SVG.
- Никогда не зашивать текст/числа внутрь растровой картинки.
- Никогда не ставить обе инфографики подряд или в hero/подвал — каждая в своём тематическом разделе.
- Никогда не выдумывать числа — только из брифа.
- Никогда не использовать чужеродную палитру — только токены `DESIGN.md`.
- Никогда не оставлять инфографику без `aria-label`/доступного текста.
- Никогда не ломать мобильный лейаут (горизонтальный скролл, обрезка) — desktop row → mobile column.
- Меньше 2 или больше 2 на статью/услугу — ровно 2.

---

*Этот файл — обязательный для статей и страниц услуг. Инфографика = визуальный пересказ текста в HTML/SVG, не картинка.*
