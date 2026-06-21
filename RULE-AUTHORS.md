# RULE: AUTHORS & REVIEW
# Универсальное правило: распределение byline'ов и reviewed-by, маппинг автор↔тема, schema attribution.
# Применять при создании любой контентной страницы, требующей EEAT.

> **Принцип:** автор и ревьюер — это тематические сигналы. Не ставим юриста по корпоративному праву подписывать пост про SEO. Topical authority строится через консистентность подписей.
>
> **Связанные правила:** [RULE-PERSONAS.md](RULE-PERSONAS.md) (база персон) · [RULE-EEAT.md](RULE-EEAT.md) (Expertise/Authority signals) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 3.5 EEAT closure) · [RULE-SEO.md](RULE-SEO.md) (Article schema) · [RULE-SUPERPOWERS.md §Track 4](RULE-SUPERPOWERS.md) (массовая генерация bio pages через `dispatching-parallel-agents`, template [`templates/author-bio-subagent-prompt.md`](templates/author-bio-subagent-prompt.md), батч 4–6 — для проектов с 10+ авторами)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Любая контентная страница с по-page byline (статья, гайд, pillar, service) | **ДА** |
| Privacy / Terms / Cookie / Sitemap / 404 | НЕТ |
| Homepage / Contact / About | байлайн не нужен; reviewed-by опционально для About |
| Страница автора `/about/experts/{slug}/` | self-attribution |

---

## АРТЕФАКТ: `AUTHORS-MAP.md`

Лежит в корне (или `context/AUTHORS-MAP.md`). Связь: тема ↔ author ↔ reviewer.

```markdown
# Authors map — {project}
**Updated:** YYYY-MM-DD · **Authors:** {N} · **Reviewers:** {M}

## Topic → Author → Reviewer matrix

| topic / cluster_id | primary_author_slug | reviewer_slug | rationale |
|---|---|---|---|
| [service-a] / C01 | [author-a-slug] | [author-b-slug] | [Author A] handles this topic; [Author B] is reviewer |
| [service-b] / C03 | [author-a-slug] | [author-c-slug] | overlap with [service-a] |
| [service-c] / C07 | [author-b-slug] | [author-a-slug] | [Author B] expertise in this area |
| ... |

## Coverage check

| author_slug | topics_assigned | byline_count_target | byline_count_current |
|---|---|---|---|
| [author-a-slug] | 4 | 8–12 articles | 0 |
| [author-b-slug] | 3 | 6–10 articles | 0 |

## Gaps
- {topic} — no qualified author yet. Action: {expand persona scope OR hire OR drop topic}
```

---

## ПРАВИЛА НАЗНАЧЕНИЯ AUTHOR

1. **Тематическое соответствие.** Автор должен иметь `knowsAbout` (см. [RULE-PERSONAS.md](RULE-PERSONAS.md)) пересекающийся с темой кластера. Без пересечения — назначение запрещено.
2. **Один автор — несколько тем (ОК).** Один топик — один primary author (для консистентности).
3. **Не назначаем автора, который не существует в `PERSONAS.md` с полным блоком.**
4. **Балансировка:** избегаем 80% byline'ов на одном авторе (выглядит как «person of one»). Если у проекта 3 персоны — целевое распределение 40/35/25 или равнее.
5. **Ротация по обновлениям:** при существенном refresh страницы (>30% контента) byline можно сменить, **reviewed-by сменить нельзя без письменной причины** в `AUTHORS-MAP.md`.

---

## ПРАВИЛА НАЗНАЧЕНИЯ REVIEWER

1. **Reviewer ≠ author.** Один человек на одной странице двумя ролями — запрещено.
2. **Reviewer старше или эквивалентен** по seniority (если roles в `PERSONAS.md` различаются: partner > senior > associate).
3. **Reviewer тоже тематически релевантен** — не «галочка», а смысловая проверка.
4. **Один reviewer на статью.** Не цепочка из 3.

---

## ON-PAGE BLOCKS

### Byline (наверху статьи, под H1)

```html
<div class="byline">
  <a href="/about/experts/[author-slug]/" rel="author">
    <img src="/images/personas/[author-slug].jpg" alt="[Author Name]" width="48" height="48">
    <span class="byline-name">[Author Name]</span>
    <span class="byline-role">[Role], [Office]</span>
  </a>
  <span class="byline-date">Published 2026-04-18 · Updated 2026-05-01</span>
  <span class="byline-reviewed">Reviewed by
    <a href="/about/experts/[reviewer-slug]/">[Reviewer Name]</a>
  </span>
</div>
```

