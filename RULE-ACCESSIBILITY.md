# RULE: ACCESSIBILITY (WCAG 2.2 AA minimum)
# Универсальное правило: семантика, ARIA, focus, контраст, анимация.
# Применять при вёрстке КАЖДОЙ страницы и при дизайне CSS-системы.

> **Принцип:** accessibility = semantic HTML, не «прикрутить ARIA». Если структура правильная — screen reader, клавиатура, search bot все работают. Google использует accessibility-сигналы (semantic markup, contrast, alt) как ranking input.
>
> **Связанные правила:** [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) (semantic landmarks) · [RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md) (focus, contrast, motion) · [RULE-IMAGES.md](RULE-IMAGES.md) (alt) · [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) (alt at brief time) · [RULE-JAVASCRIPT.md](RULE-JAVASCRIPT.md) (keyboard, focus management)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Каждая страница (HTML вёрстка) | **ДА** |
| Дизайн-система (CSS) | **ДА** — на этапе bootstrap |
| Интерактивные компоненты (modal, tabs, dropdown) | **ДА** — особо |
| Pre-deploy QA | **ДА** — automated check |

**Стандарт:** WCAG 2.2 Level AA (минимум). AAA — желательно для public-sector / medical.

---

## SEMANTIC LANDMARKS

Каждая страница имеет ровно один комплект:

```html
<body>
  <header>
    <nav aria-label="Main navigation">...</nav>
  </header>
  <main>
    <article> <!-- или section, в зависимости от типа -->
      <h1>Page title</h1>
      ...
    </article>
  </main>
  <aside aria-label="Related content"><!-- optional --></aside>
  <footer>...</footer>
</body>
```

**Правила:**
- Один `<header>`, один `<main>`, один `<footer>` на странице.
- Ровно один `<h1>` на странице.
- Иерархия `<h1> → <h2> → <h3>` без пропусков уровней.
- `<nav>` с `aria-label` если их > 1 (main, breadcrumb, footer).
- Не использовать `<div>` где есть semantic тег.

**Запрещено:**
- `<div class="header">` вместо `<header>`.
- Два `<h1>` на странице.
- `<h2>` вложенный в `<h1>` или мимо `<h1>`.
- `role="button"` на `<div>` если можно использовать `<button>`.

---

## SKIP-LINKS

Первый интерактивный элемент в `<body>` — skip-link:

```html
<a href="#main" class="skip-link">Skip to main content</a>
```

```css
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  background: var(--color-bg);
  color: var(--color-fg);
  padding: 0.5rem 1rem;
  z-index: 100;
}
.skip-link:focus {
  top: 0;
}
```

`<main id="main" tabindex="-1">` — для соответствия.

---

## КЛАВИАТУРНАЯ НАВИГАЦИЯ

1. **Все интерактивные элементы доступны через Tab.** Не использовать `tabindex` > 0.
2. **Видимый focus-state** на всех интерактивных элементах (см. §Contrast & Focus ниже).
3. **Логичный focus order** — соответствует визуальному порядку (DOM order = visual order, не используем CSS-order для критичной навигации).
4. **Escape закрывает modals / overlays.**
5. **Enter/Space активирует buttons.** Это default на `<button>`; на custom-кнопках (`<div role="button">`) — добавить keydown handler.
6. **Arrow keys** для tabs, radio groups, sliders, menu (стандартные ARIA-patterns).

**Запрещено:**
- `outline: none` без альтернативного focus-style.
- Удалять focus-state «потому что некрасиво».
- `tabindex="1"` (нарушает порядок).

---

## ARIA — МИНИМАЛЬНОЕ ИСПОЛЬЗОВАНИЕ

**Правило #1: No ARIA лучше плохого ARIA.**

ARIA нужна когда semantic HTML не покрывает паттерн. В большинстве случаев semantic = достаточно.

