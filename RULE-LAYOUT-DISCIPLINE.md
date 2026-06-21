# RULE: LAYOUT DISCIPLINE
# Универсальное правило: запреты на layout-ошибки, которые визуально рушат «единый дизайн».
# Применять при любой правке CSS и при создании новых страниц.

> **Принцип:** SEO-audit зелёный не означает визуально-корректный сайт. Этот файл — чеклист визуальных NEVER, каждый пункт — из реально допущенных ошибок.

---

## NEVER — Typography

1. **Never** использовать разные `font-size` на H1 для разных heros. Один размер — везде. Исключение: hero-flagship (homepage) может использовать display-size +1 тир, но тогда это единый display-размер, не per-page вариация.
2. **Never** переопределять heading font-size в компоненте (например, `.pillar-hero h1 { font-size: X }`). Заголовок наследует от `base.css h1`. Компонент влияет на padding/margin/max-width, но не на размер.
3. **Never** смешивать fluid (`clamp()`) и fixed (`px`) размеры в одной type-scale. Если H1 — `clamp()`, то H2/H3/H4 тоже `clamp()`. Если H1 — px, то все px.
4. **Never** вводить `clamp()` на type scale, если клиент просит фиксированные размеры. Слушать формулировку — «в пикселях» / «одинаковый размер» = flat px.
5. **Never** оставлять H2/H3 без `margin-bottom`. Заголовок без нижнего отступа слипается со следующим параграфом. Минимум: H2 `margin-bottom: space-5`, H3 `margin-bottom: space-4`.
6. **Never** писать `font-size: var(--token)` когда токен содержит `size / line-height` (формат CSS font shorthand). Это невалидный CSS, браузер игнорирует. Либо разделяйте токены на `--size-X` + `--lh-X`, либо используйте `font: var(--token)` shorthand.

## NEVER — Content zone / container

7. **Never** делать hero шириной 1200 px, а текст под ним — 720 px. Визуальный обрыв ширины = «один блок шире, другой уже» = низкое доверие. Одна ширина для всех блоков на странице.
8. **Never** вводить несколько `--container-*` токенов, которые должны быть одинаковыми, но записаны разными значениями. `--container-max: 1200, --container-article: 720, --container-wide: 1320` — три конфликтующие истины, каждая используется где-то по случайности.
9. **Never** оставлять `--container-*` токен, который не используется в HTML. Мёртвые токены = недоверие к design system.
10. **Never** добавлять `max-width: Nch` на контент внутри контентной зоны, если задача — растянуть. Если клиент просит «на всю ширину», `p { max-width: 72ch }` ломает требование. Если ch-ограничение нужно — применять ко ВСЕМ блокам одного типа, не частично.

## NEVER — Typography utilities vs layout

31. **Never** добавлять `max-width`, `width`, `margin: auto` или любые layout-свойства в типографический utility-класс (`.prose-r`, `.article-body`, `.reading-col` и т.п.). Типографический класс отвечает за шрифт, интерлиньяж, отступы между элементами — и только. Ширину контролирует родительский layout-контейнер (`.container-x`, `.wrap`, `.grid-col`).

    **Проблема, которую это правило предотвращает:**
    Агент пишет `.prose-r { max-width: 68ch }`. Внутри секции с `container-x` (max 1280 px) это даёт узкую левую колонку 640 px. Клиент видит сайт «не растянутым на всю ширину» — хотя контейнер корректен. Исправление: удалить `max-width` из `.prose-r`, оставить только типографику. Контейнер делает своё, утилита — своё.

32. **Never** смешивать в одном классе layout-ответственность и typography-ответственность. Если класс называется `.prose-r`, `.body-text`, `.article-copy` — в нём допустимы только:
    - `font-size`, `line-height`, `letter-spacing`
    - `color` (текстовый)
    - `margin-bottom` / `margin-top` на дочерних элементах (p, h2, h3, ul, li...)
    - `a { ... }`, `code { ... }`, `blockquote { ... }` — стили дочерних тегов

    Запрещено в типографическом классе:
    - `max-width`, `min-width`, `width`
    - `margin: auto` (centering)
    - `padding-left`, `padding-right` (горизонтальные — это layout)
    - `display: grid/flex` с `align-items` на верхнем уровне

