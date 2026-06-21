# Фаза 4 — Выбор ключевых URL для per-page анализа

**Цель**: автоматически отобрать репрезентативный набор страниц для глубоких проверок (мета, заголовки, контент, schema). Без этого скилл будет либо проверять только главную, либо весь сайт целиком.

## Алгоритм отбора

```bash
python3 ~/.claude/skills/seo-audit/scripts/url_picker.py \
  snapshots/YYYY-MM-DD/parsed/03-sitemaps.json \
  --profile <quick|standard|deep> \
  > snapshots/YYYY-MM-DD/parsed/04-key-urls.json
```

### Правила (по убыванию приоритета)

1. **Главная страница** — всегда включается
2. **Все URL первого уровня** (после главной) — корни разделов: `/uslugi/`, `/blog/`, `/cases/`, `/kontakty/` и т. д.
3. **Категорийные листинги** — страницы, у которых много дочерних URL под ними (топ-3 самых «толстых» узлов 2-го уровня)
4. **По 1 представителю из каждого толстого раздела** — пример карточки услуги/кейса/статьи
5. **Юридические страницы** (если есть в картах): privacy-policy, terms — 1 шт. для проверки индексируемости

### Лимиты по профилю

| Профиль | Лимит URL для per-page | Что включить |
|---|---|---|
| quick | 1 | Только главная |
| standard | 8–12 | Главная + все 1-го уровня + 1 представитель из каждого крупного раздела + 1 юридическая |
| deep | до 50 | + sampling 5–10 % из каждого раздела |

### Дедупликация

- Не включать URL, которые отдают 301 (редирект) — взять конечный URL после редиректа
- Не включать URL, заблокированные robots.txt — они не должны индексироваться, проверять смысла нет

### Ручное переопределение

Если пользователь явно дал список URL — использовать его, фазу 4 пропустить.

## Выход

`snapshots/YYYY-MM-DD/parsed/04-key-urls.json`:

```json
{
  "profile": "standard",
  "selected": [
    {"url": "https://resultup.agency/", "role": "main", "level": 0},
    {"url": "https://resultup.agency/uslugi", "role": "section-root", "level": 1},
    {"url": "https://resultup.agency/cases", "role": "listing", "level": 1},
    {"url": "https://resultup.agency/blog", "role": "listing", "level": 1},
    {"url": "https://resultup.agency/uslugi/seo-dlya-b2b", "role": "service-example", "level": 2},
    {"url": "https://resultup.agency/uslugi/seo-dlya-magazinov", "role": "service-thick", "level": 2},
    {"url": "https://resultup.agency/case/baufarm", "role": "case-example", "level": 2},
    {"url": "https://resultup.agency/baza-znanij", "role": "section-root", "level": 1},
    {"url": "https://resultup.agency/baza-znanij/tehnicheskij-audit-sajta", "role": "kb-thick", "level": 2},
    {"url": "https://resultup.agency/kontakty", "role": "info", "level": 1},
    {"url": "https://resultup.agency/politika-po-rabote-s-fajlami-cookies", "role": "legal", "level": 1}
  ],
  "total": 11,
  "rationale": "..."
}
```

## После выбора — скачать HTML

Для каждого выбранного URL — скачать в `snapshots/YYYY-MM-DD/pages/<safe_slug>.html` и заголовки в `pages/<safe_slug>.headers.txt`. Эти файлы — вход для фаз 5–9.

```bash
for url in $(jq -r '.selected[].url' parsed/04-key-urls.json); do
  slug=$(echo "$url" | sed 's|https://[^/]*/||;s|/|_|g;s|^$|main|')
  curl -sL -A "Mozilla/5.0" --max-time 15 "$url" -o "snapshots/YYYY-MM-DD/pages/${slug}.html"
  curl -sI -A "Mozilla/5.0" --max-time 15 -H "Accept-Encoding: gzip, deflate, br" "$url" -o "snapshots/YYYY-MM-DD/pages/${slug}.headers.txt"
done
```

## Отчёт

В шапке отчёта указать профиль и количество страниц. В детальной секции — таблицу выбранных URL с их «ролью» (main / listing / service-example / …).
