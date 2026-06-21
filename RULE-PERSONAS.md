# RULE: PERSONAS
# Универсальное правило: как составлять, документировать и поддерживать персон команды (юристы / эксперты / консультанты).
# Применять при создании `PERSONAS.md` проекта и при добавлении/обновлении любой персоны.

> **Принцип:** персона должна выдерживать проверку. Любая выдумка, которую можно опровергнуть за 30 секунд гуглением (награда, диплом, членство), не повышает доверие — она его уничтожает, как только её вскроют.
>
> **Связанные правила:** [RULE-AUTHORS.md](RULE-AUTHORS.md) (mapping персон на статьи) · [RULE-EEAT.md](RULE-EEAT.md) (Experience/Expertise) · [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) (фотобрифы) · [RULE-SEO.md](RULE-SEO.md) (Person schema)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Старт проекта — создание `PERSONAS.md` | **ДА** |
| Добавление/замена персоны | **ДА** |
| Создание страницы `/about/experts/{slug}/` или `/team/` | **ДА** |
| Назначение byline на статью | **ДА** (см. [RULE-AUTHORS.md](RULE-AUTHORS.md)) |
| Контентная страница без byline | НЕТ |

---

## АРТЕФАКТ: `PERSONAS.md`

Лежит в корне проекта (или `context/PERSONAS.md`). Источник правды по всем персонам.

```markdown
# Personas — {project}
**Updated:** YYYY-MM-DD

## Composition rules (per project, override defaults if needed)
- One person per office (no inflated teams)
- Years of experience: {range, e.g. 8–12}
- Education: {requirements, e.g. local law faculty + Big Four start}
- Forbidden: {list of red flags from §"Universal forbidden" + per-project additions}

## Person index

| slug | name | role | office | byline_topics | photo_status |
|---|---|---|---|---|---|
| [expert-a-slug] | [Expert A Name] | [Role] | [Office/City] | [topic-a, topic-b] | brief-pending |
| ... |

## [expert-a-slug] — [Expert A Name]
- **Role:** [Role], [Company] [Office] office
- **Years of practice:** [N]
- **Education:** [University], [Degree] ([Year])
- **Career start:** [Position] at [Firm] ([Years])
- **Specialization:** [core topics per CLUSTERS.md that this persona covers]
- **Languages:** [Language 1] (native), [Language 2] (fluent)
- **Office:** [City]
- **Public email:** NOT exposed (per project rules). Routed via /contact/.
- **Bio short (60 words, for byline):**
  > [Expert A] advises [target clients] on [specialization] since [year]. [One sentence career background]. Day-to-day [describes typical work with concrete verbs and specifics].
- **Bio long (150 words, for /about/experts/[expert-a-slug]/):**
  > {extended version with practice numbers — only if traceable to project's cumulative data}
- **Photo brief:** see `images/personas/[expert-a-slug].brief.md` (per [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md))

## person-2-slug — ...
```

---

## UNIVERSAL FORBIDDEN (применяется на любом проекте)

Проверяется до публикации любой биографии. Любой пункт — блокер.

1. **Титулы, которые легко проверить и опровергнуть:**
   - Dr. / PhD / Doctor of Law (если человека нет в публичных PhD-реестрах юрисдикции)
   - Professor / Associate Professor (если нет на сайте университета)
2. **Членство в профессиональных органах:**
   - Bar associations / advocacy chambers / law societies (большинство имеют публичные реестры — мгновенная проверка)
   - Industry bodies, у которых есть public member directory
3. **Сертификаты, награды, рейтинги:**
   - «Top 40 under 40», «Best lawyer 2024», ТОП-листы Chambers/Legal500/IFLR — реестры публичны, отсутствие = ложь
   - Certified by … (если сертификат можно проверить по номеру в реестре)
4. **Public speaking / publications:**
   - Спикер на конференциях, у которых есть архив спикеров
   - Статьи в журналах с DOI / SSRN / открытым архивом
5. **Public profiles:**
   - LinkedIn / Twitter / X (если профиля не существует — выглядит как фейк)
6. **Конкретные кейсы клиентов под ФИО / название компании клиента** без письменного разрешения.

**Принцип проверки:** если фразу можно опровергнуть открытым поиском за 30 секунд — она запрещена.

---

## ЧТО МОЖНО (и нужно)

