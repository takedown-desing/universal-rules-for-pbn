# Advanced Stacks + Pipeline Enhancements Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add RULE-ADVANCED-STACKS.md (6 stack sections), update pipeline with pre-project phase and QA loop, fix DESIGN.md for multi-stack tokens, nav-block website-final-rules.md, update README + promts index.

**Architecture:** All changes are markdown documentation files in `universal-rules-pbn/`. No build step. Each task is a file write/edit + commit. Cross-links use relative markdown paths.

**Tech Stack:** Markdown, Claude Code Edit/Write tools, git

---

### Task 1: CREATE RULE-ADVANCED-STACKS.md

**Files:**
- Create: `RULE-ADVANCED-STACKS.md`

- [ ] **Step 1: Write the file**

Full content of `RULE-ADVANCED-STACKS.md`:

```markdown
# RULE-ADVANCED-STACKS — Дополнительные стеки разработки

Правила для стеков сверх базового HTML+CSS+vanilla JS.
Каждая секция: когда выбирать, структура файлов, NEVER DO, связанные правила.

**Связанные правила:** [RULE-SITE-BUILD-PIPELINE](RULE-SITE-BUILD-PIPELINE.md) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-DESIGN-MD](RULE-DESIGN-MD.md) · [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md)

---

## GSAP (GreenSock Animation Platform)

**Когда выбирать:** лендинг со scroll-triggered анимациями, hero-переходы, staggered reveals, timeline-секвенции. Добавляется к любому стеку.

**Установка:**
```bash
npm install gsap
```

**Базовый setup в main.js / main.ts:**
```js
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)
```

**В React/Astro — контекст для cleanup:**
```js
// React
useEffect(() => {
  const ctx = gsap.context(() => {
    gsap.from('.card', { opacity: 0, y: 40, stagger: 0.1,
      scrollTrigger: { trigger: '.cards-section', start: 'top 80%' }
    })
  }, containerRef)
  return () => ctx.revert()
}, [])
```

**Prefers-reduced-motion (обязательно):**
```js
const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
if (!prefersReduced) {
  // анимации здесь
}
```

**Performance rules:**
- Анимировать только `transform` и `opacity` — нет layout thrashing
- `will-change: transform` добавлять только на анимируемый элемент, убирать после
- Бюджет: ≤16ms на кадр (60fps), проверять на throttled CPU
- ScrollTrigger: `invalidateOnRefresh: true` при ресайзе

**NEVER:**
1. **Never** анимировать `width`, `height`, `top`, `left`, `margin` — только `x`/`y`/`scale`/`opacity`
2. **Never** забыть `ctx.revert()` или `ScrollTrigger.kill()` при unmount
3. **Never** игнорировать `prefers-reduced-motion` — это доступность
4. **Never** ставить `will-change: transform` на все элементы подряд — это памятное пятно
5. **Never** запускать GSAP до `DOMContentLoaded`

**Связанные правила:** [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md)

---

## Three.js / React Three Fiber

**Когда выбирать:** 3D-продуктовая визуализация, интерактивный глобус, WebGL-шейдеры, immersive промо-сайты.

**Установка:**
```bash
npm install three           # Three.js vanilla
npm install @react-three/fiber @react-three/drei  # R3F (React)
```

**Canvas setup (vanilla Three.js):**
```js
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true })
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2)) // cap at 2
renderer.setSize(container.clientWidth, container.clientHeight)

