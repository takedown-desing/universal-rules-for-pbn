# RULE: How to Create DESIGN.md for Each Project

Use when: initializing a new project's visual identity.

Related rules: [CSS-DESIGN](RULE-CSS-DESIGN.md), [CLAUDE-MD](RULE-CLAUDE-MD.md), [DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md), [WEBSITE-CLONER](RULE-WEBSITE-CLONER.md) (если клиент дал конкурентов — harvest их tokens в `drafts/design-harvest/competitor*/` и merge сюда с inspiration из `awesome-design-md/` → единый DESIGN.md), **[THEMATIC-DESIGN](RULE-THEMATIC-DESIGN.md) — MANDATORY check** if the project is geo-anchored (one country / region / jurisdiction); flag palette + country-themed imagery become 3rd synthesis vector alongside inspiration + harvest.

> **Reference article (RU):** [DESIGN.md — дизайн-система в одном файле для AI-кодинга.html](DESIGN.md%20%E2%80%94%20%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%20%D0%B2%20%D0%BE%D0%B4%D0%BD%D0%BE%D0%BC%20%D1%84%D0%B0%D0%B9%D0%BB%D0%B5%20%D0%B4%D0%BB%D1%8F%20AI-%D0%BA%D0%BE%D0%B4%D0%B8%D0%BD%D0%B3%D0%B0.html) — справочник по тому, как структурировать DESIGN.md, чтобы Claude Code / Sonnet / Opus стабильно генерировали UI согласно токенам, компонентам и adaptive-breakpoints. Использовать при создании DESIGN.md любого нового проекта.

---

## Step 0 — MANDATORY: pick inspiration + (optionally) harvest competitors

**Три параллельных источника питают DESIGN.md:**

1. **Inspiration (always applied):** pull 1–3 from `awesome-design-md/` — see Step 0.A below.
2. **Competitor harvest (only if client provided competitor URLs):** run `ai-website-cloner` per [RULE-WEBSITE-CLONER.md](RULE-WEBSITE-CLONER.md) — output `drafts/design-harvest/competitor*/tokens.md|components.md|layout.md`.
3. **Design intelligence (ui-ux-pro-max, optional):** industry-matched палитра / типографика / UI-стиль / анти-паттерны + 3-слойные токены — see Step 0.B below.

DESIGN.md = **synthesis** доступных источников, с явным rationale откуда взят каждый паттерн. Минимум 3 источника по [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md), запрет pixel-perfect копии одного конкурента. Хозяин синтеза и финальный гейт — [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md) (no template look); ни один источник не заменяет наш DESIGN.md, только питает его.

Если competitor harvest не применялся (клиент без конкурентов) — DESIGN.md строится от inspiration pool'a + brandbook клиента (если есть) + default values.

### Step 0.A — Pick 1–3 inspiration design systems

**Before writing the project's DESIGN.md from a blank template, pull inspiration from the curated `awesome-design-md/` collection.** Shared library of 59+ real DESIGN.md files extracted from sites like Apple, BMW, Stripe, Linear, Notion, WIRED, Sanity, Ferrari, Lamborghini, Tesla — each authored in the Stitch 9-section format.