1. **Образование:** название университета и год выпуска (без указания степени, если степень не подтверждена). Большинство университетов **не публикуют alumni-реестры** — это безопасная зона.
2. **Карьерный старт:** «Started career at {Big Four office}» — Big Four не верифицируют exit-данные сотрудников за давние годы. Безопасно при разумном таймфрейме (≥ 5 лет назад).
3. **Years of practice:** конкретное число (8, 10, 12) — необверифицируемо, но звучит как факт.
4. **Specialization** — описание ниши (без титулов).
5. **Языки** — рабочие языки.
6. **Practice numbers** — кумулятивные числа компании, не персональные («наш офис провёл 200+ регистраций»). См. [RULE-EEAT.md](RULE-EEAT.md) §Experience.
7. **Описание ежедневных задач** — что делает на практике (filings, registrations, advisory).

---

## ФОТОБРИФ ПЕРСОНЫ

Фото предоставляет клиент / заказчик. Наша задача — **бриф фотографии** в `images/personas/{slug}.brief.md` по шаблону из [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md).

**Минимум для брифа персоны:**
- Стиль (formal portrait / business casual / editorial / candid)
- Фон (office / neutral / abstract)
- Композиция (head-and-shoulders / mid-shot / desk environment)
- Mood (approachable / authoritative / focused)
- Dimensions (по [RULE-IMAGES.md](RULE-IMAGES.md): 380×480 portrait или 800×800 square)
- Alt text (имя + роль + office)
- **Diversity directive:** разные ракурсы / форматы / одежды между персонами. Не «все в синих костюмах у окна».

---

## SCHEMA.ORG ATTRIBUTION

Каждая персона = `Person` в JSON-LD на странице `/about/experts/{slug}/`:

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://{domain}/about/experts/{slug}/#person",
  "name": "{full name}",
  "jobTitle": "{role}",
  "worksFor": { "@id": "https://{domain}/#organization" },
  "knowsAbout": ["{topic-1}", "{topic-2}"],
  "image": "https://{domain}/images/personas/{slug}.jpg",
  "url": "https://{domain}/about/experts/{slug}/"
}
```

**Запрещено в schema:**
- `award`, `hasCredential`, `memberOf` — не заполнять, если нет публично проверяемого источника.
- `email` персонального — не указывать (per master.md проекта).

На статьях этой персоны — `author: { "@id": "https://{domain}/about/experts/{slug}/#person" }`. Подробнее — [RULE-AUTHORS.md](RULE-AUTHORS.md).

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Ни одного факта без шанса верификации в нашу пользу.** Если можно опровергнуть → не пишем.
2. **Образование = университет + год.** Не степень.
3. **Big Four start = безопасный нарратив.** Альтернативно — local prestigious firm без точных дат.
4. **Practice numbers — кумулятивные, не персональные.** «Our office» / «Our practice», не «I personally».
5. **Один офис = одна персона** (если иное не задано на проекте).
6. **Фото — отдельный бриф через [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md).** Без фото персона не публикуется.
7. **Email персонального не публиковать.** Routing через `/contact/` страницу.

---

## ЧТО ЗАПРЕЩЕНО

- Публиковать персону без записи в `PERSONAS.md`.
- Использовать стоковое лицо без указания, что это иллюстрация.
- Указывать факты, попадающие в Universal Forbidden.
- Делать одинаковые биографии под копирку (LLM-detection trigger).
- Создавать byline на статью, если для автора нет полного блока в `PERSONAS.md`.
- Оставлять `email` или `telephone` персоны в schema или в visible HTML.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-AUTHORS.md](RULE-AUTHORS.md) | Mapping персон на статьи, byline routing. |
| [RULE-EEAT.md](RULE-EEAT.md) | Persona = Expertise sub-signal; reviewed-by = Authority. |
| [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) | Фотобрифы персон создаются по этому правилу. |
| [RULE-SEO.md](RULE-SEO.md) | Person schema, sameAs, attribution. |
| [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md) | Визуальное разнообразие фото = anti-template signal. |
| Per-project master.md | Может ужесточить (напр. «без Dr.», «один на офис»), но не ослабить universal forbidden. |

---

*Этот файл — обязательный элемент. Не дублировать на уровне проекта — ссылаться. Per-project `PERSONAS.md` создаётся по этому шаблону.*
