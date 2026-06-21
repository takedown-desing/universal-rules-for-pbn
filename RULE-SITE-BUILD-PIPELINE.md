# RULE-SITE-BUILD-PIPELINE — Полный пайплайн создания сайта с нуля

Мастер-правило для построения нового сайта через Claude Code.
Оркестрирует остальные правила и задаёт порядок этапов.

---

## Общая схема (11 этапов)

```
1. Бриф          → 2. Референсы (cloner) → 3. Выбор стека
     ↓                                            ↓
4. Дизайн-токены  → 5. Архитектура (Opus)  → 6. Реализация (Haiku/Sonnet)
                                                    ↓
                    11. Деплой ← 10. Smoke ← 9. QA ← 8. Адаптив ← 7. Сборка
```

---

## Исполняемая форма — цепочка скиллов (2026-06)

Этапы этого правила исполняются цепочкой этапных скиллов (вместо упразднённого монолита `build-site`):

| Этапы правила | Скилл |
|---|---|
| ФАЗА −1: сбор/чистка/кластеризация запросов | `/collect-queries` |
| ФАЗА −1: таксономия + дерево + URL + перелинковка + master.md | `/plan-site` |
| (per-page: исследование → бриф → структура → текст) | `/page-research` → `/page-brief` → `/page-structure` → `/page-content` |
| ЭТАП 1–4: бриф дизайна, референсы, стек, токены | `/design-site` (фаза 1, СТОП после DESIGN.md) |
| ЭТАП 5–9.5: архитектура, вёрстка, адаптив, QA-loop | `/design-site` (фаза 2, автономно) |
| ЭТАП 10–11: smoke + деплой-инфраструктура | `/launch-site` → `/deploy` |
| Аудит и post-launch доводка | `/seo-audit` → `/finalize-site` |

Прогресс — таблица `master.md §Pages pipeline`, статусы `queries → researched → brief → structure → content → built → live`.

---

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

## ЭТАП 0 — Распределение моделей (экономия токенов)

Правило: планировать дорогой моделью, исполнять дешёвой.
Перед каждой фазой выставить нужную модель. `/clear` между крупными фазами.

| Задача | Модель | Команда |
|--------|--------|---------|
| Бриф, декомпозиция, архитектура, выбор стека | claude-opus-4-7 | `/model opus` |
| Сложная логика, анимации, кастомные компоненты | claude-sonnet-4-6 | `/model sonnet` |
| Шаблонная вёрстка, повтор компонентов, простые правки | claude-haiku-4-5 | `/model haiku` |
| Финальный QA-ревью, итоговый отчёт | claude-sonnet-4-6 | `/model sonnet` |

**Рабочий цикл:**
1. `/model opus` → Plan mode → получить декомпозицию
2. Принять план → `/clear`
3. `/model haiku` → выполнять шаблонные блоки
4. Сложный блок → переключить на `/model sonnet`, после — обратно
5. Финал → `/model sonnet` → QA-ревью

**Запрет:** не держать Opus для всей сессии. Не давать дешёвой модели весь репозиторий — только нужные файлы текущей задачи.

---

## ЭТАП 1 — Бриф (обязательные поля)

Собирать ДО первой строки кода. Не пропускать, если хоть одно поле неизвестно.

| Поле | Описание |
|------|----------|
| Тип сайта | лендинг / многостраничный / каталог / e-com / промо / портфолио / документация |
| Страна / язык / ЦА | кто пользователь, где находится |
| Тема | что продаём / о чём сайт — должно считываться за 3 секунды |
| Интерактивность | статика / лёгкая анимация / GSAP / 3D / слайдеры / параллакс |
| Объём страниц | список страниц + приоритеты |
| Референсы | ссылки на сайты-референсы (прогонять через ai-website-cloner) |
| Хостинг | Cloudflare Pages / Vercel / другое + домен |
| Интеграции | формы / аналитика / CMS / мультиязычность |
| Бюджет токенов | ограничение по контексту / срок |

---

## ЭТАП 2 — Референсы через ai-website-cloner

Правило: на любой запрос «сделай как у X» — **сначала** cloner. Без референса дизайн-решения принимать нельзя.

**Процесс:**
1. Прогнать 2–3 референс-сайта через `/clone-website` ([RULE-WEBSITE-CLONER](RULE-WEBSITE-CLONER.md))
2. Сохранять выгрузку в `references/<domain>/` (HTML, скриншоты, ассеты)
3. В системный промт Claude Code класть только **выжимку**: структура секций, палитра, типографика, spacing-паттерны — не сырой HTML
4. Запрет: копировать тексты и изображения 1-в-1. Только визуальный язык и структура
5. Минимум 2–3 разных источника на проект — не слепой клон одного сайта
6. Synthesis записать в `DESIGN.md` проекта — это источник истины для всех компонентов