33. **Never** создавать отдельный reading-column через typography-класс. Если по дизайну нужен узкий текстовый столбец (reading width ~65–75 ch) — это layout-решение, не typography. Правильная реализация: отдельный layout-wrapper `<div class="col-reading">` с `max-width: 72ch; margin: 0 auto`, внутри которого лежит `.prose-r` без ширинных ограничений.

    ```html
    <!-- Правильно: layout и typography разделены -->
    <div class="col-reading">   <!-- layout: 72ch centered -->
      <div class="prose-r">     <!-- typography: font/margin only -->
        <p>...</p>
      </div>
    </div>

    <!-- Неправильно: typography-класс делает layout -->
    <div class="prose-r">       <!-- prose-r содержит max-width: 68ch — ЗАПРЕЩЕНО -->
      <p>...</p>
    </div>
    ```

## NEVER — Utility / class naming

11. **Never** создавать параметрические серии классов (`.heading-constrained-20/-22/-24/-26`). Максимум 2–3 semantic варианта (`.heading-tight`, `.heading-default`, `.heading-long`). 4+ числовых варианта = никто не помнит, какая разница.
12. **Never** плодить near-duplicate utility-классы (`.body-lede`, `.body-lede-52`, `.body-lede-60`, `.body-lede-62`, `.body-lede-62-sm`, `.body-lede-62-v2`). Консолидируйте в один класс. Сохранение «legacy alias» — только если HTML нельзя перегенерить.
13. **Never** оставлять single-use utility-классы в trailer больше 3–5 штук. Если `.flex-end-gap-7` используется 1× — это намёк, что декларация должна жить в компоненте, а не в utility layer.
14. **Never** называть классы цифро-хэшами (`.u-4eb23a`, `.u-492a71`). Инструменты auto-extract обязаны давать semantic имена через LUT, иначе класс нечитаем и не переиспользуется.

## NEVER — Duplication

15. **Never** запускать `extract-inline-css.js` без последующего dedup-пасса. Скрипт сохраняет блоки per-source-file — одни и те же rules (`.breadcrumbs`, `.byline`, `.article-body`) оказываются в CSS 10–20 раз.
16. **Never** определять один и тот же компонент дважды в разных CSS-файлах с разными значениями (`.byline` в `components.css` с одним padding, `.byline` в `pages.css` с другим — silent drift).
17. **Never** допускать >1 variant общих partials (`header`, `footer`, `svg-sprite`) — это вопрос partial-системы, но и CSS тоже. Автоматический drift-check обязателен.

## NEVER — Tables

18. **Never** оставлять таблицу без `table-layout: fixed; width: 100%`. Auto-layout раздувает колонки по содержимому — результат рваный.
19. **Never** смешивать `text-align: right` (на числовых ячейках) и `left` (на текстовых) в одной таблице. Выберите одно выравнивание. Числовая выравниваемость достигается через `font-variant-numeric: tabular-nums` + моно-шрифт, align остаётся left.
20. **Never** публиковать таблицы без mobile-поведения. Минимум: `@media (max-width: 640px) { table { display: block; overflow-x: auto; } }`. Попытка пересобрать таблицу в cards — сложно и ломает скриншоты / shares.
21. **Never** оставлять ячейки без `word-wrap: break-word` + `overflow-wrap: break-word`. Длинные строки (URL, длинные числа, нормативные refs) ломают layout.

## NEVER — Responsive

22. **Never** писать адаптив с одним breakpoint. Минимум: 640 (mobile / mobile-tablet) + 1024 (tablet / small laptop). Один breakpoint = desktop и tablet-landscape выглядят как mobile-портрет.
23. **Never** оставлять `grid-12` child с `col-span-7` в `@media` где grid становится 6-col. Детям forced `grid-column: 1 / -1` на collapse, иначе silent overflow.
24. **Never** позволять hero H1 на mobile оставаться 40–64 px. Mobile-step обязателен: один `@media (max-width: 640px)` снижает всю heading-scale на 1 тир.

## NEVER — Components

25. **Never** оставлять card без visible hover state. `border-color` сдвигом на 4% пользователь не видит. Минимум: `transform: translateY(-2px)` + `box-shadow`. Icon/arrow animation — плюс.
26. **Never** делать FAQ summary < 20 px. Вопросы должны читаться. При FAQ schema это напрямую ударяет по rich snippet CTR.
27. **Never** использовать `.stat__num` для текста (например, place-name list). Stat-стили (tnum, tight tracking, big font) — только для чисел. Для текстовых слотов — отдельный класс.
28. **Never** оставлять inline `style=""` атрибуты на элементах — абсорбируйте в utility или component. Inline styles = visual drift, непереиспользуемость.

