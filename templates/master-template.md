# master.md — {PROJECT_NAME}

> Single source of truth for: client brief (kickoff), competitor URLs (design + SERP), and deployment credentials.
> Structure is fixed — `ai-website-cloner` (Gate 2.5) reads `## Competitors` automatically; do not rename sections.

---

## Client brief

- **Domain:**            {project-name}.com
- **Industry / niche:**  <financial services / legal / crypto / …>
- **Primary jurisdiction:** <CH / DE / SG / HK / UZ / …>
- **Audience:**          <одна строка описания>
- **Core offering:**     <что продаём / за что платят клиенты — одна строка>
- **Languages:**         <en / en+de / en+de+ru / …>
- **Brandbook provided:** <yes / no / partial>
- **Client design direction:** <короткое описание: «строгий финансовый» / «modern editorial» / «cards-heavy» / …>
- **Sister brands / brand silence rules:** <список доменов, которые запрещено упоминать — или «none»>
- **Commercial rules:** <no prices / no phone / single email / … — из NEW-SITE-CHECKLIST §4.1>

---

## Competitors

Fixed format — одна строка на URL, тег в квадратных скобках, опциональный комментарий после `—`.

Теги:
- `[design-reference]` — клиент указал этот сайт как design-референс. Читается cloner'ом на Gate 2.5.
- `[serp-competitor]` — реальный SERP-конкурент (по данным ранжирования). Анализируется в [RULE-COMPETITOR-ANALYSIS](~/seomachine/universal-rules-pbn/RULE-COMPETITOR-ANALYSIS.md) → `COMPETITORS.md`.
- Один URL может иметь оба тега (через запятую): `[design-reference, serp-competitor]`.

Минимум 2 hostname с `[design-reference]` для запуска cloner'а (по [RULE-DESIGN-DIVERSITY](~/seomachine/universal-rules-pbn/RULE-DESIGN-DIVERSITY.md)). На каждого `[design-reference]` конкурента — 3–5 ключевых URL (home + service + listing + contact + long-form). Если клиент дал только корневой — расширь до 5 URL здесь же (git commit `chore: expand competitor URLs for design reconnaissance`).

```
# Example — заполняется при kickoff по данным клиента

- https://competitor-one.com/ [design-reference] — client мнение: "like this hero + nav"
- https://competitor-one.com/services/ [design-reference]
- https://competitor-one.com/about/ [design-reference]
- https://competitor-one.com/blog/ [design-reference]
- https://competitor-one.com/contact/ [design-reference]

- https://competitor-two.com/ [design-reference, serp-competitor] — ranks #2 for primary kw
- https://competitor-two.com/pricing/ [design-reference]

- https://competitor-three.com/ [serp-competitor] — SERP only, не design reference
```

<!-- Если клиент не дал конкурентов — раскомментировать и удалить примеры выше:
none provided by client — cloner skipped, DESIGN.md строится от awesome-design-md/ inspiration only
-->

---

## Deployment

- **Cloudflare project-name:**  <project-name>
- **Cloudflare Account ID:**    <account-id из CF dashboard>
- **Cloudflare Zone ID:**       <zone-id после добавления домена>
- **Cloudflare API Token:**     <уникальный токен для этого проекта — не переиспользовать; формат `cfut_...` 44+ chars>
- **Pages.dev URL:**            <project-name>.pages.dev
- **Custom domain:**            <{project-name}.com — привязать после первого deploy>
- **GitHub owner:**             <user-or-org>
- **GitHub repo:**              github.com/<owner>/<repo-name>
- **GitHub branch:**            main
- **Deploy directory:**         output
- **Deploy command (manual):**

```bash
CLOUDFLARE_API_TOKEN=<token> \
CLOUDFLARE_ACCOUNT_ID=<account-id> \
npx wrangler pages deploy output \
  --project-name=<project-name> --branch=main
```

---

## Project status tracker (обновляется по ходу работ)

- [ ] CLAUDE.md создан с @imports canonical universal-rules-pbn
- [ ] master.md §Client Brief заполнен
- [ ] master.md §Competitors заполнена (или явный "none provided")
- [ ] master.md §Deployment заполнен (после создания CF project)
- [ ] Gate 0 Keyword clustering → `research/clusters/CLUSTERS.md`
- [ ] Gate 1 Research (DeerFlow Stage A) → `research/deep/{slug}.md` for N pages
- [ ] Gate 2 Briefs → `drafts/briefs/{slug}.md` for N pages
- [ ] Gate 2.5 Design reconnaissance → `drafts/design-harvest/` + `DESIGN.md`
- [ ] Gate 3 Structures (Stage B parallel) → `research/structures/{slug}.md` for N pages
- [ ] Gate 4 Content/HTML (Stage C parallel) → `output/` deployed
- [ ] Post-deploy smoke test + MASTER status tracker updated

---

*This master.md is generated from `universal-rules-pbn/templates/master-template.md` during project bootstrap. Fill the Client Brief + Competitors at kickoff; fill Deployment after creating the CF Pages project per NEW-SITE-CHECKLIST §1.*
