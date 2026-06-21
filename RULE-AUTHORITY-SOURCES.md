# RULE: AUTHORITY SOURCES (outbound external links)
# Универсальное правило: формирование whitelist первоисточников и правила outbound-ссылок.
# Применять при сборке проекта (один раз) и на каждой контентной странице.

> **Принцип:** ссылка на регулятора = передача доверия читателю и Google. Ссылка на агрегатор/блог конкурента = разбавление и риск спам-сигнала. Ведём whitelist, цитируем только из него.
>
> **Связанные правила:** [RULE-EEAT.md](RULE-EEAT.md) (Authority signal) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 1 research → Sources) · [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) (отделить internal от external) · [RULE-SEO.md](RULE-SEO.md)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Старт проекта — построение `AUTHORITY-SOURCES.md` | **ДА** |
| Создание брифа любой страницы (Шаг 1 PIPELINE) — берём источники только из whitelist | **ДА** |
| Добавление нового регулятора / законодательного портала | **ДА** — обновить whitelist |
| Квартальный refresh — перепроверить URL не 404, источник не deprecated | **ДА** |

---

## АРТЕФАКТ: `AUTHORITY-SOURCES.md`

Лежит в корне проекта (или `context/AUTHORITY-SOURCES.md`).

```markdown
# Authority sources whitelist — {project}
**Updated:** YYYY-MM-DD · **Sources:** {N} · **Languages:** {EN, DE, RU, ...}

## Tier 1 — Government / regulator (highest trust)
| id | name | type | url | covers | language | last_verified |
|---|---|---|---|---|---|---|
| AUTH-01 | [Primary regulator for project niche] | [regulator type] | [official URL] | [scope] | [languages] | YYYY-MM-DD |
| AUTH-02 | [Tax authority for project jurisdiction] | tax authority | [official URL] | corporate tax, VAT | [languages] | YYYY-MM-DD |
| AUTH-03 | [Legislation portal for jurisdiction] | statute repository | [official URL] | [scope] | [languages] | YYYY-MM-DD |

## Tier 2 — Inter-governmental / international body
| id | name | type | url | covers | last_verified |
|---|---|---|---|---|---|
| AUTH-10 | [Relevant international body] | [type] | [URL] | [scope] | YYYY-MM-DD |

## Tier 3 — Trade body / industry standard
| id | name | type | url | covers | last_verified |
|---|---|---|---|---|---|
| AUTH-20 | [Relevant trade or industry body] | [type] | [URL] | [scope] | YYYY-MM-DD |

## Tier 4 — Recognized practice guides (use sparingly, never as sole source)
| id | name | type | url | covers | last_verified |
|---|---|---|---|---|---|
| AUTH-30 | [Recognized practitioner publication for niche] | [type] | [URL] | [scope] | YYYY-MM-DD |

## Forbidden as cited source
- Wikipedia (use only for orientation, never as `sources` in brief or outbound link)
- Aggregator blogs (lawfirm-collected listings without primary source)
- Competitor sites (any direct competitor — outbound link gives them equity)
- LLM-generated articles (Medium/Substack/etc. with no verified author)
- Forums (Reddit, Quora) — even if accurate, not citable
- News outlets (acceptable for breaking-news context, NOT for legal/regulatory facts)
```

---

## TIER PRIORITY (для каждой страницы)

При написании брифа (Шаг 1 PIPELINE) и outbound-ссылок (Шаг 4):

1. **Tier 1 = primary source** для всех regulatory/statutory фактов. Если факт есть в Tier 1 — цитируем Tier 1, ничего больше.
2. **Tier 2** — для контекста / международных стандартов (OECD, FATF). Никогда как единственный источник для national-law фактов.
3. **Tier 3** — для investor-context (S-GE handbook, government investment promotion).
4. **Tier 4** — только как cross-reference, минимум 1 Tier-1/2 в брифе обязателен. Practice guides — это «mostly accurate», но не первоисточник.

**Запрещено:** статья с outbound только Tier 4 источниками. Если нет Tier-1 ссылки на странице, где есть упоминание регулятора — деплой блокируется.

---

## НОРМЫ НА СТРАНИЦУ

| Тип страницы | Min outbound auth-links | Min Tier-1 | Notes |
|---|---|---|---|
| YMYL (legal/financial/medical) commercial / pillar | 6–12 | минимум 4 | Каждый упомянутый регулятор / статут / метрика → ссылка |
| Non-YMYL pillar / guide | 4–8 | минимум 2 | |
| Service / landing | 4–8 | минимум 3 | На регулятора по теме обязательно |
| Supporting guide | 2–6 | минимум 1 | |
| Privacy / Terms / Cookie / Sitemap | 0 | 0 | Не нужны |
| About / Contact | 0–2 | 0 | По желанию |

---

## ATTRIBUTES OUTBOUND-ССЫЛОК

