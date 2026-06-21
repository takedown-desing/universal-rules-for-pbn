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

## Framer Motion (React)

> **⚠️ SEO-оговорка (важно для нашего профиля).** Framer Motion — **только для React/Next-проектов**, и даже там с осторожностью. Источник: разбор [«Is Framer Motion best choice…»](https://medium.com/@kamotomo/is-framer-motion-best-choice-to-animate-components-08b8a92b5cdb) — `motion`-элементы **не работают в React Server Components** (рендер ждёт JS → удар по SEO/LCP), бандл ~2.3 МБ. **Для статических/Astro-проектов (наш дефолт) НЕ используем** — берём «Motion vocabulary» в vanilla CSS/JS ниже. На React/Next: lazy-load, не на критичном above-the-fold контенте, всегда `prefers-reduced-motion`.

**Когда выбирать:** анимированный маркетинговый сайт **на React/Vite** с scroll-driven анимациями, letter-by-letter reveal, staggered cards, hero parallax. Альтернатива GSAP, когда уже есть React + хочется declarative API + tree-shaking. **НЕ выбирать** для SEO-критичной статики.

**Установка:**
```bash
npm install framer-motion
```

**Базовые паттерны:**
```jsx
import { motion } from 'framer-motion'

// Простой fade-in при появлении в viewport
<motion.div
  initial={{ opacity: 0, y: 40 }}
  whileInView={{ opacity: 1, y: 0 }}
  viewport={{ once: true, margin: '-80px' }}
  transition={{ duration: 0.6, ease: 'easeOut' }}
>
  ...
</motion.div>
```

**Scroll-driven (MotionValue):**
```jsx
import { motion, useScroll, useTransform } from 'framer-motion'

const { scrollYProgress } = useScroll({ target: ref, offset: ['start end', 'end start'] })
const y = useTransform(scrollYProgress, [0, 1], [0, -120])
return <motion.div ref={ref} style={{ y }}>...</motion.div>
```

**Letter-by-letter reveal (см. реализацию `AnimatedLetter.tsx`):**
```jsx
// MotionValue прогресс из родителя → каждый символ через useTransform
const opacity = useTransform(progress, [charProgress - 0.1, charProgress + 0.05], [0.15, 1])
return <motion.span style={{ opacity }}>{char}</motion.span>
```

> **Исключение для inline-стилей:** runtime `MotionValue` (а не статический объект) — единственный легальный случай для `style={{...}}` в JSX. Все остальные стили идут через CSS/Tailwind. Задокументировать это исключение в `LAYOUT-NOTES.md` проекта.

**Stagger через variants:**
```jsx
const container = {
  hidden: {},
  show: { transition: { staggerChildren: 0.08, delayChildren: 0.1 } }
}
const item = { hidden: { opacity: 0, y: 20 }, show: { opacity: 1, y: 0 } }

<motion.ul variants={container} initial="hidden" whileInView="show" viewport={{ once: true }}>
  {items.map(i => <motion.li key={i.id} variants={item}>{i.label}</motion.li>)}
</motion.ul>
```

**Prefers-reduced-motion (обязательно):**
```jsx
import { useReducedMotion } from 'framer-motion'

const reduce = useReducedMotion()
const transition = reduce ? { duration: 0 } : { duration: 0.6 }
```

Либо глобально на уровне `MotionConfig`:
```jsx
import { MotionConfig } from 'framer-motion'
<MotionConfig reducedMotion="user">{children}</MotionConfig>
```

**Performance rules:**
- Анимировать только `transform` + `opacity` (как и в GSAP). `motion.*` использует `transform`/`opacity` под капотом для shorthand `x`, `y`, `scale`, `rotate`.
- `viewport={{ once: true }}` — для one-shot анимаций, чтобы не пересчитывать при scroll back.
- `layout` prop — мощный, но дорогой; не вешать на длинные списки без `layoutId`.
- `AnimatePresence` — обязателен при unmount-анимациях; `mode="wait"` для последовательной смены.

**NEVER:**
1. **Never** ставить `style={{...}}` со статическими значениями — это легально только для `MotionValue`. Всё остальное → CSS/Tailwind.
2. **Never** забывать `viewport={{ once: true }}` на reveal-анимациях — иначе они повторяются на каждом scroll up/down.
3. **Never** игнорировать `useReducedMotion()` / `MotionConfig reducedMotion="user"` — нарушает доступность.
4. **Never** анимировать `width`/`height` через motion props без `layout` — будет layout thrashing. Использовать `scaleX`/`scaleY`.
5. **Never** оставлять `<AnimatePresence>` без уникального `key` на дочерних компонентах — exit-анимация не сработает.
6. **Never** монтировать тяжёлые scroll-listeners в каждом компоненте — поднять `useScroll` на уровень секции и пробрасывать MotionValue вниз.

**Связанные правила:** [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-COMMON-PITFALLS §10](RULE-COMMON-PITFALLS.md) (Tailwind + animated React pitfalls)

---

## Motion vocabulary (vanilla CSS/JS — ДЕФОЛТ для статики/Astro)

> Тот же «feel», что у Framer Motion (паттерны из [framer-motion-examples](https://github.com/kamo-tomoki/framer-motion-examples): tap-scale, modal-blur, dynamic-island, scroll-reveal), но **без библиотеки и без SEO-штрафа**. Анимируем только `transform`/`opacity`/`backdrop-filter`. Всё под `prefers-reduced-motion`. Это базовый словарь для наших SEO-сайтов — Framer Motion только на React/Next.

**Глобальный reduced-motion гейт (обязательно):**
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}
```

**1. Scroll-reveal (аналог `whileInView`)** — IntersectionObserver + CSS, one-shot:
```css
.reveal { opacity: 0; transform: translateY(40px); transition: opacity .6s ease, transform .6s ease; }
.reveal.is-in { opacity: 1; transform: none; }
```
```js
const io = new IntersectionObserver((es) => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
}), { rootMargin: '-80px' });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));
```
Stagger — через `transition-delay: calc(var(--i) * 80ms)` на дочерних (`style="--i:0|1|2"`).

**2. Tap/press feedback (аналог `whileTap={{scale}}`)** — чистый CSS, без JS:
```css
.btn { transition: transform .12s ease; }
.btn:active { transform: scale(.96); }
@media (hover:hover){ .btn:hover { transform: translateY(-2px); } }
```

**3. Modal с blur-backdrop:**
```css
.modal-backdrop { opacity: 0; backdrop-filter: blur(0); transition: opacity .25s, backdrop-filter .25s; }
.modal-backdrop.is-open { opacity: 1; backdrop-filter: blur(8px); }
.modal { transform: translateY(8px) scale(.98); opacity: 0; transition: .25s ease; }
.modal-backdrop.is-open .modal { transform: none; opacity: 1; }
```
Открытие — `<dialog>` (нативный, доступный) + toggle класса `.is-open`.

**4. Dynamic-island / morph (плавная смена размера/формы)** — CSS transition или View Transitions API:
```css
.island { transition: width .35s cubic-bezier(.2,.8,.2,1), height .35s, border-radius .35s; }
```
Для перестановки элементов между состояниями — `document.startViewTransition(() => updateDOM())` (прогрессивно, fallback — мгновенно). Никаких layout-thrash анимаций `width/height` на длинных списках.

**NEVER (vanilla motion):**
1. **Never** анимировать что-либо кроме `transform`/`opacity`/`backdrop-filter` (остальное → layout thrash).
2. **Never** без `prefers-reduced-motion` гейта.
3. **Never** reveal без `unobserve` после первого срабатывания (повтор на каждый скролл).
4. **Never** блокировать SSG/первый рендер — анимации только прогрессивное улучшение, контент виден без JS.
5. **Never** тащить Framer Motion/GSAP на статику ради этих эффектов — vanilla достаточно.

**Связанные правила:** [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) (external-only, progressive enhancement) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md) (prefers-reduced-motion) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md).

---

## SPA SEO — клиентская инжекция meta/JSON-LD (React Router + Vite)

**Когда применимо:** SPA на React Router (или аналог), где сервер отдаёт один `index.html` с пустым `<div id="root">`, а каждая «страница» рендерится клиентом. Нет SSR/ISR. Cloudflare Pages раздаёт статику + Functions для API.

**Базовая проблема:** статичный `index.html` отдаёт **один** title/description/OG/JSON-LD на все маршруты. Боты, которые **не выполняют JS** (LinkedIn / WhatsApp Open Graph parser, часть AI crawler'ов), увидят дефолт. Боты, которые **выполняют JS** (Googlebot evergreen, Bingbot, GPTBot, ClaudeBot, PerplexityBot), увидят правильные мета — но требует пары дополнительных шагов.

**Pattern: единый `<SEOHead>` компонент через `useEffect` на каждой странице:**
```tsx
// SEOHead.tsx — устанавливает title, meta description, canonical, OG, Twitter, JSON-LD
useEffect(() => {
  document.title = title
  setMeta('meta[name="description"]', 'content', description)
  // canonical
  let link = document.querySelector<HTMLLinkElement>('link[rel="canonical"]')
  if (!link) { link = document.createElement('link'); link.rel = 'canonical'; document.head.appendChild(link) }
  link.href = canonicalUrl
  // OG / Twitter — setMeta(...) для каждого
  // JSON-LD — удалить старые `script[data-seo-jsonld]` перед инжекцией новых
  document.querySelectorAll('script[data-seo-jsonld]').forEach(s => s.remove())
  if (jsonLd) {
    const items = Array.isArray(jsonLd) ? jsonLd : [jsonLd]
    items.forEach(item => {
      const s = document.createElement('script')
      s.type = 'application/ld+json'
      s.setAttribute('data-seo-jsonld', 'true')
      s.textContent = JSON.stringify(item)
      document.head.appendChild(s)
    })
  }
  return () => { document.querySelectorAll('script[data-seo-jsonld]').forEach(s => s.remove()) }
}, [title, description, canonical, ogImage, ogType, jsonLd])
return null
```

**Обязательные шаги при работе с SPA-SEO:**

1. **`<SEOHead>` — первый компонент на каждой странице.** Без исключений (см. BUG-05 в `swiss-company.example/LAYOUT-BUGS.md` — HomePage без SEOHead отдавал только дефолтный `index.html`).
2. **`ogType="article"` для блога.** Дефолт обычно `"website"`; для всех `/articles/*` маршрутов — явно передавать `"article"` (BUG-04).
3. **JSON-LD всегда массив `@graph`-узлов.** На услугах — `Service` + `Organization` + `BreadcrumbList`; на статьях — `Article` + `BreadcrumbList` + `FAQPage`; на главной — `Organization` + `WebSite` + `FAQPage`.
4. **`PAGE_FAQ` объявляется *до* `JSON_LD`.** `const` не поднимается; иначе compile error при `PAGE_FAQ.map(...)` внутри JSON_LD (BUG-08).
5. **sitemap.xml + robots.txt — не от Vite, а вручную в `public/`.** Vite копирует `public/` как есть в `dist/`. Sitemap генерируется отдельным `scripts/generate_sitemap.js` из реестра роутов (см. `App.tsx` `createBrowserRouter` массив).
6. **`_redirects` для Cloudflare Pages — в `public/_redirects`.** SPA-fallback `/* /index.html 200` ставится последней строкой; все 301-редиректы — выше.
7. **Pre-rendering (опционально, рекомендуется для топовых страниц):** `vite-plugin-ssg` или `react-snap` — генерируют статические `index.html` per route с уже инжектированными meta. Без pre-render низкая полоса пропускания / медленные клиенты могут отдать пустой `<div id="root">` боту.
8. **Verify через `curl` после деплоя:**
   ```bash
   # JS-disabled view — что увидят non-JS боты
   curl -s https://example.com/services/swiss-ag/ | grep -E '<title>|og:title|application/ld\+json' | head -10
   # Должны увидеть либо pre-rendered HTML, либо хотя бы дефолтный index.html (для JS-ботов это OK)
   ```

**Cloudflare Pages Functions + SPA — структура каталога:**
```
project-root/
├── functions/                 ← Cloudflare Functions (НЕ внутри site/)
│   └── api/
│       └── contact.ts         ← POST /api/contact handler
├── site/                      ← Vite project
│   ├── index.html
│   ├── public/
│   │   ├── _redirects
│   │   ├── robots.txt
│   │   └── sitemap.xml
│   ├── src/
│   ├── package.json
│   └── vite.config.ts
└── wrangler.toml (опционально)
```

**Деплой — обязательно из корня, не из `site/`:**
```bash
cd /path/to/project-root
npm --prefix site run build
npx wrangler pages deploy site/dist/ --project-name=projectname
```
Запуск `wrangler pages deploy` из `site/` отдаёт `uses_functions: false` — `functions/` лежит в корне, wrangler её не видит (BUG-07).

**NEVER:**
1. **Never** копировать `functions/` внутрь `site/` или внутрь `dist/` — Cloudflare Pages ищет её только в корне проекта.
2. **Never** деплоить SPA без `_redirects` SPA-fallback (`/* /index.html 200`) — все non-root маршруты вернут 404.
3. **Never** оставлять страницу без `<SEOHead>` — боты увидят дефолтный `index.html`-title.
4. **Never** забывать `ogType="article"` для блога/статей.
5. **Never** хранить `RESEND_API_KEY`, `TURNSTILE_SECRET` в Vite bundle (`VITE_*`) — только в `wrangler.toml` / Cloudflare Pages Environment Variables на уровне Functions.
6. **Never** генерировать sitemap.xml вручную — поддерживать `scripts/generate_sitemap.js`, читающий список роутов из `App.tsx`.

**Связанные правила:** [RULE-SEO](RULE-SEO.md) · [RULE-SCHEMA-DECISION](RULE-SCHEMA-DECISION.md) · [RULE-DEPLOYMENT](RULE-DEPLOYMENT.md) · [RULE-AUTOMATION](RULE-AUTOMATION.md) · [RULE-FORMS](RULE-FORMS.md) · [website-final-rules §3 + §7](website-final-rules.md) · [RULE-COMMON-PITFALLS §10](RULE-COMMON-PITFALLS.md)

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

**Связанные правила:** [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md) · [RULE-SITE-BUILD-PIPELINE](RULE-SITE-BUILD-PIPELINE.md)