**Связь:** → [RULE-WEBSITE-CLONER](RULE-WEBSITE-CLONER.md) · [RULE-DESIGN-MD](RULE-DESIGN-MD.md) · [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md)

---

## ЭТАП 3 — Выбор стека

Claude **обязан** предложить 2–3 варианта стека под бриф и обосновать выбор. Молча брать «то что умеет» — запрещено.

| Тип задачи | Стек | Когда выбирать |
|------------|------|----------------|
| Простой статичный лендинг | HTML + CSS + vanilla JS | 1–3 страницы, нет состояний |
| Лендинг с лёгкой анимацией | HTML + CSS + GSAP или Motion One | scroll-triggered анимации, нет SPA |
| Многостраничный статичный сайт | Astro | 5+ страниц, SEO критичен, нет тяжёлого JS |
| Сложная анимация, скролл, параллакс | Astro + GSAP + Lenis | immersive сайты, smooth scroll |
| 3D / WebGL | Three.js или React Three Fiber | продуктовые промо, арт-сайты |
| Слайдеры / карусели | + Swiper.js (добавить к любому стеку) | галереи, каталог |
| Интерактив, состояния, формы | React + Vite или Next.js | SPA, личный кабинет |
| E-com / каталог | Next.js + headless CMS (Sanity / Strapi) | фильтрация, корзина, CMS |
| Быстрый сайт-визитка | HTML + Tailwind (CDN) | 1 страница, срочно |

**Правило:** стек фиксируется в `CLAUDE.md` проекта и не меняется без явного решения.

---

## ЭТАП 4 — Дизайн на отдельной платформе

Правило: дизайн не рисуется прямо в коде. Сначала макет, потом токены, потом вёрстка.

**Платформы:**
- Figma / Penpot — полноценный макет
- v0.dev — генерация UI-концепта
- Lovable — быстрый прототип
- Framer — если потом всё равно экспорт

**Что должно выйти из этапа:**
- `DESIGN.md` проекта — дизайн-токены (цвета, шрифты, отступы, радиусы, тени, breakpoints)
- Экспорт токенов в `tokens.css` / CSS-переменные (источник правды для всего кода)
- Компонентная схема: список секций, их порядок на каждой странице

**Правило уникальности + узнаваемость за 3 секунды:**
- Палитра привязана к стране/индустрии/бренду (медицина ≠ люкс ≠ IT стартап)
- Hero обязан содержать: что это, для кого, где (страна/город), CTA
- Закрой логотип — тема всё равно считывается? Если нет — переделать
- Запрет: одинаковые шаблонные хедеры, generic gradient hero, безликий дизайн
- Каждый сайт визуально отличен от остальных проектов студии

**Связь:** → [RULE-DESIGN-MD](RULE-DESIGN-MD.md) · [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) · [RULE-THEMATIC-DESIGN](RULE-THEMATIC-DESIGN.md)

---

## ЭТАП 5 — Архитектурное планирование (Opus, Plan mode)

```
/model opus
→ EnterPlanMode: описать полную декомпозицию
→ Утвердить план
→ /clear
→ /model haiku (или sonnet для сложных блоков)
```

**Что должен произвести план:**
- Файловая структура: `pages/`, `components/`, `styles/`, `assets/`, `references/`
- Список компонентов с приоритетами (один компонент = один файл)
- Порядок реализации: shared-компоненты первыми (header, footer, nav)
- Какие блоки шаблонные (→ Haiku), какие требуют логики (→ Sonnet)
- `CLAUDE.md` проекта: стек, токены, правила вёрстки, модели

**Связь:** → [RULE-PROJECT-INIT](RULE-PROJECT-INIT.md) · [RULE-CLAUDE-MD](RULE-CLAUDE-MD.md) · [RULE-URL-STRUCTURE](RULE-URL-STRUCTURE.md)

---

## ЭТАП 6 — Реализация компонентов

- Shared-компоненты (header, footer, nav) — реализовать первыми
- Один файл на компонент, без дублирования HTML
- Перед каждым крупным блоком: только нужные файлы в контекст (`/add`)
- Diff-проверка в чате перед каждым коммитом
- После сложного блока: `/clear` и начать следующий с чистым контекстом

**Связь:** → [RULE-HTML-STRUCTURE](RULE-HTML-STRUCTURE.md) · [RULE-PARTIALS](RULE-PARTIALS.md) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md)

---

## ЭТАП 7 — Кросс-страничная сборка и унификация

