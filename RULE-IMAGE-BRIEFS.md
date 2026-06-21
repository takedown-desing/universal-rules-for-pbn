# RULE: IMAGE BRIEFS
# Брифы изображений для того, что НЕ берётся с Pexels: персоны, кастомные иконки, editorial-иллюстрации.
# Применять при структурировании каждой страницы (Шаг 3.7 PIPELINE) и при создании персон.

> **Принцип (обновлён):** контентные **фото** AI **сам скачивает с Pexels** (hero + 2 inline/страница) — см. [RULE-IMAGES.md §Pexels](RULE-IMAGES.md). **Инфографика** делается в HTML/SVG — см. [RULE-INFOGRAPHICS.md](RULE-INFOGRAPHICS.md). Этот rule (брифы) остаётся для того, что Pexels не покрывает: **персоны** (генерируемый портрет), **кастомные иконки**, **editorial-иллюстрации**. Бриф = чёткое ТЗ на одну такую картинку.
>
> **Связанные правила:** [RULE-IMAGES.md](RULE-IMAGES.md) (Pexels-сорсинг + технические specs) · [RULE-INFOGRAPHICS.md](RULE-INFOGRAPHICS.md) (HTML/SVG-инфографика) · [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md) (вариативность визуала) · [RULE-PERSONAS.md](RULE-PERSONAS.md) (фотобрифы персон) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 3.7 images plan) · **[RULE-THEMATIC-DESIGN.md](RULE-THEMATIC-DESIGN.md)** — country-themed Pexels query pool (architecture / landscape / currency / document / cultural detail с избеганием стереотипов).

---

## РОЛИ

- **Фото (hero + 2 inline/страница):** AI **скачивает с Pexels** (тематично, по [RULE-IMAGES.md §Pexels](RULE-IMAGES.md)), переименовывает, оптимизирует, прописывает `<img>` тег с `alt`/`width`/`height`/`loading`/`decoding`.
- **Инфографика (2/страница):** AI **строит в HTML/SVG** ([RULE-INFOGRAPHICS.md](RULE-INFOGRAPHICS.md)).
- **Персоны:** портрет **генерируется** (consistent face, не реальное лицо) по брифу (этот rule) + [RULE-PERSONAS.md](RULE-PERSONAS.md). AI пишет фотобриф, изображение создаётся через генерацию.
- **Кастомные иконки / editorial-иллюстрации:** AI пишет бриф; собирает дизайнер/заказчик или генерация по согласованию.

**Для контентных фото AI больше не «ждёт картинку от клиента» — берёт с Pexels.** Брифы остаются для персон/иконок/иллюстраций, где Pexels не подходит.

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Структура любой страницы — план картинок | **ДА** |
| Создание/обновление персоны — фотобриф | **ДА** |
| Hero-изображение для landing | **ДА** |
| Inline-иллюстрации в статьях | **ДА** |
| Иконки в services-grid | **ДА** (если кастомные) |
| Логотипы (org / partners) | НЕТ — это вектор, отдельный процесс |

---

## АРТЕФАКТ: per-page image briefs

Лежит в `images/briefs/{page-slug}.md` либо как секция внутри `drafts/structure/{slug}.md`.

