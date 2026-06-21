# 07. Дизайн-система проекта: workflow

Этот файл описывает, **как создаётся `DESIGN.md`** — визуальный контракт проекта, на который опираются вёрстка и контент-генерация.

Каноническое правило — `RULE-DESIGN-MD.md`. Сопутствующие — `RULE-DESIGN-DIVERSITY.md`, `RULE-CSS-DESIGN.md`, `RULE-THEMATIC-DESIGN.md`, `RULE-WEBSITE-CLONER.md`.

---

## Зачем вообще отдельный DESIGN.md

Когда Claude Code (или любой AI-агент) генерирует HTML/CSS/компоненты, ему нужен **визуальный контракт**. Без него 47 наших проектов выглядят одинаково — бежевый фон, одна и та же сетка, одинаковый header, "Claude-template look".

`DESIGN.md` — это единый markdown-документ, который:
- перечисляет **все токены** (цвета, типографика, spacing, радиусы, тени);
- описывает **компоненты** (header, hero, card, button, footer, form) с их вариантами и hover-state;
- фиксирует **breakpoints** и поведение на каждом;
- содержит **"Что NOT делать"** — список антипаттернов для этого конкретного проекта.

Agent читает `DESIGN.md` → генерит UI по этому контракту → проект выглядит узнаваемо.

---

## Три источника `DESIGN.md`

```
             ┌─────────────────────────────────┐
             │           DESIGN.md             │
             │       (финальный синтез)        │
             └──────────────┬──────────────────┘
                            │
       ┌────────────────────┼────────────────────┐
       │                    │                    │
       ▼                    ▼                    ▼
┌─────────────┐      ┌─────────────┐      ┌──────────────┐
│ awesome-    │      │  cloner     │      │  thematic    │
│ design-md   │      │  harvest    │      │  palette     │
│ (2–3 систем)│      │ (конкуренты │      │ (если проект │
│             │      │ если есть)  │      │ geo-anchored)│
└─────────────┘      └─────────────┘      └──────────────┘
```

### Источник 1 — `awesome-design-md` (всегда применяется)

Папка `seomachine\universal-rules-pbn\awesome-design-md\design-md\<name>\`. 66+ готовых `DESIGN.md` из реальных сайтов: Apple, BMW, Stripe, Linear, Notion, WIRED, Sanity, Claude (Anthropic), Cohere, Vercel, Framer, Airbnb, Nike, Ferrari, Lamborghini, Tesla, и т.д.

**Правило:** на каждый проект — **pick 1–3 inspiration system**, blend их свойства:
- Палитру от одного (BMW — дисциплина "single accent color, interactive-only").
- Типографику от другого (WIRED — serif-display + mono-uppercase-kicker).
- Компоненты от третьего (Sanity — editorial red accent).

**Никогда не копируем 1 систему 1:1** — это всё ещё template. Всегда blend ≥2.

**Документируем lineage** в преамбуле `DESIGN.md`:
```
Inspired by:
- BMW — palette discipline (single accent, weight extremes)
- WIRED — typography (serif display + uppercase mono kicker)
- Sanity — red editorial accent + editorial layout
```

Как **быстро подтянуть** inspiration в новый проект:
```bash
cd <project-root>
npx getdesign@latest add bmw
npx getdesign@latest add wired
npx getdesign@latest add sanity
# переименовать, чтобы не затирало свой DESIGN.md:
mv DESIGN.md inspiration-bmw.md    # после add bmw
```

Или просто читать напрямую `seomachine\universal-rules-pbn\awesome-design-md\design-md\<name>\DESIGN.md`.

Git-источник: https://github.com/VoltAgent/awesome-design-md.

### Источник 2 — `ai-website-cloner` harvest (если клиент дал конкурентов)

Когда в `master.md §Competitors` есть ≥2 URL с тегом `[design-reference]`, запускаем cloner для extract дизайн-языка конкурентов.

**Workflow** (из `RULE-WEBSITE-CLONER.md`):

```
Для каждого конкурента последовательно (не параллельно):

1. Scratch-копия template
   cp -r seomachine/universal-rules-pbn/ai-website-cloner  seomachine/projects/{client}-harvest-{competitor}
   cd seomachine/projects/{client}-harvest-{competitor}
   npm install