**Проверить перед переходом к адаптиву:**

- [ ] Header и footer из одного компонента/partial на всех страницах (нет дублирования HTML)
- [ ] Активный пункт меню подсвечен на текущей странице
- [ ] Логотип, цвета, шрифты, кнопки идентичны на всех страницах
- [ ] Все ссылки навигации и футера ведут на существующие страницы (нет 404)
- [ ] Глобальные стили в одном CSS, не разбросаны по страницам
- [ ] Токены из `tokens.css` (или `globals.css`) используются везде, нет хардкода

**Связь:** → [RULE-PARTIALS](RULE-PARTIALS.md) · [RULE-INTERNAL-LINKING](RULE-INTERNAL-LINKING.md)

---

## ЭТАП 8 — Адаптивная вёрстка

Проверочные точки: **320 / 375 / 414 / 768 / 1024 / 1280 / 1440 / 1920px**

### Критические запреты (NEVER)

- **Never** оставлять `width: Npx` на блоках контента — только `max-width` + `%` / `rem` / `clamp()`
- **Never** допускать горизонтальный скролл на мобиле
- **Never** допускать «дырку» справа от контента на мобиле — весь контент на всю ширину контентной зоны
- **Never** забывать `<meta name="viewport" content="width=device-width, initial-scale=1">`
- **Never** делать `padding`/`margin` одинаковыми на desktop и mobile — использовать `clamp()` или media queries
- **Never** оставлять основной текст < 16px на мобиле (iOS зумит формы)
- **Never** делать touch-цели < 44×44px

### Чек-лист адаптива

- [ ] Нет горизонтального скролла ни на одной точке
- [ ] Контент растянут на полную ширину контентной зоны на мобиле (нет лишних отступов справа)
- [ ] `<meta name="viewport">` есть
- [ ] Нет `width: Npx` на блоках, ломающих мобилку
- [ ] `img { max-width: 100%; height: auto; }` или `object-fit`
- [ ] Таблицы обёрнуты в scroll-контейнер
- [ ] Touch-цели ≥ 44×44px
- [ ] Шрифт основного текста на мобиле ≥ 16px
- [ ] Отступы масштабируются (`clamp()` или breakpoints)
- [ ] Hero не «обрезается» на экранах 667px высоты
- [ ] Слайдеры работают свайпом на тач-устройствах

**Связь:** → [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-LAYOUT-DISCIPLINE](RULE-LAYOUT-DISCIPLINE.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md)

---

## ЭТАП 9 — QA-чек-лист

### Семантика и SEO (каждая страница)

- [ ] Один `<h1>`, иерархия h2/h3 без пропусков
- [ ] `<title>` и `<meta description>` уникальны на каждой странице (50–60ch / 140–160ch)
- [ ] Open Graph: `og:title`, `og:description`, `og:image` (1200×630), `og:url`
- [ ] Canonical URL
- [ ] Favicon (включая 180×180 для iOS)
- [ ] `lang` атрибут на `<html>`
- [ ] `robots.txt` и `sitemap.xml`
- [ ] `alt` у всех изображений
- [ ] Schema.org там где уместно (Organization, LocalBusiness, Product, FAQ)

### Производительность

- [ ] Картинки в WebP/AVIF, `loading="lazy"` для всего ниже первого экрана
- [ ] Шрифты: `font-display: swap`, `<link rel="preload">` для основного
- [ ] CSS/JS минифицированы в продакшн-билде
- [ ] Нет блокирующего `<script>` в `<head>` без `defer`/`async`
- [ ] Цель Lighthouse Performance ≥ 90 на мобильном

### Доступность

- [ ] Контраст текста ≥ 4.5:1
- [ ] Все интерактивные элементы доступны с клавиатуры, есть `:focus-visible`
- [ ] `<label>` связан с `<input>` (через `for`/`id` или вложение)
- [ ] ARIA только там где нужно (не «для красоты»)

### Функциональность

- [ ] Все формы отправляются и валидируются на клиенте
- [ ] 404-страница оформлена в стиле сайта
- [ ] Нет битых ссылок и пустых `href="#"` (кроме намеренных)
- [ ] Анимации не ломают производительность на throttled CPU
- [ ] Слайдеры работают свайпом на тач

**Связь:** → [SEO-CHECKLIST](SEO-CHECKLIST.md) · [RULE-SEO](RULE-SEO.md) · [RULE-HTML-STRUCTURE](RULE-HTML-STRUCTURE.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md) · [promts/layout-audit-agent-prompt.md](promts/layout-audit-agent-prompt.md)

---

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

## ЭТАП 10 — Smoke-тесты в браузере