```html
<a href="[deep-link-to-specific-source-section]" rel="nofollow noopener" target="_blank">[Source Name] — [Section Name]</a>
```

**Обязательные атрибуты:**
- `rel="nofollow noopener"` — `nofollow` (не передавать link equity third-party), `noopener` (security)
- `target="_blank"` — открывать в новой вкладке (UX: пользователь не уходит со страницы)
- `href` — **deep link на конкретный раздел источника**, не на homepage. Цитируя статью закона — линкуем на статью, не на портал.

**Запрещено:**
- Outbound без `nofollow` — передаёт PageRank сайту регулятора (Google проигнорирует, но зачем)
- Outbound без `target="_blank"` — забирает читателя со страницы
- Linkstuffing: > 12 outbound на странице (исключение: research-heavy pillar)
- `referrerpolicy="no-referrer"` без причины (некоторые регуляторы блокируют без referrer)

---

## VETTING НОВОГО ИСТОЧНИКА

Чтобы добавить URL в `AUTHORITY-SOURCES.md`:

1. **HTTPS обязателен.** HTTP-only источник = automatic reject (даже если правительственный — найти HTTPS-зеркало).
2. **Domain match роли.** `.gov`, `.gov.{country}`, `.admin.{country}`, `.{country}` для regulator. `.org` для inter-governmental. Коммерческий `.com` для legal-publisher Tier 4 only.
3. **WHOIS / about-page совпадает с заявленной ролью.** Если «регулятор», но домен принадлежит частной компании → reject.
4. **Контент актуален** — последнее обновление < 2 лет (для статутов и руководств), < 6 мес (для guidance / FAQs).
5. **Stable URL.** Если источник имеет `/temp/` или session-based URL — найти permalink. Если permalink нет — не использовать.
6. **Cross-check** — заявленный факт можно подтвердить из другого Tier 1/2 источника? Если только этот один говорит — повышаем подозрение.

При vetting заполнить:
- `id` (sequential AUTH-NN)
- `name`, `type`, `url`, `covers`, `language`
- `last_verified` (дата)

---

## QUARTERLY REFRESH

Раз в квартал (или перед большим audit'ом):

1. Прогнать `AUTHORITY-SOURCES.md` URL'ы через link-checker (Screaming Frog или скрипт):
   - 200 → OK, обновить `last_verified`
   - 301/302 → проверить редирект, обновить URL
   - 404/410/5xx → найти замену или удалить из whitelist + flag все страницы, цитирующие этот URL
2. Если источник deprecated (FATF переехал, регулятор переименован) — массово обновить страницы.
3. Добавить новые регуляторы / порталы, если за квартал произошла регуляторная реформа в нише.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Все outbound на регуляторов / статуты — из whitelist.** Цитата без записи в `AUTHORITY-SOURCES.md` → блокер деплоя.
2. **Tier 1 обязателен на YMYL-страницах** (минимум 4 deep-link на регулятора).
3. **Deep links, не homepage.** Линкуем на конкретную страницу источника.
4. **`nofollow noopener target="_blank"` на всех outbound.**
5. **Не цитируем Wikipedia / forums / aggregators / competitors.**
6. **Quarterly link health check** — обязателен. Битые outbound = downgrade trust signal.
7. **При smashed source** (404 после refresh) — все страницы с этой ссылкой попадают в queue на обновление, не deploy без фикса.

---

## ЧТО ЗАПРЕЩЕНО

- Outbound на конкурентов (даже nofollow — это сигнал и трафик утечка).
- Outbound на Wikipedia / Quora / Reddit как источник факта.
- Outbound на `.com` блог как первоисточник legal/financial факта.
- Линковать на главную регулятора, когда есть deep link на конкретный раздел.
- `dofollow` на external (упускаем link equity).
- Смешивать internal и external правила: internal — БЕЗ nofollow и target="_blank"; external — С обоими (см. [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md)).

---

## АНТИПАТТЕРНЫ

1. **«Согласно Wikipedia, ...»** — мгновенный downgrade.
2. **Цитата без ссылки** — факт не верифицируется, EEAT trust ↓.
3. **Outbound только на собственный блог через external URL.**
4. **Все ссылки на одного регулятора homepage** — не deep-link, выглядит как ленивая разметка.
5. **«Source: see footer»** — Google не парсит footer как citation.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 1 — research только из whitelist. Шаг 2 — `## Sources` в брифе ссылается на `AUTHORITY-SOURCES.md` IDs. |
| [RULE-EEAT.md](RULE-EEAT.md) | Outbound auth-links = Authority/Trust signal. |
| [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) | Разделяет internal (no nofollow) и external (с nofollow). |
| [RULE-SEO.md](RULE-SEO.md) | `Citation` schema для critical sources. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy QA: ≥ 6 outbound на YMYL + все с nofollow + все из whitelist. |

---

*Этот файл — обязательный элемент. Per-project `AUTHORITY-SOURCES.md` создаётся по этому правилу.*
