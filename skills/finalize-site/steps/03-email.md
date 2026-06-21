# Фаза 3 — Email и контакты

**Источник:** `website-final-rules.md §4` + чеклист «EMAIL».
**См. также:** `RULE-FORMS.md` (email routing).

## Настроить

- [ ] Основной адрес сайта: `info@<домен>`.
- [ ] **Catch-all** на домене: любой `name.surname@<домен>` → пересылается на основной ящик.
- [ ] Catch-all `info@<домен>` → пересылать на `info@example.com` (Cloudflare Email Routing).
- [ ] Email персонажа — формат `name.surname@<домен>` (не прямой `info@`), виден только в карточке контакта и на /contact.

## СТОП-точки

Изменение Email Routing / MX-записей — подтверждение.

## Выход

Catch-all работает (тестовое письмо на произвольный адрес дошло), запись в `master.md`.