// Resize observer (не window.resize)
const ro = new ResizeObserver(entries => {
  const { width, height } = entries[0].contentRect
  renderer.setSize(width, height)
  camera.aspect = width / height
  camera.updateProjectionMatrix()
})
ro.observe(container)
```

**Fallback для no-WebGL (обязательно):**
```js
function supportsWebGL() {
  try {
    return !!document.createElement('canvas').getContext('webgl2')
  } catch { return false }
}
if (!supportsWebGL()) {
  // показать статичную картинку вместо canvas
  document.querySelector('.canvas-container').innerHTML =
    '<img src="/fallback.jpg" alt="3D visualization">'
}
```

**Disposal — обязательно при unmount:**
```js
function dispose(obj) {
  obj.traverse(child => {
    if (child.geometry) child.geometry.dispose()
    if (child.material) {
      const mats = Array.isArray(child.material) ? child.material : [child.material]
      mats.forEach(m => { if (m.map) m.map.dispose(); m.dispose() })
    }
  })
}
// При unmount:
dispose(scene)
renderer.dispose()
ro.disconnect()
```

**NEVER:**
1. **Never** забыть `dispose()` на geometry, material, texture при unmount — memory leak
2. **Never** пропустить no-WebGL fallback
3. **Never** `window.devicePixelRatio` без cap — на Retina мобильных убивает FPS
4. **Never** использовать `window.resize` напрямую вместо ResizeObserver
5. **Never** загружать тяжёлые GLB без прогресс-индикатора и lazy-loading

**Связанные правила:** [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md) · [RULE-IMAGES](RULE-IMAGES.md)

---

## React + Vite

**Когда выбирать:** интерактивный UI с состоянием, SPA, личный кабинет, формы со сложной валидацией.

**Структура проекта:**
```
src/
  pages/          # страница = один файл
  components/     # переиспользуемые компоненты
  hooks/          # кастомные хуки
  lib/            # утилиты, api-клиенты
  styles/         # globals.css, tokens
assets/
public/
```

**Компонент (конвенция):**
```jsx
// named export, не default
export function ContactForm({ onSuccess }) {
  return <form>...</form>
}
```

**Формы — react-hook-form + zod:**
```bash
npm install react-hook-form zod @hookform/resolvers
```
```jsx
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { z } from 'zod'

const schema = z.object({ email: z.string().email(), message: z.string().min(10) })

