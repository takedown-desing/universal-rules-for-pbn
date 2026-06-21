# Фаза 10 — Структура сайта (дерево URL, сироты, толстые узлы)

**Цель**: построить иерархическое дерево URL, найти сирот, посчитать глубину, выявить толстые узлы.

## Вход

`snapshots/YYYY-MM-DD/parsed/03-sitemaps.json` (все URL из карт)

## Запуск

```bash
jq -r '[.by_sitemap[].urls[].loc] | unique | .[]' snapshots/YYYY-MM-DD/parsed/03-sitemaps.json \
  | python3 ~/.claude/skills/seo-audit/scripts/build_url_tree.py \
  > snapshots/YYYY-MM-DD/parsed/10-structure.json
```

## Что считать

### 1. Глубина

Глубина URL = число сегментов в path (не считая host).
- `/` = 0
- `/uslugi` = 1
- `/uslugi/seo-dlya-b2b` = 2
- `/uslugi/marketplace/avito` = 3

Распределение по уровням: сколько URL на каждом.

**Рекомендация**: глубина не более 3–4 уровней от главной (для пользователей) — но если больше, **не утверждать что это плохо** в отчёте, просто констатировать.

### 2. Дерево

Построить из path-сегментов. Для каждого узла знать:
- Сам ли он URL в карте (есть `<loc>`) или промежуточный
- Сколько у него непосредственных детей
- Сколько потомков всего (рекурсивно)

### 3. Сироты

URL, у которого родительский path-узел отсутствует в картах.

Например, `/case/baufarm` — сирота, если `/case` не в карте.

**Не сирота**, если родителя нет, но в URL только 1 сегмент (родитель = главная, она в карте).

Сгруппировать по «отсутствующему родителю» — частая ситуация: 26 кейсов под `/case/`, но самой `/case` нет.

### 4. Толстые узлы

Топ-N узлов 2-го уровня по числу непосредственных детей. Эти узлы — кандидаты на:
- Дробление на подкатегории
- Переработку перелинковки
- Создание категорийных хабов

### 5. Узлы с одним потомком

Узлы, у которых ровно 1 ребёнок — антипаттерн. Либо наполнить категорию, либо перенести единственного ребёнка на уровень выше.

### 6. Одинаковые slug в разных корнях

Например, `/uslugi/on-page-seo/` и `/baza-znanij/on-page-seo/`. Не баг, но риск перелинковки. Отметить в P3.

### 7. Дубликаты по протоколу/слешу

(Уже считается в фазе 3, но если в сайтмапах нашлось — повторно зафиксировать здесь.)

## Выход

`snapshots/YYYY-MM-DD/parsed/10-structure.json`:

```json
{
  "total_urls": 287,
  "max_depth": 3,
  "depth_distribution": {"0": 1, "1": 9, "2": 91, "3": 186},
  "level_1_roots": ["/uslugi/", "/baza-znanij/", "/case/", "/cases/", "/blog/", ...],
  "thickest_branches": [
    {"path": "/uslugi/", "descendants": 115, "direct_children": 49},
    {"path": "/baza-znanij/", "descendants": 126, "direct_children": 4},
    ...
  ],
  "thickest_level_2": [
    {"path": "/baza-znanij/tehnicheskij-audit-sajta/", "direct_children": 41},
    {"path": "/uslugi/seo-dlya-magazinov/", "direct_children": 14}
  ],
  "thin_nodes_one_child": [
    {"path": "/uslugi/seo-dlya-portalov/", "child": "/prodvizheniye-novostnogo-sayta/"}
  ],
  "orphans": [
    {"missing_parent": "/case/", "children_count": 26, "children_sample": ["..."]}
  ],
  "same_slug_different_roots": [
    {"slug": "on-page-seo", "paths": ["/uslugi/on-page-seo/", "/baza-znanij/on-page-seo/"]}
  ]
}
```

## В отчёте

- Дерево первых 2–3 уровней (текстовая ASCII-визуализация)
- Таблица «Распределение по уровням»
- Таблица «Самые толстые узлы»
- Сироты — отдельной таблицей с группировкой по родителю