**Обязательные элементы byline:**
- Имя автора (linked to `/about/experts/{slug}/`)
- Роль + офис (короткое)
- Дата публикации + дата обновления (если != published)
- Reviewed by + имя ревьюера (linked)

**Запрещено:** только имя без роли; «Admin», «Editor», «Team»; даты только годом.

### Reviewed-by блок (внизу статьи, перед FAQ)

```html
<aside class="reviewed-by">
  <h3>Editorial review</h3>
  <p>This article was reviewed by <a href="/about/experts/[reviewer-slug]/">[Reviewer Name]</a>,
  [Role] at [Company], on YYYY-MM-DD.
  [Reviewer Name] leads [topic] engagements with focus on [sub-topic].</p>
</aside>
```

---

## SCHEMA.ORG ATTRIBUTION

В `Article` / `BlogPosting` / `Service`-schema на странице:

```json
{
  "@type": "Article",
  "headline": "...",
  "datePublished": "2026-04-18",
  "dateModified": "2026-05-01",
  "author": {
    "@id": "https://{domain}/about/experts/[author-slug]/#person"
  },
  "reviewedBy": {
    "@id": "https://{domain}/about/experts/[reviewer-slug]/#person"
  },
  "publisher": {
    "@id": "https://{domain}/#organization"
  }
}
```

**Person'ы должны существовать как отдельные `Person` schema на их `/about/experts/{slug}/` страницах** — мы только ссылаемся через `@id`.

Подробнее по schema-выбору — [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md).

---

## ОБНОВЛЕНИЯ И ВЕРСИОНИРОВАНИЕ

| Действие на странице | dateModified | Сменить author? | Сменить reviewer? |
|---|---|---|---|
| Опечатка / typo fix | НЕТ (минорная) | НЕТ | НЕТ |
| Обновление цифр / законов | ДА | НЕТ | reviewer ре-аппрувит, дата ревью обновляется |
| Refresh > 30% контента | ДА | возможно (новая релевантная персона) | ДА (новая ре-проверка) |
| Полный rewrite | ДА | новый author при необходимости | новый reviewer |

При обновлении: блок byline в HTML отражает новые даты и при необходимости новых людей. Schema поля `dateModified` и `reviewedBy.date` (если используем `Review` extension) обновляются синхронно.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Каждая контентная страница имеет byline + reviewed-by.** Без этих блоков — деплой блокируется.
2. **Author и reviewer обязаны быть в `PERSONAS.md`** с полным блоком. Не «invented for this article».
3. **Author ≠ reviewer на одной странице.**
4. **Тематическое соответствие проверяется.** Юрист по корпоративному праву не подписывает статью про SEO.
5. **Балансировка byline'ов** — следим, чтобы не было автора с 80%+ долей.
6. **Schema author/reviewedBy через `@id`** на отдельные Person URL, не inline-объект.
7. **dateModified обновляется при каждом обновлении контента** — НЕ ставим «свежую дату» без реальных правок (Google это палит при сравнении версий).

---

## ЧТО ЗАПРЕЩЕНО

- Publish без byline на контентной странице.
- Указывать «Admin», «Editorial Team», «Author» (generic) вместо имени.
- Один и тот же человек как author и reviewer одной страницы.
- Использовать ФИО, отсутствующее в `PERSONAS.md`.
- Менять `dateModified` без реальных правок («date freshness gaming»).
- Назначать автора без `knowsAbout` пересечения с темой.
- Скрывать byline через display:none в CSS (Google видит DOM).

---

## АНТИПАТТЕРНЫ

1. **«Generic editorial team»** — нулевой EEAT-вес.
2. **Один автор на 100% сайта** — выглядит как single-blog, не как team.
3. **Byline только в schema, не в HTML** — Google использует оба, но visible byline = trust signal для пользователя.
4. **Reviewed-by без даты** — не воспринимается как аудит.
5. **Автор без своей `/about/experts/{slug}/` страницы** — нет landing для author entity.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-PERSONAS.md](RULE-PERSONAS.md) | Источник персон. Author/reviewer берутся только оттуда. |
| [RULE-EEAT.md](RULE-EEAT.md) | Author = Expertise; Reviewer = Authority/Trust signal. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 3.5 (EEAT closure) включает назначение author/reviewer ДО написания текста. |
| [RULE-SEO.md](RULE-SEO.md) / [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | Article schema author/reviewedBy attribution. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy QA: byline + reviewed-by HTML + schema присутствуют. |

---

*Этот файл — обязательный элемент. Per-project `AUTHORS-MAP.md` создаётся по этому правилу.*