> **Shared location (NOT copied into projects):** `~/seomachine/universal-rules-pbn/awesome-design-md\` — single vault used by every project at bootstrap. Update via `git pull` in one place. Also fetchable online: `npx getdesign@latest add <name>`.

Without this step, every project's DESIGN.md starts from the same template and produces the same templated look. The whole point of the inspiration library is to seed each new project with a different "visual DNA" so projects don't blur together.

### Workflow

1. **Read the index** at `~/seomachine/universal-rules-pbn/awesome-design-md\README.md` — 59+ systems grouped by category (AI, Dev Tools, Backend, Productivity, Design, Fintech, E-commerce, Media, Automotive). Browse individual systems under `~/seomachine/universal-rules-pbn/awesome-design-md\design-md\<name>\`.

2. **Pick 1–3 inspiration systems** that match the project's industry, audience, and tone. See the **Industry → Inspiration map** below.

3. **Pull the actual content:** `cd <new-project-root>` then run `npx getdesign@latest add <name>` for each. Each writes a 8–12 KB `DESIGN.md` into the current directory. Rename to `inspiration-<name>.md` to preserve them.

4. **Synthesize the project's own DESIGN.md** — borrow palette philosophy from one (e.g. BMW's "single accent color used only for interactive elements"), typography hierarchy from another (e.g. WIRED's serif-display + mono-uppercase-kicker), and component patterns from a third. Document the borrow lineage in the DESIGN.md preamble: "Inspired by: BMW (palette discipline), WIRED (typography), Sanity (red accent + editorial layout)."

5. **Then write the project's own tokens, components, and rules**, following the template below.

### Industry → Inspiration map (rough guide, override with judgment)

| Project context | Suggested inspiration systems (mix 2–3) |
|---|---|
| **Legal / professional services** (law firm, consulting) | BMW (German precision), Sanity (red editorial), WIRED (broadsheet density), Linear (minimalism) |
| **Crypto / fintech** | Stripe (gradient + weight 300), Revolut (dark cards), Coinbase (institutional blue), Kraken (data-dense) |
| **Tech / SaaS** | Linear (precise minimal), Vercel (B&W precision), Stripe, Notion (warm minimalism) |
| **AI / ML platform** | Claude (terracotta editorial), Cohere (dashboard), Together AI (blueprint), VoltAgent (terminal-native) |
| **E-commerce / retail** | Airbnb (warm coral, photo-driven), Nike (uppercase Futura, full-bleed), Shopify (cinematic dark), Apple (white space) |
| **Editorial / SEO content** | WIRED (broadsheet), Sanity (CMS editorial), The Verge (acid accents), Notion (warm serif) |
| **Luxury / premium** | Lamborghini (gold on black cathedral), Ferrari (chiaroscuro), BMW (engineered), Apple (cinematic), Bugatti (cinema-black) |
| **Developer tools** | Vercel, Linear, Raycast (productivity), Warp (terminal), Resend (minimal dark) |
| **Visual / creative** | Figma (multi-color playful), Framer (motion-first), Miro (yellow infinite canvas), Pinterest (masonry image) |
| **Documentation / data** | Mintlify (clean reading), Notion, ClickHouse (yellow technical), MongoDB (green leaf) |

**Rule of mix:** never copy one system 1:1 — that's still templated. Always blend 2–3, picking specific traits (palette from A, typography from B, layout from C). Each project ends up with a unique combination signature.

### Why this is mandatory now

The bug we keep hitting: writing DESIGN.md from the universal template produces 47 sites that look like cousins. Picking from the inspiration library forces each project to have a distinctive starting point. See [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md) for the full anti-template policy.

### Step 0.B — Design intelligence (ui-ux-pro-max) — опционально

Сторонний shared-tool **ui-ux-pro-max** (`~/seomachine/ui-ux-pro-max-skill/`) — генератор отраслевых дизайн-систем (67 стилей, 161 палитра, 57 пар шрифтов, 162 industry-reasoning правила, 99 UX-гайдов + анти-паттерны). Используем как **третий input-вектор** в синтез, НЕ как замену нашего процесса.

**Что берём (безопасные, локальные данные):**
- `src/ui-ux-pro-max/data/`: `styles.csv`, `typography.csv` (пары шрифтов), `ui-reasoning.csv` (industry → стиль), `ux-guidelines.csv` (анти-паттерны).
- `.claude/skills/design-system/` — 3-слойная token-архитектура (primitive → semantic → component) + `scripts/generate-tokens.cjs` (чистый локальный, без сети) для эмита токен-CSS.

**Как вплетаем:**
1. По нише проекта взять из `ui-reasoning.csv` рекомендованный UI-стиль + из `styles.csv`/`typography.csv` палитру и пару шрифтов как **кандидатов**.
2. Свериться с анти-паттернами `ux-guidelines.csv`.
3. Слить с inspiration (Step 0.A) + harvest (cloner) + thematic flag-палитрой ([RULE-THEMATIC-DESIGN.md](RULE-THEMATIC-DESIGN.md)) → наш `DESIGN.md` (oklch-токены, внешний CSS, 4 слоя по [RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md)).
4. 3-слойную token-модель использовать для структуры `tokens.css` (primitive → semantic → component совпадает с нашими слоями).

**Что НЕ берём:**
- **shadcn/ui компонентный слой** (React-only) — для статики/vanilla не используем; только на React/Next-проектах (см. [RULE-ADVANCED-STACKS.md](RULE-ADVANCED-STACKS.md)).
- Tailwind-as-default — у нас внешний CSS + переменные ([RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md)).
- Генерацию картинок (Gemini API) — у нас Pexels + брифы ([RULE-IMAGES.md](RULE-IMAGES.md)).

> Безопасность проверена: token-генерация и данные — локальные, без сети; сетевые части (Gemini-генерация, fetch-background→Pexels) опциональны и не вызываются. Это **shared studio tool**, не auto-активируемый плагин — вызываем его данные осознанно на этапе дизайна, гейт остаётся за [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md).

---

---

## Purpose

DESIGN.md is the visual contract for AI agents. It tells Claude (or any AI) exactly how the project should LOOK. Each project gets its own DESIGN.md with project-specific colors, typography, and component styles.

## Template Structure

```markdown
# DESIGN.md — [Project Name] Design System