```markdown
# Image briefs — {page-slug}
**Created:** YYYY-MM-DD · **Page:** /{slug}/

## Image inventory

| id | role | path_target | dimensions | priority | status |
|---|---|---|---|---|---|
| IMG-01 | hero | /images/{slug}/hero.jpg | 1200×520 | P1 (blocker) | brief-pending |
| IMG-02 | inline-1 | /images/{slug}/process.jpg | 800×600 | P2 | brief-pending |
| IMG-03 | inline-2 | /images/{slug}/portrait-anna.jpg | 380×480 | P2 | brief-pending |
| IMG-04 | services-icon | /images/icons/{slug}.svg | 64×64 | P3 | brief-pending |

## IMG-01 — hero
- **Role:** hero (above-the-fold)
- **Subject:** {what is shown — concrete, e.g. "interior of a Swiss bank lobby with marble floor and brass details"}
- **Composition:** {framing — e.g. "wide horizontal shot, low-angle, ceiling visible, no people in foreground"}
- **Mood / atmosphere:** {e.g. "calm, institutional, slight warmth from afternoon light"}
- **Color palette:** {e.g. "neutral grey + warm beige, accent of dark blue"}
- **Lighting:** {e.g. "natural side light from large window, soft shadows"}
- **Style:** {photography | editorial illustration | flat illustration | 3D render}
- **What it MUST NOT contain:** {e.g. "no Swiss flag, no clichéd 'mountains+chocolate', no stock-photo handshake, no people in suits at desk"}
- **References (visual cues, not literal copies):** {URL of mood-reference if any, otherwise verbal description}
- **Dimensions:** 1200×520 (per [RULE-IMAGES.md](RULE-IMAGES.md) hero spec)
- **Format:** AVIF + WebP fallback (see RULE-IMAGES)
- **Loading:** eager (above-the-fold)
- **Alt text (final):** "Calm interior of a Zurich private bank lobby with marble floor and afternoon light"
- **Filename:** `hero-bank-lobby-zurich.jpg`
- **License / sourcing notes:** {client to source — own photo / commissioned / Unsplash-license / paid stock}

## IMG-02 — inline-1
...
```

---

## АНАТОМИЯ ХОРОШЕГО БРИФА

Шесть обязательных слотов:

1. **Subject (что показано)** — конкретный объект / сцена / персона. Не «бизнес-концепт», а «человек смотрит в монитор с графиком, рабочая обстановка».
2. **Composition (как кадрировано)** — wide / medium / close-up; angle (eye-level / low / high); orientation (landscape / portrait / square).
3. **Mood / atmosphere** — одно прилагательное-якорь («calm», «focused», «authoritative», «warm», «editorial»).
4. **Color palette** — 2–3 основных цвета в словах. Не hex (это работа дизайнера).
5. **Style modality** — photography / editorial illustration / flat illustration / 3D render / line drawing.
6. **NEGATIVE constraints** — что НЕ должно быть (анти-шаблоны, клише, защищённые сюжеты).

**Дополнительные слоты:**
- Lighting (для фото)
- Texture / material (для render)
- People presence (есть/нет/сколько)
- Era / period (если исторический контекст)

---

## БРИФЫ ДЛЯ ПЕРСОН

Особый кейс — персональный портрет. Доп. требования (сверх базового):

- **Wardrobe:** конкретное (e.g. «light blue shirt, no tie, navy blazer hung on chair behind»). Между персонами проекта — варьировать (см. [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md) и [RULE-PERSONAS.md §Photo brief](RULE-PERSONAS.md)).
- **Pose:** конкретное (e.g. «mid-shot, looking into lens, slight smile», «3/4 profile, looking off-camera, hands on desk»).
- **Setting:** office / studio / outdoor / abstract.
- **Background:** clean / shallow DoF / textured wall / window / bookshelf — варьировать между персонами.
- **Crop ready:** brief должен указать, что фото нужно в square (1:1) и portrait (4:5) crops.

**Diversity directive:** в проекте с N персонами — N разных вариаций по pose / wardrobe / setting / background. Не «все в синих костюмах у окна».

---

## БРИФЫ ДЛЯ ИКОНОК

Иконки services-grid / feature-list — кастомные, не из icon-pack.

- **Style:** outline / filled / two-tone / line-with-fill
- **Stroke weight:** 1.5px / 2px (consistent across set)
- **Grid:** 24px / 64px / 128px base
- **Concept:** короткая фраза («document with checkmark», «handshake with shield», «building with arrow up»)
- **Avoid:** очевидный clip-art, эмодзи-стиль, generic line-icon-set look

Все иконки в проекте — **один visual style**. Бриф иконки всегда отсылает к существующим иконкам проекта («match style of /images/icons/formation.svg»).

---

## БРИФЫ ДЛЯ ИЛЛЮСТРАЦИЙ (editorial)

Editorial illustration — отличающий проект элемент, обязательно по [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md).