2. Claude Code в scratch-папке + /clone-website <5 URL> с инструкцией
   "Phase 1–3 only, do NOT dispatch Phase 4 React builders or Phase 5 assembly"

3. Подождать Phase 1 (screenshots + tokens) → 2 (fonts + colors + globals) → 3 (component specs).
   Ориентир: 15–25 минут на конкурента × 5 URL.

4. STOP после Phase 3. Не запускать Phase 4/5 (Next.js React-код).

5. QA extraction:
   docs/research/DESIGN_TOKENS.md — ≥8 colors, ≥6 typography tier, ≥6 spacing, ≥3 radii, ≥2 shadows
   docs/research/COMPONENT_INVENTORY.md — ≥8 компонентов
   docs/research/LAYOUT_ARCHITECTURE.md — grid, max-width, ≥3 breakpoints
   docs/design-references/*.png — screenshots desktop + mobile

6. Harvest в клиентский проект:
   cp docs/research/DESIGN_TOKENS.md       → <client>/drafts/design-harvest/competitorA/tokens.md
   cp docs/research/COMPONENT_INVENTORY.md → <client>/drafts/design-harvest/competitorA/components.md
   cp docs/research/LAYOUT_ARCHITECTURE.md → <client>/drafts/design-harvest/competitorA/layout.md
   cp -r docs/design-references/           → <client>/drafts/design-harvest/competitorA/screenshots/

7. НЕ копируем public/images/ (IP конкурента) и src/ (React код).

8. Удалить scratch:
   rm -rf seomachine/projects/{client}-harvest-{competitor}
```

**Повторить для B, C конкурентов.** Последовательно, не параллельно.

Git-источник cloner: https://github.com/JCodesMore/ai-website-cloner-template.

### Источник 3 — Thematic palette (если проект geo-anchored)

Правило `RULE-THEMATIC-DESIGN.md` — для проектов, привязанных к конкретной стране / региону / юрисдикции (услуги в стране X, компания из региона Y, relocation в Z).

**Применять**, когда сайт должен за 3 секунды просигналить "мы реально отсюда":
- юридические / корпоративные / регистрационные услуги в конкретной стране
- tax / accounting в конкретной стране
- банкинг / visa / relocation
- local directory / tourism / real-estate

**НЕ применять** для global SaaS, borderless fintech, AI platform без геопривязки — там flag-палитра читается политизированно.

**Шаги:**

1. **Достать flag-палитру из официального источника** — Pantone PDF страны, либо Wikipedia "Flag of <country>" (таблица Pantone), либо encycolorpedia как fallback.
2. **Конвертировать Pantone → HEX** (не eyedropper из PNG флага).
3. **Перевести в interaction-discipline:**
   - Primary flag colour → `--color-accent` (interactive-only: кнопки, links, focus-ring, active-nav).
   - Deeper tonal variation → `--color-accent-hover`.
   - White from flag → `--color-card-bg` (pure) и `--color-surface` (warm off-white).
   - Body text — charcoal (`#1A1D24`), НЕ pure black, НЕ flag-dark.
   - Dark sections — neutral (`#1A1D24`), НЕ flag-coloured.
4. **Собрать Swiss-/German-/Japanese-specific photography pool** (архитектура → пейзаж → валюта → документы). Избегать клише (чьё-то национальное folklore).

Canonical таблица палитр флагов 18+ стран — `RULE-THEMATIC-DESIGN.md §STEP 1`.

---

## Синтез финального `DESIGN.md`

Когда есть:
- 2–3 inspiration из `awesome-design-md\`
- `drafts/design-harvest/competitor*/` (если были конкуренты)
- Flag palette (если geo-anchored)

Запускаем **один synthesis subagent** (НЕ parallel — single-pass задача).

В Claude Code:
```
Собери финальный DESIGN.md проекта:
- 2–3 inspiration: <bmw + wired + sanity>
- harvested profiles: drafts/design-harvest/competitorA, B, C
- thematic palette: <country> flag по RULE-THEMATIC-DESIGN

Требования:
- ≥3 source lineage (inspiration + harvest + thematic) зафиксированы в преамбуле
- tokens в oklch (современный цветовой формат)
- компонент-каталог описывает откуда взят каждый паттерн (header по стилю A, cards по стилю B)
- anti-patterns observed зафиксированы в §"Что NOT делать"