**Когда ARIA обязательна:**
- Custom компонент без semantic equivalent: `role="dialog"`, `role="tablist"`, `role="menu"`.
- Дополнительный label: `aria-label`, `aria-labelledby`, `aria-describedby`.
- Live regions: `aria-live="polite"` для уведомлений.
- State: `aria-expanded`, `aria-selected`, `aria-current`.
- Hidden от AT: `aria-hidden="true"` для decorative.

**Запрещено:**
- `role="button"` на `<button>` (redundant).
- `role="navigation"` на `<nav>` (redundant).
- `aria-label` дублирующий visible text.
- `aria-hidden="true"` на focusable элементе.

---

## CONTRAST RATIOS

**Минимум WCAG AA:**
- Normal text (< 18pt regular, < 14pt bold): **4.5:1**
- Large text (≥ 18pt regular, ≥ 14pt bold): **3:1**
- UI components / focus indicators / graphics: **3:1**

**WCAG AAA (рекомендуем для текста на YMYL):**
- Normal text: 7:1
- Large text: 4.5:1

**Закрепить в design system:**
- Каждая color-pair (foreground / background) проверена калькулятором (e.g. webaim.org/resources/contrastchecker).
- `--color-text-primary` на `--color-bg` ≥ 4.5:1.
- `--color-link` отличается от `--color-text-primary` не только цветом (color blindness): + underline или + bold.

**Запрещено:**
- Серый текст на белом ниже 4.5:1.
- Hover state с потерей контраста.
- Color-only signaling (только цвет указывает на состояние / ошибку).

---

## FOCUS INDICATORS

```css
:focus-visible {
  outline: 2px solid var(--color-focus);
  outline-offset: 2px;
}
```

- **Минимум 2px** outline.
- **3:1 contrast** относительно background.
- **Не зависит только от цвета** — outline + offset + visible shape.
- `:focus-visible`, не `:focus` — показывать только при keyboard navigation, не при click (UX choice).

**Запрещено:**
- `outline: none` без замены.
- Focus-state, который только меняет цвет фона на 5% (невидимо).

---

## ИЗОБРАЖЕНИЯ И МЕДИА

См. [RULE-IMAGES.md](RULE-IMAGES.md) и [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) — alt-тексты планируются на этапе брифа.

**Сводка для accessibility:**
- Контентные изображения — `alt` 8–15 слов, описывает суть.
- Decorative изображения — `alt=""` (пустая строка).
- Complex изображения (графики, диаграммы) — short alt + long-description (ссылка на текстовое описание или `<figcaption>`).
- SVG icons:
  - Если purely decorative + label рядом: `<svg aria-hidden="true">`
  - Если без visible label: `<svg role="img" aria-label="Search">`

**Видео:** captions/subtitles обязательны (см. [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md)).

---

## ФОРМЫ

```html
<label for="email">Email address</label>
<input type="email" id="email" name="email" required
       aria-describedby="email-help"
       autocomplete="email">
<small id="email-help">We'll only use this to reply to your inquiry.</small>
```

**Правила:**
- **`<label>` обязателен** для каждого input (видимый, не placeholder-as-label).
- `for` соответствует `id`.
- `aria-describedby` для help-текста / ошибок.
- `autocomplete` атрибут для стандартных полей (email, name, tel, address-*).
- Required: `required` атрибут + `aria-required="true"` (избыточно, но safe для старых AT).
- Errors: `aria-invalid="true"` + видимое сообщение, не только цветом красным.

**Запрещено:**
- Placeholder вместо label.
- Validation только через цвет.
- `<input>` без `<label>` (даже с `aria-label` — visible label лучше).

См. также [RULE-FORMS.md](RULE-FORMS.md).

---

## PREFERS-REDUCED-MOTION

Уважаем настройку OS:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

- **Любая нон-функциональная анимация** уважает prefers-reduced-motion.
- Parallax, autoplay video с motion, infinite scroll — отключаем.
- **Critical motion** (loading spinner) — оставляем но укорачиваем.