export function ContactForm() {
  const { register, handleSubmit, formState: { errors } } = useForm({
    resolver: zodResolver(schema)
  })
  return (
    <form onSubmit={handleSubmit(data => console.log(data))}>
      <input {...register('email')} />
      {errors.email && <span>{errors.email.message}</span>}
    </form>
  )
}
```

**Env vars:**
- `.env.local` — secrets, в `.gitignore`
- Публичные переменные: `VITE_` prefix (`VITE_API_URL`)
- Secrets (API keys) — только на сервере, никогда в Vite bundle

**NEVER:**
1. **Never** prop drilling >2 уровней без Context или Zustand
2. **Never** inline styles кроме динамических CSS-переменных
3. **Never** `useEffect` для синхронных вычислений — только `useMemo`
4. **Never** мутировать state напрямую (`state.push(x)` → `setState([...state, x])`)
5. **Never** класть API secrets в `VITE_` переменные — они попадают в bundle

**Связанные правила:** [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) · [RULE-FORMS](RULE-FORMS.md) · [RULE-DESIGN-MD](RULE-DESIGN-MD.md)

---

## Next.js

**Когда выбирать:** e-com, каталог с фильтрами, блог с headless CMS, что-либо с SSR/ISR/динамическими данными.

**Router:** App Router (default для всех новых проектов). Pages Router — только для миграций.

**Стратегия рендеринга:**
```
Маркетинговые страницы (лендинг, about, услуги) → Static (generateStaticParams)
Блог, docs, каталог без персонализации → ISR (revalidate: 3600)
Корзина, личный кабинет, real-time данные → SSR (динамический)
```

**Server Component (default) — данные без клиентского JS:**
```jsx
// app/products/page.jsx — Server Component по умолчанию
async function ProductsPage() {
  const products = await fetch('https://api.example.com/products').then(r => r.json())
  return <ul>{products.map(p => <li key={p.id}>{p.name}</li>)}</ul>
}
export default ProductsPage
```

**'use client' только когда нужно:**
```jsx
'use client'  // только для: useState, useEffect, event handlers, browser APIs
import { useState } from 'react'
export function Counter() {
  const [count, setCount] = useState(0)
  return <button onClick={() => setCount(c => c + 1)}>{count}</button>
}
```

**Headless CMS подключение (пример Sanity):**
```bash
npm install next-sanity
```
```js
// lib/sanity.js
import { createClient } from 'next-sanity'
export const client = createClient({
  projectId: process.env.SANITY_PROJECT_ID,
  dataset: 'production',
  apiVersion: '2024-01-01',
  useCdn: true
})
```

**NEVER:**
1. **Never** использовать Pages Router для новых проектов
2. **Never** ставить `'use client'` на весь layout — только на интерактивные листья дерева
3. **Never** класть API secrets в клиентские компоненты или `NEXT_PUBLIC_` переменные
4. **Never** делать data-fetch в `useEffect` когда можно в Server Component
5. **Never** игнорировать `loading.js` и `error.js` — Suspense boundaries обязательны

**Связанные правила:** [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) · [RULE-FORMS](RULE-FORMS.md) · [RULE-SEO](RULE-SEO.md) · [RULE-DEPLOYMENT](RULE-DEPLOYMENT.md)

---

## Eleventy (11ty)

**Когда выбирать:** контентно-насыщенные сайты с простым шаблонизатором, без frontend-фреймворка, когда важна скорость сборки и чистый HTML. Предпочесть Eleventy перед Astro когда: простой data pipeline, нет компонентного UI, нет нужды в React/Vue изолятах.

**Установка:**
```bash
npm install @11ty/eleventy
```

**Конфиг `.eleventy.js`:**
```js
module.exports = function(eleventyConfig) {
  // Копировать ассеты как есть
  eleventyConfig.addPassthroughCopy('src/assets')
  eleventyConfig.addPassthroughCopy('src/css')

  // Коллекция (список постов)
  eleventyConfig.addCollection('posts', col =>
    col.getFilteredByGlob('src/posts/**/*.md').reverse()
  )

  // Фильтр даты
  eleventyConfig.addFilter('date', (date, format) =>
    new Intl.DateTimeFormat('ru-RU').format(new Date(date))
  )

  return {
    dir: { input: 'src', output: '_site', includes: '_includes' },
    templateFormats: ['njk', 'md', 'html']
  }
}
```

**Data cascade (приоритет: front matter > _data/ directory > global):**
```
_data/site.json       ← глобальные данные (название, url, author)
src/posts/posts.json  ← данные для всех постов в папке
src/posts/post.md     ← front matter конкретного поста (высший приоритет)
```

**Шаблон (Nunjucks):**
```njk
---
layout: base.njk
title: Моя страница
---
<h1>{{ title }}</h1>
{% for post in collections.posts %}
  <a href="{{ post.url }}">{{ post.data.title }}</a>
{% endfor %}
```

**Когда предпочесть Astro:** нужны React/Vue/Svelte компоненты, islands architecture, сложный UI без JavaScript на клиенте.

**NEVER:**
1. **Never** путать cascade-приоритеты (front matter > directory data > global)
2. **Never** использовать Eleventy для сложного интерактивного UI — взять Astro
3. **Never** забывать `addPassthroughCopy` для статических ассетов
4. **Never** смешивать системы шаблонов в одном проекте без явной причины
5. **Never** игнорировать `--incremental` для быстрой разработки с большим контентом

**Связанные правила:** [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-SEO](RULE-SEO.md) · [RULE-DEPLOYMENT](RULE-DEPLOYMENT.md)

---

## Swiper.js

**Когда выбирать:** галереи изображений, карусели отзывов, hero-слайдеры, каталог товаров. Добавлять к любому стеку.

**Установка:**
```bash
npm install swiper
```

**Базовый setup:**
```js
import Swiper from 'swiper'
import { Navigation, Pagination, Autoplay, A11y } from 'swiper/modules'
import 'swiper/css'
import 'swiper/css/navigation'
import 'swiper/css/pagination'

const swiper = new Swiper('.swiper', {
  modules: [Navigation, Pagination, Autoplay, A11y],
  loop: true,
  slidesPerView: 1,
  spaceBetween: 24,
  breakpoints: {
    768: { slidesPerView: 2 },
    1024: { slidesPerView: 3 }
  },
  navigation: { nextEl: '.swiper-button-next', prevEl: '.swiper-button-prev' },
  pagination: { el: '.swiper-pagination', clickable: true },
  autoplay: { delay: 4000, pauseOnMouseEnter: true, disableOnInteraction: false },
  a11y: { prevSlideMessage: 'Предыдущий слайд', nextSlideMessage: 'Следующий слайд' }
})
```

**HTML (обязательная a11y разметка):**
```html
<div class="swiper" role="region" aria-label="Отзывы клиентов">
  <div class="swiper-wrapper">
    <div class="swiper-slide" aria-label="Слайд 1 из 5">
      <!-- контент -->
    </div>
  </div>
  <button class="swiper-button-prev" aria-label="Предыдущий слайд"></button>
  <button class="swiper-button-next" aria-label="Следующий слайд"></button>
  <div class="swiper-pagination" role="tablist" aria-label="Навигация по слайдам"></div>
