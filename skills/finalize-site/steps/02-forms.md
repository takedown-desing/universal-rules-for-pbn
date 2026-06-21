# Фаза 2 — Формы обратной связи

**Источник:** `website-final-rules.md §3` + чеклист «ФОРМЫ».
**См. также:** `RULE-FORMS.md`, `RULE-COMMON-PITFALLS.md §6` (KV/Email Routing scopes), `§10 BUG-15` (CTA = `<a href>`, не `<button>`).

## Настроить

- [ ] **Resend** — один аккаунт на сайт, API-ключ в env vars CF. FROM `info@<домен>` → TO `info@example.com`, `reply_to` = email пользователя.
- [ ] **Telegram** уведомление @your_notify_bot — параллельно, **скрытно** (не упоминать на сайте).
- [ ] **Три слоя защиты (все три):**
  1. Honeypot — скрытое поле `name="website"` (см. разметку в §3).
  2. Cloudflare Turnstile — site key + secret (Security → Turnstile).
  3. Rate limit через CF KV — 3 запроса / 10 мин по IP. Namespace `FORM_KV`, привязать в Settings → Bindings.
- [ ] Обработчик — `functions/api/contact.js` (Cloudflare Pages Function).
- [ ] Env vars CF: `RESEND_API_KEY`, `TURNSTILE_SECRET`.
- [ ] После отправки — редирект на `/thanks/` (303).

## СТОП-точки

Создание KV namespace, добавление env vars в прод, привязка bindings — подтверждение.

## Запрещено

Telegram на сайте. Ключи в публичном коде. Один Resend на все проекты.

## Выход

Форма работает (тестовая отправка → email + Telegram + редирект), запись в `master.md`.