После сборки — обязательно, до деплоя.

**Минимум вручную:** открыть сайт на viewport 1440 / 768 / 375, пройти по каждой странице, сверить с QA-чек-листом.

**Автоматизация через `npm run qa`:**
```bash
# Добавить в package.json:
"qa": "npm run build && npx playwright screenshots && npx @lhci/cli autorun && npx linkinator ./dist --recurse"
```

- Lighthouse CI: Performance, SEO, Accessibility
- Playwright: скриншоты desktop / tablet / mobile
- Linkinator: битые ссылки

Ошибки записываются в `qa-report.md`. По нему — итерация фиксов на дешёвой модели (`/model haiku`).

**Связь:** → [RULE-REDIRECT-TESTING](RULE-REDIRECT-TESTING.md) · [promts/layout-audit-agent-prompt.md](promts/layout-audit-agent-prompt.md)

---

## ЭТАП 11 — Деплой

```bash
npm run build   # проверить dist/
wrangler deploy # или gh push → CF Pages action
```

**Связь:** → [RULE-DEPLOYMENT](RULE-DEPLOYMENT.md) · [NEW-SITE-CHECKLIST](NEW-SITE-CHECKLIST.md) · [CHECKLIST-LAUNCH](CHECKLIST-LAUNCH.md)

---

## Гигиена Claude Code (всегда)

- `CLAUDE.md` в корне проекта: стек, токены, правила вёрстки, модель по дефолту
- `/clear` между крупными фазами — не тащить мусор
- Plan mode на Opus → Execute на Haiku
- Структура папок: `pages/`, `components/`, `styles/`, `assets/`, `references/`
- Один компонент = один файл
- Diff-проверка в чате перед каждым коммитом, не сразу push
- В контекст — только файлы текущей задачи

---

## NEVER DO

1. **Never** начинать писать код без заполненного брифа (хотя бы критический минимум: цель, тип, стек)
2. **Never** делать дизайн прямо в коде без предварительного макета/токенов
3. **Never** брать первый попавшийся стек без предложения альтернатив
4. **Never** клонировать один референс 1-в-1 — только структура и визуальный язык
5. **Never** дублировать header/footer HTML по страницам
6. **Never** оставлять `width: Npx` на контентных блоках — ломает мобилку
7. **Never** деплоить без прохождения QA-чек-листа (этап 9) и smoke-тестов (этап 10)
8. **Never** использовать Opus для шаблонной вёрстки — это расточительство токенов
9. **Never** давать дешёвой модели весь репозиторий — только нужные файлы

---

## Связанные правила (полный список)

| Этап | Правила |
|------|---------|
| Референсы | [RULE-WEBSITE-CLONER](RULE-WEBSITE-CLONER.md) |
| Дизайн | [RULE-DESIGN-MD](RULE-DESIGN-MD.md) · [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) · [RULE-THEMATIC-DESIGN](RULE-THEMATIC-DESIGN.md) |
| Инициализация | [RULE-PROJECT-INIT](RULE-PROJECT-INIT.md) · [RULE-CLAUDE-MD](RULE-CLAUDE-MD.md) · [RULE-URL-STRUCTURE](RULE-URL-STRUCTURE.md) |
| Вёрстка | [RULE-HTML-STRUCTURE](RULE-HTML-STRUCTURE.md) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-PARTIALS](RULE-PARTIALS.md) · [RULE-JAVASCRIPT](RULE-JAVASCRIPT.md) · [RULE-LAYOUT-DISCIPLINE](RULE-LAYOUT-DISCIPLINE.md) |
| Адаптив | [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-ACCESSIBILITY](RULE-ACCESSIBILITY.md) |
| SEO | [RULE-SEO](RULE-SEO.md) · [SEO-CHECKLIST](SEO-CHECKLIST.md) · [RULE-SCHEMA-DECISION](RULE-SCHEMA-DECISION.md) · [RULE-TITLE-META](RULE-TITLE-META.md) |
| Аудиты | [promts/layout-audit-agent-prompt.md](promts/layout-audit-agent-prompt.md) · [promts/prompt-02-semantic-html-audit.md](promts/prompt-02-semantic-html-audit.md) |
| Деплой | [RULE-DEPLOYMENT](RULE-DEPLOYMENT.md) · [NEW-SITE-CHECKLIST](NEW-SITE-CHECKLIST.md) · [CHECKLIST-LAUNCH](CHECKLIST-LAUNCH.md) · [RULE-AUTOMATION](RULE-AUTOMATION.md) |
| Стеки | [RULE-ADVANCED-STACKS](RULE-ADVANCED-STACKS.md) |