## NEVER — Breakpoint arithmetic

29. **Never** писать `@media (max-width: 820px)` и ожидать, что это корректно покроет и mobile, и tablet. 820 — произвольное значение; стандартные пороги 640 / 1024 / 1280.

## NEVER — Documentation drift

30. **Never** писать CSS, который противоречит своему собственному комментарию. Комментарий `/* was 18px, now 21px */` в коде — это маркер, что автор не уверен. Либо убирайте комментарий, либо обновляйте до правды.

---

## NEVER — Dark sections & text contrast

37. **Never** put text inside a dark-background section (hero, topbar, footer, dark strip) without an explicit `color` rule. Text elements (spans, anchors, h2-h4, p) inherit `--color-text-body` (#374151) from body — invisible on dark backgrounds. Every element inside a dark surface must have `color: white`, `color: rgba(255,255,255,0.X)`, or `color: var(--color-text-inverse)` set explicitly in CSS.

38. **Never** use undefined CSS custom properties. If `--color-heading`, `--color-text`, `--color-primary` are not declared in `:root`, the browser falls back to the inherited value — usually dark body text on a dark background. Before shipping a component, grep for every `var(--X)` it uses and verify each exists in the design system's variable manifest.

39. **Never** leave `.hero-sub`, `.page-hero p`, `.page-hero h2`, `.page-hero h3` without explicit color rules in CSS. These elements are inside a dark-overlay hero but their tags have no color set — they inherit dark body color and disappear against the dark photo background.

---

## NEVER — Hero layout

40. **Never** add `display: flex` to a hero section without also setting `width: 100%` on its direct `.container` child. Flex layout causes the child to shrink to content width instead of filling the viewport, creating a large left gap on desktop.

41. **Never** publish a page with `<section class="page-hero">` that has no background image or background color. A plain dark block with no image is not a finished hero — it reads as a broken page. Every page-hero must have a `<div class="page-hero-bg">` with a `background-image` URL (or an explicit dark surface color).

42. **Never** use `position: absolute` for a hero background element without also setting `position: relative; z-index: 1` on the hero's `.container`. Without it, the absolutely-positioned background overlaps the content in CSS stacking order (positioned elements layer above static ones), making hero text invisible.

---

## NEVER — Navigation

43. **Never** set the hamburger menu breakpoint at `max-width: 767px`. This leaves tablets (768px–1023px) with a full desktop nav that breaks at medium widths. Standard breakpoint for hamburger: `max-width: 1023px` (both CSS rule and any inline `<style>` override on the page).

44. **Never** place two long text strings side-by-side in a flex topbar row without wrapping or hiding on narrow screens. Combined width (~550px) overflows 425px viewports, causing a horizontal scrollbar. Rule: at `≤639px`, hide the secondary topbar string (`display: none`) and keep only the primary item, or add `flex-wrap: wrap`. Add `overflow-x: clip` on `html` and `body` as a safety net.

---

## NEVER — CSS selectors & HTML consistency

45. **Never** write a CSS rule that targets a specific HTML element tag for a component heading (e.g., `.footer-col h4`) when the actual HTML uses a class instead (`.footer-col-title` on a `<p>`). The rule misses every element and the heading renders in default dark color on whatever background. Always match selector to actual HTML — tag or class, never assume both exist.

46. **Never** write `.sidebar-toc ol { ... }` rules without an identical rule for `.sidebar-toc ul`. If the HTML switches between `<ol>` and `<ul>` (or different authors use different markup), the unmatched list gets browser-default bullet/number styling. Target both: `.sidebar-toc ol, .sidebar-toc ul { ... }`.

---

## NEVER — Partials & structural consistency

47. **Never** hand-edit header or footer inside individual page HTML files once a partial system (`partials/header.html`, `partials/footer.html`) exists. All edits go to the partial source only. Running the build script (`scripts/build-partials.js` or equivalent) propagates changes to every page. Direct page edits will be overwritten on the next build.

48. **Never** link from the footer (or sitewide nav) to pages that carry `<meta name="robots" content="noindex">`. Crawlers follow footer links on every page — linking to noindex content creates crawl budget waste and may signal low-quality site architecture. Before adding any URL to the footer, confirm it is indexable.

---

## NEVER — Breadcrumbs

49. **Never** use `<ol><li>` with `/` text separators for breadcrumbs. This renders as a bulleted list. Use the flat pattern: `<a href="/">Home</a><span class="breadcrumb-sep">›</span><span>Page Title</span>`. One pattern site-wide — no mixing of the two.

---

## NEVER — Content grid spacing

50. **Never** start `<main class="content-grid">` (or equivalent) immediately after the closing `</section>` of the hero with no spacing. Without `padding-top` on the content grid, the sidebar and article body appear flush against the hero's bottom edge. Set `padding-top: var(--space-16)` and `padding-bottom: var(--space-20)` on `.content-grid` in CSS.

---

## NEVER — Bleed bands / surface panels (rounded background sections)

> Универсальный pattern: внешний div с скруглёнными углами и заливкой (cream / elevated / dark / accent панель), внутри которого лежит контент с собственными vertical отступами секции. Bootstrap-аналог: «card». Tailwind-аналог: `<section class="bg-amber-50 rounded-xl"> <div class="py-24"> ...content... </div> </section>`.

34. **Never** красить background на bleed-band-обёртку, не задавая ей или её inner-content-wrapper'у **горизонтального** padding. Visual contract «панель имеет цвет» обязывает к visual breathing room с обоих краёв. Если pattern такой:

    ```html
    <div class="bleed-band surface-cream-tint">
      <div class="section-y">  <!-- только vertical padding -->
        <h2>Заголовок</h2>
        <p>Текст...</p>
      </div>
    </div>
    ```

    и `.section-y` определён как `padding-top: V; padding-bottom: V` (без horizontal), то текст и grid'ы упираются в окрашенный край панели — «прижато к краю», особенно заметно на широких экранах где cream/dark панель растянута до 1224+ px, а контент стартует от позиции 0.

    **Правильно:** определить отдельное правило, которое гарантирует horizontal padding на inner content для ВСЕХ surface-панелей:

    ```css
    .bleed-band > .section-y,
    .bleed-band > .section-y-tight {
      padding-left:  clamp(32px, 5vw, 80px);
      padding-right: clamp(32px, 5vw, 80px);
    }
    ```

    либо положить horizontal padding прямо на `.bleed-band` (если CTA-panel'ы и т.п. не имеют собственного inner padding, который удвоится).

35. **Never** иметь разные inner-padding значения на разных типах surface-панелей в пределах одного сайта. Типичный случай drift'а: `.cta-panel` объявлен с `padding: clamp(32, 5vw, 80)` (специальный компонент), а `.section-y` внутри generic bleed-band — с `padding: clamp(24, 4vw, 56)`. На одной странице визитёр видит CTA-band с 60-80 px inset и cream-tint section выше с 49 px inset → «один блок дышит, другой прижат» → ощущение неаккуратной верстки.

    **Правильно:** один inner-padding token (`--space-panel-inset`) для всех bleed/surface панелей. CTA-band, cream-tint section, elev-card, dark-strip — все опираются на один источник истины. Если visual rhythm требует, чтобы CTA-band имел больший inset чем generic section — это **должно** быть осознанным design-decision, описанным в DESIGN.md, не silent drift.

36. **Never** ожидать, что vertical-padding-only utility-класс (`.section-y`, `.py-large`, `.section-tight`) автоматически покроет horizontal-padding нужду внутри bleed-band. Эти классы по semantics отвечают только за `padding-top/bottom`. Horizontal padding для bleed-band content — это **отдельная** layout-обязанность, которая должна быть задекларирована явным правилом или отдельным utility (`.panel-inset-x`).

    **Корневая причина частоты этой ошибки:** агенты копируют пример bleed-band из проекта где padding наследуется от родительского `.container-x`, и забывают, что когда `.bleed-band` рендерится с собственным background-color, container-x padding уже не выполняет функцию visual inset — окрашенный фон растягивается до краёв bleed-band div, а container-x padding остаётся снаружи.

    **Минимальный inset для surface-панелей:**
    - Mobile (<640 px): ≥ 24 px (комфорт ≥ 32 px)
    - Tablet (640–1024): ≥ 40 px
    - Desktop (1024+): ≥ 56–80 px (panel-aware: CTA / hero уровня — больше; rhythm-strip — поменьше)

    Реалистичный универсальный clamp: `clamp(32px, 5vw, 80px)` подходит для большинства cream/elevated/dark панелей.

---

## CHECKLIST перед публикацией

- [ ] `grep "font-size" output/css/` даёт единый набор значений (один h1-размер на весь сайт).
- [ ] `grep "max-width.*px" output/css/` на `--container-*` даёт ≤2 уникальных значения (1 для layout, 1 для narrow inner column если есть).
- [ ] Типографические utility-классы (`.prose-r`, `.article-body`, `.reading-col` и т.п.) не содержат `max-width`, `width`, `margin: auto`. Ширину контролирует только родительский layout-контейнер.
- [ ] Если нужна narrow reading column — это отдельный layout-wrapper (`col-reading`), а не `max-width` внутри typography-класса.
- [ ] `grep "clamp(" output/css/` даёт пустой результат если проект на fixed px.
- [ ] Нет `.X-52`, `.X-60`, `.X-62`, `.X-62-sm`, `.X-62-v2` параметрических серий — максимум 3 semantic варианта любого utility.
- [ ] Все таблицы: `table-layout: fixed` + `text-align: left` везде.
- [ ] Mobile DevTools 375 px: heading shrunk, table scrolls, grid collapses корректно.
- [ ] `pages.css` не содержит >1 definition каждого общего селектора (`.breadcrumbs`, `.byline`, `.faq`, `.article-body`, `.last-updated`).
- [ ] H2/H3 имеют `margin-bottom` для breathing room.
- [ ] `col-span-*` внутри grid-12 имеют `@media` fallback `grid-column: 1 / -1` на collapse.
- [ ] Все bleed-band / surface-panel блоки с background-color имеют horizontal padding на inner content ≥ 32 px (mobile) / ≥ 56 px (desktop). Вручную проверить в DevTools: cream/elev/dark панель → inner H2 / paragraph должен иметь visible inset с левого края панели, не упираться в окрашенный край.
- [ ] Один inset-стандарт для всех surface-панелей сайта (CTA-band, cream-tint section, elev-card, dark-strip) — не silent drift между разными значениями.
- [ ] Все элементы внутри тёмных секций (hero, topbar, footer, dark strip) имеют явный `color: white` или `rgba(255,255,255,...)` — не наследуют тёмный body color.
- [ ] `grep "var(--" output/assets/css/style.css` — каждая используемая переменная объявлена в `:root`. Ни одного undefined custom property.
- [ ] Каждая страница с `.page-hero` имеет `<div class="page-hero-bg">` с background-image. Нет пустых тёмных блоков.
- [ ] `.hero > .container` и `.page-hero > .container` имеют `width: 100%` и `position: relative; z-index: 1` в CSS.
- [ ] Hamburger breakpoint — `max-width: 1023px` везде (CSS + любые inline `<style>` блоки на страницах).
- [ ] Topbar на 375px: нет горизонтального скролла. Длинные flex-строки скрыты или переносятся.
- [ ] `html, body { overflow-x: clip }` установлен в глобальном CSS как safety net.
- [ ] Footer селекторы для заголовков колонок совпадают с реальным HTML (класс vs тег).
- [ ] Ни одна URL в footer и nav не ведёт на страницу с `noindex`.
- [ ] Breadcrumbs — единый flat-паттерн `›` на всех страницах. Нет `<ol><li>` с `/` сепараторами.
- [ ] `.content-grid` или `<main>` после hero имеет `padding-top: var(--space-16)`.
- [ ] `.sidebar-toc` CSS правила таргетируют оба варианта: `ol, ul`.

---

## Related rules

- [`RULE-CSS-DESIGN.md`](RULE-CSS-DESIGN.md) — CSS delivery (no inline, no per-page duplicates).
- [`RULE-DESIGN-DIVERSITY.md`](RULE-DESIGN-DIVERSITY.md) — визуальное разнообразие vs template-feel.
- [`RULE-TITLE-META.md`](RULE-TITLE-META.md) — typography on OG/meta level.
- [`RULE-ACCESSIBILITY.md`](RULE-ACCESSIBILITY.md) — breakpoints + font scale совместимость с WCAG.
- [`RULE-NEVER-DO.md`](RULE-NEVER-DO.md) — site-wide NEVERs (включая CSS inline, partials drift).