По RULE-DESIGN-MD и RULE-DESIGN-DIVERSITY.
```

### Структура финального `DESIGN.md`

16 секций (из `DESIGN.md` reference article):

1. **Inspiration lineage** — что от кого взяли, rationale.
2. **Explicit rejections** — что в harvested profiles наблюдали, но явно отвергли.
3. **Color palette** — таблица tokens с HEX / oklch / usage + rules.
4. **Typography** — fonts (max 3), weights (3 tier), type scale clamp-based, eyebrow spine, line-heights, letter-spacing.
5. **Spacing & Layout** — base unit, scale, max-width, padding, gap, header height, reading column.
6. **Visual style** — corners, shadows, borders, transitions, hover-states.
7. **Header layout** — DOM skeleton, height, logo, nav, CTA, mobile drawer.
8. **Hero section pattern** — 2 variants (HeroDark / HeroSlim) с полной анатомией.
9. **Card component** — default / featured / stat / person / canton variants.
10. **Button styles** — primary / secondary / tertiary / inverse / micro-CTA.
11. **Forms** — input field, label, focus state, error, required indicator.
12. **Footer layout** — columns, heading, links, address, legal row.
13. **Iconography** — library choice (Lucide default), stroke width, size.
14. **Imagery system** — photography source, aspect ratios, format (AVIF + WebP), team portraits, decorative graphics policy.
15. **Responsive breakpoints** — 4 tiers (mobile / tablet / desktop / wide).
16. **What NOT to do** — анти-паттерны для ЭТОГО проекта.

Размер: 3000–8000 tokens (~100–250 строк).

---

## Принципиальные правила (`RULE-DESIGN-DIVERSITY.md`)

1. **Минимум 3 источника синтеза.** Один — template look.
2. **Один `<h1>` на страницу.** Без исключений.
3. **`.wrap` max-width 1280px** — все секции внутри wrapper'а, без `.bleed-band` exception.
4. **≥5 section types** — не однообразная карточная лента.
5. **Hero variation** — минимум 2 разных hero patterns (HeroDark на главной, HeroSlim на внутренних).
6. **Кастомный SVG logo**, не `<text>` логотип, не font-based.
7. **Custom icons** (Lucide или собственные), не FontAwesome / Heroicons.

---

## Типовые ошибки

| Ошибка | Почему плохо | Как делаем |
|---|---|---|
| Скопировали 1 inspiration 1:1 | Template look | Blend ≥2 inspiration + (опц.) 2+ harvest + (опц.) thematic palette |
| Flag colour как block background | "Политический плакат" | Flag colour ТОЛЬКО interactive (buttons, links, focus) |
| Accent > 5% pixel area | Декоративное применение | Кнопки + links + focus-ring + active-nav, нигде больше |
| Em-dash в DESIGN.md тексте | AI-signal | Запятые / точки / двоеточие / скобки |
| 8+ цветовых tokens | Токены теряют смысл | ≤12 tokens, constraint по RULE-DESIGN-MD |
| `<style>` в HTML | Не кэшируется, нельзя ревьюить | Только внешний CSS в `output/css/` |
| `style="..."` attributes | Bypass design system | Utility class в `components.css` |
| Carousel на hero | Banned по `RULE-DESIGN-DIVERSITY` | Static hero или three-path cards |
| Нет "Что NOT делать" секции | Потерянный контекст для будущего | Обязательная секция 16 `DESIGN.md` |

---

## Связь `DESIGN.md` с вёрсткой

`DESIGN.md` → `output/css/tokens.css` (CSS variables) → `output/css/base.css` + `components.css` (классы) → HTML через `<link rel="stylesheet">`.

Каждый токен из `DESIGN.md` превращается в CSS custom property:

```markdown
## DESIGN.md §1 Color Palette
| Token | HEX | Usage |
|---|---|---|
| --color-accent | #DA291C | Primary interactive accent (flag of CH) |
```

→ `output/css/tokens.css`:
```css
:root {
  --color-accent: #DA291C; /* Primary interactive — flag of CH, RULE-THEMATIC-DESIGN */
}
```

Подробнее о CSS layer architecture — `RULE-CSS-DESIGN.md`.

---

## Дальше

- [08-knowledge-base.md](08-knowledge-base.md) — olw и общая wiki.
- [09-deployment.md](09-deployment.md) — CSS → build → deploy pipeline.