---

## PREFERS-COLOR-SCHEME (опционально)

```css
@media (prefers-color-scheme: dark) {
  :root {
    --color-bg: #0a0a0a;
    --color-fg: #f0f0f0;
    /* контрасты по-прежнему ≥ 4.5:1 */
  }
}
```

Не обязательно, но если делаем dark mode — accessibility должна работать в обоих режимах.

---

## АВТОМАТИЧЕСКАЯ ПРОВЕРКА

Pre-deploy automated check:

| Tool | What | Command |
|---|---|---|
| **axe-core** (CLI) | Все автоматизируемые WCAG проверки | `npx @axe-core/cli {url}` |
| **Lighthouse** (CLI) | Accessibility score (target ≥ 95) | `npx lighthouse {url} --only-categories=accessibility` |
| **pa11y** | Альтернатива axe | `npx pa11y {url}` |
| **WebAIM WAVE** (browser) | Visual audit | extension |

**Ручная проверка (для каждой страницы):**
- Tab по всей странице — focus visible, order логичен.
- Screen reader (NVDA / VoiceOver) — landmarks читаются, контент не теряется.
- Zoom 200% — layout не ломается, нет horizontal scroll.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Semantic HTML — основа.** ARIA только когда semantic не достаточно.
2. **Один `<h1>` на странице** + иерархия без пропусков.
3. **Skip-link** первым в `<body>`.
4. **Focus-visible на всех interactive elements**, минимум 2px outline + 3:1 contrast.
5. **Контраст текста ≥ 4.5:1**, ≥ 3:1 для large/UI.
6. **`<label>` для каждого input.**
7. **Alt для всех контентных изображений**, `alt=""` для decorative.
8. **prefers-reduced-motion respected.**
9. **Lighthouse Accessibility score ≥ 95** в pre-deploy.
10. **Color-only signaling запрещён.**

---

## ЧТО ЗАПРЕЩЕНО

- `outline: none` без альтернативы.
- `tabindex` > 0.
- Placeholder вместо label.
- `<div onclick>` вместо `<button>`.
- Color-only error/success state.
- Autoplay video с звуком.
- Infinite scroll без accessible alternative.
- `<img>` без alt атрибута.
- Modal без `role="dialog"` + `aria-modal="true"` + focus trap.
- ARIA, дублирующая semantic.
- Контраст ниже WCAG AA.
- Размытые / низко-контрастные focus-states.

---

## АНТИПАТТЕРНЫ

1. **«ARIA-bombing»** — `role`, `aria-label` на каждом элементе → AT confusion.
2. **«Custom button»** — `<div onclick>` без keyboard handlers.
3. **«Hide for accessibility»** — `display: none` на screen-reader text (правильно: `.sr-only` clip-path technique).
4. **«Focus уродует дизайн, отключим»** — самый частый WCAG fail.
5. **Captcha без alternative** — блокирует слепых пользователей (используй reCAPTCHA v3 invisible или альтернативы).
6. **Modal без focus trap** — Tab уходит за пределы модалки.
7. **Live region на статичный контент** — orgasm AT-объявлений.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) | Semantic landmarks, heading hierarchy. |
| [RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md) | Focus styles, contrast tokens, prefers-reduced-motion. |
| [RULE-IMAGES.md](RULE-IMAGES.md) | Alt-text rules. |
| [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) | Alt пишется на этапе брифа. |
| [RULE-JAVASCRIPT.md](RULE-JAVASCRIPT.md) | Keyboard handlers, focus management для interactive components. |
| [RULE-FORMS.md](RULE-FORMS.md) | Form accessibility (labels, errors, autocomplete). |
| [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md) | Captions, transcripts. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: Lighthouse Accessibility ≥ 95, axe-core 0 violations. |

---

*Этот файл — обязательный. WCAG 2.2 AA — non-negotiable minimum.*