## 1. Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| --color-primary | #[hex] | Brand primary, header bg, dark sections |
| --color-primary-hover | #[hex] | Primary hover state |
| --color-secondary | #[hex] | CTA buttons, accent elements, links |
| --color-secondary-hover | #[hex] | CTA hover state |
| --color-surface | #[hex] | Page background |
| --color-surface-alt | #[hex] | Alternate section background |
| --color-card-bg | #[hex] | Card backgrounds |
| --color-text | #[hex] | Main body text |
| --color-text-muted | #[hex] | Secondary/helper text |
| --color-border | #[hex] | Borders, dividers |
| --color-dark | #[hex] | Dark section backgrounds |
| --color-on-dark | #[hex] | Text on dark backgrounds |

## 2. Typography

- **Primary font:** [Font Name] (Google Fonts)
- **Weights used:** [300, 400, 500, 600, 700, 900]
- **Secondary font (optional):** [Display/Serif font if any]
- **Monospace:** JetBrains Mono (for labels, code)

### Type Scale
| Element | Size | Weight | Line Height |
|---------|------|--------|------------|
| h1 | clamp(2rem, 3.5vw, 3rem) | 800 | 1.15 |
| h2 | clamp(1.5rem, 2.5vw, 2rem) | 700 | 1.25 |
| h3 | clamp(1.2rem, 2vw, 1.5rem) | 600 | 1.3 |
| body | 1rem-1.1rem | 400 | 1.7 |
| small | 0.875rem | 400 | 1.5 |

## 3. Spacing & Layout

- **Max width:** [1360px / 1440px]
- **Container padding:** [2.5rem desktop, 1.25rem mobile]
- **Section padding:** [4.5rem / 6rem vertical]
- **Grid gap:** [1.5rem]
- **Header height:** [72px]

## 4. Visual Style

- **Corners:** [rounded (specify radius) / sharp (0px)]
- **Shadows:** [yes (specify) / no]
- **Border style:** [ghost/subtle / heavy/visible / none]
- **Image treatment:** [none / grayscale(X%) brightness(X)]
- **Hover effects:** [translateY(-Xpx) / opacity change / color change]

## 5. Header Layout

[Describe: sticky/fixed, background treatment, logo position, nav style, CTA button, mobile menu approach]

## 6. Hero Section Pattern

[Describe: background, content position, CTA layout, image placement if any]

## 7. Card Component

[Describe: background, border, padding, hover effect, content structure]

## 8. Button Styles

| Variant | Background | Text | Border | Hover |
|---------|-----------|------|--------|-------|
| Primary | --secondary | white/dark | none | --secondary-hover + lift |
| Outline | transparent | --text | --border | bg fill |

## 9. Footer Layout

[Describe: columns, background, link style, legal row]

## 10. What NOT To Do

- [No figcaption elements]
- [No shadows / or no rounded corners — project-specific]
- [No gradients / or specific gradient rules]
- [No external font beyond specified]
```

## Per-Project Customization Examples

### Example: Premium/Corporate Style
```
Colors: Navy + Gold
Corners: Sharp (0px)
Shadows: None or ghost
Borders: Minimal underlines
Typography: Inter (clean, modern)
Images: Grayscale filter
```

### Example: Modern/Startup Style
```
Colors: White + Orange/Red accent
Corners: Rounded (16-32px)
Shadows: Card shadows on hover
Borders: Subtle
Typography: Inter (friendly)
Images: Full color, large heroes
```

### Example: Professional/Legal Style
```
Colors: Dark blue + Red accent
Corners: Sharp (0px)
Shadows: None
Borders: Strong separators
Typography: Inter (authoritative)
Images: Business photography
```

## Size Target

- **Ideal:** 3000-8000 tokens (~100-250 lines)
- Can be longer than CLAUDE.md because it's reference material
- Organize with clear headings for quick scanning

## NEVER

- Never create a project without DESIGN.md
- Never mix visual rules into CLAUDE.md — keep them in DESIGN.md
- Never use vague terms ("nice colors", "modern look") — use exact hex codes and pixel values
- Never specify more than 12 color tokens — keep it constrained
- Never omit the "What NOT To Do" section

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