- **Style modality:** flat / textured / collage / line / geometric
- **Color palette:** 3–5 цветов проекта (зафиксированы в DESIGN.md)
- **Conceptual hook:** что концепт визуализирует (не дублировать заголовок текстом — иллюстрация работает поверх)
- **Composition density:** sparse / medium / dense
- **Format:** SVG (vector) или PNG transparent (raster)

---

## ALT-TEXT GUIDELINES

Alt пишет AI на этапе брифа (не «то, что подскажет файл»):

- **Длина:** 8–15 слов.
- **Формат:** что изображено + контекст (без «image of», «photo of»).
- **Включить keyword только если естественно** (нельзя заталкивать). Если картинка не про тему страницы — alt описывает саму картинку.
- **Decorative-only картинки** — `alt=""` (пустая строка), не отсутствующий атрибут.
- **Персональные фото:** «{Name}, {role}» (e.g. «[Expert Name], [Role] at [Company Name] [City] office»).

**Запрещено:**
- Keyword-stuffing alt («Switzerland AG GmbH formation Zurich registration company»).
- Дублирование подписи (caption) в alt — alt и caption передают разное.
- «image1.jpg» / «picture» / «photo» — generic.

---

## NAMING & FILE STRUCTURE

```
images/
  {page-slug}/
    hero.jpg
    process-step-1.jpg
    portrait-anna.jpg
  personas/
    [expert-a-slug].jpg
    [expert-a-slug]-square.jpg
    [expert-b-slug].jpg
  icons/
    formation.svg
    accounting.svg
  briefs/
    {page-slug}.md
    personas/{slug}.md
```

**Filename rules:**
- kebab-case
- описательно (не `IMG_2034.jpg`)
- содержит cluster / page slug если уникально для страницы
- персоны — slug персоны
- расширение по фактическому формату (jpg / png / svg / webp / avif)

---

## ЖЁСТКИЕ ПРАВИЛА

1. **AI не генерирует картинки.** Только брифы.
2. **Каждая картинка = бриф ДО получения файла.** Не «потом подпишем что вышло».
3. **NEGATIVE constraints обязательны** — без них дизайнер сделает клише.
4. **Diversity между картинками одного проекта** — разные mood / composition / palette в рамках общего style.
5. **Alt-text — на этапе брифа**, не «потом по файлу».
6. **Filename = slug, не auto-name**.
7. **Каждая картинка — путь в инвентаре + статус** (brief-pending / sourced / live).

---

## ЧТО ЗАПРЕЩЕНО

- Использовать AI image generators (DALL-E / Midjourney / SD) без явного согласования с клиентом.
- Stock photo «handshake», «businessman pointing at chart», «globe in hands», «light bulb idea».
- Использовать одно и то же стоковое лицо как разных персон.
- Картинки без alt (или с alt-stuffing).
- Pull-quote от регулятора с фото регулятора без права использования.
- Mountains + Swiss flag + chocolate clichés (для Swiss-проектов).
- Фотографии команды конкурента под видом нашей.

---

## АНТИПАТТЕРНЫ

1. **«Подберу что-нибудь подходящее»** — без брифа дизайнер ставит generic stock.
2. **«Нейросеть уже сгенерировала»** — обходит ответственность за authentic visuals.
3. **Бриф = «hero image»** без 6 слотов — не бриф, а заголовок.
4. **Один и тот же hero stock** на 5 разных страницах.
5. **Все персоны в одинаковой позе на одинаковом фоне** — обнаруживается мгновенно.
6. **Alt = title страницы** — нулевая семантика.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-IMAGES.md](RULE-IMAGES.md) | Технические specs (формат, dimensions, lazy/eager, decoding) — после получения файла. |
| [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md) | Бриф соблюдает разнообразие визуала проекта. |
| [RULE-PERSONAS.md](RULE-PERSONAS.md) | Фотобрифы персон создаются по этому правилу + специфика разделов выше. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 3.7 — images plan = инвентарь + бриф каждого изображения. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy QA: каждое `<img>` имеет alt, не stock-cliché, файл существует. |

---

*Этот файл — обязательный. AI не пытается решать задачу заказчика по визуалу — пишет точное ТЗ.*