</div>
```

**Prefers-reduced-motion:**
```js
const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
const swiper = new Swiper('.swiper', {
  autoplay: prefersReduced ? false : { delay: 4000, pauseOnMouseEnter: true }
})
```

**NEVER:**
1. **Never** запускать autoplay без `pauseOnMouseEnter: true`
2. **Never** пропускать `aria-label` на wrapper и каждом slide
3. **Never** забывать `A11y` module — он добавляет keyboard navigation
4. **Never** игнорировать `prefers-reduced-motion` — autoplay отключить
5. **Never** использовать Swiper без `breakpoints` для мобильной адаптации
```

- [ ] **Step 2: Verify file was created and structure looks correct**

Check: file exists at `RULE-ADVANCED-STACKS.md`, contains 6 sections (GSAP, Three.js, React+Vite, Next.js, Eleventy, Swiper), each has NEVER list and related rules links.

- [ ] **Step 3: Commit**

```bash
git add RULE-ADVANCED-STACKS.md
git commit -m "feat: add RULE-ADVANCED-STACKS — GSAP, Three.js, React, Next.js, Eleventy, Swiper"
```

---

### Task 2: MODIFY RULE-SITE-BUILD-PIPELINE.md — Phase −1 + Этап 9.5

**Files:**
- Modify: `RULE-SITE-BUILD-PIPELINE.md`

Two edits:

**Edit A — prepend Phase −1 before "ЭТАП 0" heading:**

```markdown
## ФАЗА −1 — До старта проекта (SEO-сайты)

*Применять для: лендинги, многостраничные сайты, каталоги, e-com с SEO-целями.
Пропустить для: промо, портфолио, чисто визуальных проектов без поискового трафика.*

Семантика собирается ДО брифа. Без семантики нельзя утвердить URL-структуру, стек и объём страниц.

**Последовательность:**
1. [S01 — Чистка запросов и минус-слова](promts/Чиста%20запросов%20отдельными%20словами%20и%20ИИ%20шлифовка.md) — очистить семантику, получить стоп-слова
2. [S02+S03 — Базис таксономии + Дерево сайта](promts/Базис%20таксономии%20и%20дерево%20сайта%20в%20один%20промт.md) — или отдельно: [S02](promts/Базис%20таксономии%20сайта.md) → [S03](promts/Структура%20сайта%20aka%20Дерево%20сайта.md)

**Артефакты на выходе:**
- `CLUSTERS.md` — кластеры запросов
- Черновик URL-структуры (будет уточнён в Этапе 5)
- Список страниц + приоритеты (идёт в Этап 1, поле «Объём страниц»)

**Инструмент сбора семантики:** DataForSEO (ключи + подсказки + PAA). См. [website-final-rules.md](website-final-rules.md) раздел 8.

**Связь:** [promts/00-INDEX.md](promts/00-INDEX.md) · [RULE-KEYWORD-CLUSTERING](RULE-KEYWORD-CLUSTERING.md) · [RULE-URL-STRUCTURE](RULE-URL-STRUCTURE.md)

---
```

**Edit B — add Этап 9.5 after existing Этап 9 block (after the "Связь:" line of Этап 9):**

```markdown
## ЭТАП 9.5 — QA Итерация (loop до зелёного)

Не переходить к Этапу 10 пока в `qa-report.md` есть CRITICAL.

```
qa-report.md содержит CRITICAL?
  ДА → диагностика (Sonnet) → фикс (Haiku) → re-run проверок → повтор
  НЕТ → переходить к Этапу 10
```

**Правила итерации:**

| Тип ошибки | Модель | Действие |
|---|---|---|
| Простой CSS-баг, отступ, размер | Haiku | Прямой фикс по флагу из qa-report |
| Логическая ошибка, сломан компонент | Sonnet | Диагностика → фикс → rebuild |
| Непонятная причина, ломается вся страница | Opus | Анализ, план фикса, затем Haiku/Sonnet на исполнение |
| WARNING без критичного влияния | любая | Принять или отложить — не блокирует Этап 10 |

**Критерий выхода из loop:**
- `qa-report.md`: 0 CRITICAL
- WARNING: ≤3 принятых оператором
- Responsive check: ни одной «дыры» справа на мобиле

**Максимум итераций:** 3. Если после 3 итераций остаются CRITICAL → эскалировать на Opus для диагностики корневой причины.

**Связь:** [SEO-CHECKLIST](SEO-CHECKLIST.md) · [promts/layout-audit-agent-prompt.md](promts/layout-audit-agent-prompt.md) · [RULE-LAYOUT-DISCIPLINE](RULE-LAYOUT-DISCIPLINE.md)

---
```

