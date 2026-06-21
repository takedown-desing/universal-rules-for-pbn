# Фаза 13 — T.E.E.A. scoring (drmax) — только профиль `deep`

**Цель**: оценить сайт по модели **T.E.E.A.** (Trust & Technical · Experience · Expertise · Authoritativeness)
из методологии drmax-2026. Только то, что проверяемо из HTML/curl — без выдумывания.

**Источник методологии**: `seo_audit_checklist_drmax_2026.md` в корне universal-rules-pbn (локальный, в `.gitignore`).
Если файла нет — выполнить по чек-листу ниже.

## Вход

Снапшот (фаза 1) + распарсенные `parsed/05..08` (meta, headings, content, schema).

## Что проверять (из доступного HTML/curl)

### T — Trust & Technical
- HTTPS + валидный редирект http→https (фаза 9), HSTS.
- Trust-страницы существуют и доступны: Privacy, Terms, Imprint/Impressum, Contact (curl 200).
- Видимый legal entity + NAP в footer (грэп по главной/contact).
- `last-updated` / даты на контентных страницах.

### E¹ — Experience
- Признаки реального опыта: «from our practice», кейсы, авторские блоки, фото команды (наличие, не качество).
- Author byline + reviewed-by на YMYL-страницах (из parsed meta/schema Person).

### E² — Expertise
- `Person` schema с `knowsAbout`/должностью; author → @id связан с Article.
- Глубина контента (word count из parsed/07) против тонких страниц.

### A — Authoritativeness
- Outbound-ссылки на авторитетные источники (Tier-1): количество, `rel`, deep-link (из parsed/07 links).
- `Organization` schema с sameAs (соцпрофили), согласованность бренда.

## Чего НЕ делать (constraints.md)

- НЕ оценивать backlinks/DR/DA/трафик — данных нет, помечать «не проверено: нужен Ahrefs/GSC».
- НЕ выдумывать баллы — каждый сигнал «найдено/отсутствует/не проверено» с источником.

## Выход

`parsed/13-teea.json`: по каждому из T/E¹/E²/A — список найденных/отсутствующих сигналов с источником
(URL/строка). В отчёт — секция «T.E.E.A.» с приоритетами P1/P2/P3.