Also add link to `RULE-ADVANCED-STACKS` in the "Связанные правила" table at end:

```markdown
| Стеки | [RULE-ADVANCED-STACKS](RULE-ADVANCED-STACKS.md) |
```

- [ ] **Step 1: Add Phase −1 block** (prepend before "## ЭТАП 0")
- [ ] **Step 2: Add Этап 9.5 block** (insert after Этап 9's last "Связь:" line)
- [ ] **Step 3: Add RULE-ADVANCED-STACKS to связанные правила table**
- [ ] **Step 4: Verify**: open file, confirm Phase −1 is before Этап 0, Этап 9.5 is after Этап 9
- [ ] **Step 5: Commit**

```bash
git add RULE-SITE-BUILD-PIPELINE.md
git commit -m "docs(pipeline): add Phase -1 pre-project semantics + Этап 9.5 QA iteration loop"
```

---

### Task 3: MODIFY RULE-DESIGN-MD.md — append token-by-stack table

**Files:**
- Modify: `RULE-DESIGN-MD.md` (append at end of file)

Content to append:

```markdown
---

## Реализация токенов по стеку

DESIGN.md — единственный источник правды. Файлы кода реализуют токены, не определяют их.

| Токен из DESIGN.md | Legacy HTML+CSS | Astro + Tailwind | React + Vite / Next.js |
|---|---|---|---|
| Цветовая палитра | `output/css/tokens.css` `:root { --color-* }` | `src/styles/globals.css` `:root { --color-* }` + `tailwind.config.mjs` `theme.extend.colors` | `src/styles/globals.css` `:root { --color-* }` + `tailwind.config.js` |
| Типографика (размеры) | `tokens.css` `:root { --text-* }` | `globals.css` `:root { --text-* }` + `tailwind.config.mjs` `theme.extend.fontSize` | то же |
| Spacing / gaps | `tokens.css` `:root { --space-* }` | `globals.css` `:root { --space-* }` + `tailwind theme.extend.spacing` | то же |
| Container max-width | `output/css/base.css` `.wrap { max-width: var(--max-width) }` | `globals.css` `.container-x { max-width: var(--max-width-content) }` | `globals.css` `.container { max-width: var(--max-width) }` |
| Компонентные стили | `output/css/components.css` | `globals.css @layer components` | CSS Modules (`Component.module.css`) |
| Breakpoints | media queries в CSS (не токены) | `tailwind.config.mjs` `theme.extend.screens` | то же |

**Правило синхронизации для Astro+Tailwind:** токены в `globals.css :root` и `tailwind.config.mjs theme.extend` должны совпадать. Расхождение = баг. Источник правды — DESIGN.md. При конфликте: исправить оба файла по DESIGN.md.

**Правило для React+Vite / Next.js:** CSS custom properties в `globals.css :root` — основа. Tailwind-классы — удобная утилита поверх. Никогда не хардкодить hex/px прямо в компоненте, только через var() или tailwind-токен.

**Связь:** [RULE-ADVANCED-STACKS](RULE-ADVANCED-STACKS.md) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [layout-audit-agent-prompt](promts/layout-audit-agent-prompt.md)
```

- [ ] **Step 1: Append token section to RULE-DESIGN-MD.md**
- [ ] **Step 2: Verify**: last section of file contains the table with 3 stack columns
- [ ] **Step 3: Commit**

```bash
git add RULE-DESIGN-MD.md
git commit -m "docs(design): add token implementation guide for all stacks (legacy/Astro/React)"
```

---

### Task 4: MODIFY website-final-rules.md — nav block + move to tracked location

**Files:**
- Modify: `website-final-rules.md` (prepend nav block)

Content to prepend (before `# Универсальный набор правил`):

```markdown
**Навигация:** [← README](./README.md) | **Phase 4: Post-launch** | Выполнять после деплоя сайта на домен
**Связанные:** [RULE-SITE-BUILD-PIPELINE](./RULE-SITE-BUILD-PIPELINE.md) · [CHECKLIST-LAUNCH](./CHECKLIST-LAUNCH.md) · [SEO-CHECKLIST](./SEO-CHECKLIST.md) · [seo_audit_checklist_drmax_2026](./seo_audit_checklist_drmax_2026.md)

---

```

- [ ] **Step 1: Prepend nav block to website-final-rules.md**
- [ ] **Step 2: Verify**: first 6 lines contain nav block, original content intact
- [ ] **Step 3: Commit**

```bash
git add website-final-rules.md
git commit -m "docs: add navigation block to website-final-rules.md + link to pipeline"
```

---

### Task 5: MODIFY README.md — add RULE-ADVANCED-STACKS + website-final-rules entries

**Files:**
- Modify: `README.md`

**Edit A — add RULE-ADVANCED-STACKS to Phase 0 table** (after SITE-BUILD-PIPELINE row):

```markdown
| [ADVANCED-STACKS](RULE-ADVANCED-STACKS.md) | Stack-specific rules: GSAP, Three.js/R3F, React+Vite, Next.js, Eleventy, Swiper.js |
```

**Edit B — add website-final-rules.md to Phase 4 table** (after REDIRECT-TESTING row):

```markdown
| [website-final-rules](website-final-rules.md) | **Post-launch checklist:** инфраструктура, формы (Resend+Turnstile), персонажи, SEO, автоматизация — выполнять после запуска на домен |
```

- [ ] **Step 1: Add RULE-ADVANCED-STACKS row to Phase 0**
- [ ] **Step 2: Add website-final-rules row to Phase 4**
- [ ] **Step 3: Verify**: both entries present in correct phases
- [ ] **Step 4: Commit**

```bash
git add README.md
git commit -m "docs(readme): add RULE-ADVANCED-STACKS to Phase 0, website-final-rules to Phase 4"
```

---

### Task 6: MODIFY promts/00-INDEX.md — add pipeline reference

**Files:**
- Modify: `promts/00-INDEX.md`

**Add at top of file** (before `# Промты — Рабочий процесс и индекс`):

```markdown
**Место в пайплайне:** Блок 0 (S01–S03) выполняется как [Фаза −1 RULE-SITE-BUILD-PIPELINE](../RULE-SITE-BUILD-PIPELINE.md) — до брифа, до старта проекта (для SEO-сайтов).

---

```

- [ ] **Step 1: Prepend pipeline reference to promts/00-INDEX.md**
- [ ] **Step 2: Verify**: first line points to RULE-SITE-BUILD-PIPELINE
- [ ] **Step 3: Final commit with all changes**

```bash
git add promts/00-INDEX.md
git commit -m "docs(promts): link 00-INDEX to RULE-SITE-BUILD-PIPELINE Phase -1"
git push origin main
```

---

## Self-Review

**Spec coverage:**
- ✅ Task 1: RULE-ADVANCED-STACKS.md with 6 sections (GSAP, Three.js, React, Next.js, Eleventy, Swiper)
- ✅ Task 2: Phase -1 pre-project semantics + Этап 9.5 QA loop in pipeline
- ✅ Task 3: Token-by-stack table in RULE-DESIGN-MD.md
- ✅ Task 4: Nav block in website-final-rules.md
- ✅ Task 5: README.md updated with both new entries
- ✅ Task 6: promts/00-INDEX.md links to pipeline

**Cross-link audit (bidirectional):**
- RULE-ADVANCED-STACKS → RULE-SITE-BUILD-PIPELINE ✅ (header links)
- RULE-SITE-BUILD-PIPELINE → RULE-ADVANCED-STACKS ✅ (Task 2 Step 3)
- RULE-DESIGN-MD → RULE-ADVANCED-STACKS ✅ (appended section)
- RULE-ADVANCED-STACKS → RULE-DESIGN-MD ✅ (header links)
- website-final-rules → RULE-SITE-BUILD-PIPELINE ✅ (nav block)
- RULE-SITE-BUILD-PIPELINE → website-final-rules ✅ (Phase -1 section)
- promts/00-INDEX → RULE-SITE-BUILD-PIPELINE ✅ (Task 6)
- RULE-SITE-BUILD-PIPELINE → promts/ ✅ (Phase -1 links to S01-S03)

**Placeholder scan:** No TBD, TODO, or "similar to" references found.

**Type consistency:** All file paths use consistent relative notation (`./` for same dir, `../` for parent).
