# RULE: Forms — Resend, Email, Telegram

Use when: creating contact forms, lead capture, callback requests.

Related rules: [HTML-STRUCTURE](RULE-HTML-STRUCTURE.md), [JAVASCRIPT](RULE-JAVASCRIPT.md). Полный setup-чеклист — [website-final-rules.md §3](website-final-rules.md) и скилл `/finalize-site`.

---

## Backend: Resend (НЕ FormSubmit)

Формы отправляются через **[Resend](https://resend.com/)** — один аккаунт Resend на один сайт. Отправка идёт через **Cloudflare Pages Function** (`functions/api/contact.js`), а не напрямую с формы на сторонний сервис.

- **FROM** `info@<домен-сайта>` → **TO** `info@example.com`, `reply_to` = email пользователя.
- **Параллельно** — уведомление в Telegram-бот (`CLAUDE.md §Telegram Bot`), скрытно (не упоминается на сайте).
- После успешной отправки — редирект на `/thanks/` (303).
- Все ключи — только в env vars Cloudflare (Settings → Environment Variables), никогда в коде.

### Три слоя защиты (обязательны все три)

1. **Honeypot** — скрытое поле, тихо сбрасывает простых ботов.
2. **Cloudflare Turnstile** — captcha для умных ботов (site key + secret).
3. **Rate limit через Cloudflare KV** — 3 запроса / 10 минут по IP (namespace `FORM_KV`).

---

## Standard Contact Form (HTML)

```html
<form id="contact-form" action="/api/contact" method="POST">
  <!-- Honeypot (anti-spam) — тихо отсекает ботов -->
  <div style="position:absolute;left:-9999px" aria-hidden="true">
    <input type="text" name="website" tabindex="-1" autocomplete="off">
  </div>

  <!-- Form Fields -->
  <div class="form-group">
    <label for="name">Full Name *</label>
    <input type="text" id="name" name="name" required placeholder="John Smith" autocomplete="name">
  </div>

  <div class="form-group">
    <label for="email">Email *</label>
    <input type="email" id="email" name="email" required placeholder="john@company.com" autocomplete="email">
  </div>

  <div class="form-group">
    <label for="phone">Phone</label>
    <input type="tel" id="phone" name="phone" placeholder="+41 44 000 00 00" autocomplete="tel">
  </div>

  <div class="form-group">
    <label for="service">Service of Interest</label>
    <select id="service" name="service">
      <option value="">Select a service...</option>
      <!-- Per-project options -->
    </select>
  </div>

  <div class="form-group">
    <label for="message">Message *</label>
    <textarea id="message" name="message" required rows="5" placeholder="Describe your needs..."></textarea>
  </div>

  <!-- Cloudflare Turnstile -->
  <div class="cf-turnstile" data-sitekey="YOUR_TURNSTILE_SITE_KEY"></div>

  <div class="form-consent">
    <p>By submitting this form, you agree to our
       <a href="/privacy-policy/" target="_blank">Privacy Policy</a>.</p>
  </div>

  <button type="submit" class="btn btn-primary form-submit-btn">Send Message</button>

  <!-- Status Messages -->
  <div id="form-success" class="form-message form-message-success" style="display:none;">
    Thank you! We'll respond within 24 hours.
  </div>
  <div id="form-error" class="form-message form-message-error" style="display:none;">
    Something went wrong. Please email us at info@[domain].
  </div>
</form>

<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
```

## Cloudflare Pages Function — `functions/api/contact.js`

Обработчик принимает POST, проверяет honeypot + Turnstile + rate-limit, отправляет письмо через Resend и уведомление в Telegram.

```javascript
export async function onRequestPost({ request, env }) {
  const form = await request.formData();

  // 1. Honeypot — если заполнено, тихо «успех» без отправки
  if (form.get('website')) return Response.redirect(new URL('/thanks/', request.url), 303);

  // 2. Turnstile verification
  const ip = request.headers.get('CF-Connecting-IP');
  const ts = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: form.get('cf-turnstile-response'), remoteip: ip }),
  }).then(r => r.json());
  if (!ts.success) return new Response('Captcha failed', { status: 400 });

  // 3. Rate limit через KV — 3 / 10 мин по IP
  const key = `rl:${ip}`;
  const count = parseInt((await env.FORM_KV.get(key)) || '0', 10);
  if (count >= 3) return new Response('Too many requests', { status: 429 });
  await env.FORM_KV.put(key, String(count + 1), { expirationTtl: 600 });

  // 4. Resend
  const name = form.get('name'), email = form.get('email');
  await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify({
      from: `info@${env.SITE_DOMAIN}`,
      to: 'info@example.com',
      reply_to: email,
      subject: `${env.SITE_NAME} — New Contact Request`,
      text: `Name: ${name}\nEmail: ${email}\nPhone: ${form.get('phone') || '—'}\nService: ${form.get('service') || '—'}\n\n${form.get('message')}`,
    }),
  });

  // 5. Telegram (silent, parallel) — не упоминается на сайте
  if (env.TG_BOT_TOKEN && env.TG_CHAT_ID) {
    await fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/sendMessage`, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ chat_id: env.TG_CHAT_ID, text: `New lead: ${name} <${email}>` }),
    });
  }

  return Response.redirect(new URL('/thanks/', request.url), 303);
}
```

### Cloudflare Dashboard — что настроить

- **Turnstile:** Security → Turnstile → добавить сайт → site key (в HTML) + secret (`TURNSTILE_SECRET`).
- **KV namespace:** Workers & Pages → KV → создать `FORM_KV` → привязать в Settings → Bindings.
- **Env vars:** `RESEND_API_KEY`, `TURNSTILE_SECRET`, `SITE_DOMAIN`, `SITE_NAME`, `TG_BOT_TOKEN`, `TG_CHAT_ID`.

## Submission UX (опционально, AJAX без редиректа)

По умолчанию форма постит на `/api/contact` и получает 303 → `/thanks/`. Для inline-feedback без перехода — submit через `fetch()` и показ `#form-success` / `#form-error`. CTA-кнопка отправки — `<button type="submit">`; если кнопка-ссылка ведёт на форму, это `<a href>`, не `<button>` (см. [RULE-COMMON-PITFALLS §10 BUG-15](RULE-COMMON-PITFALLS.md)).

## Form CSS Patterns

```css
.form-group { margin-bottom: 1.5rem; }
.form-group label { display: block; margin-bottom: 0.5rem; font-weight: 600; font-size: 0.875rem; }
.form-group input,
.form-group select,
.form-group textarea {
  width: 100%; padding: 0.875rem 1rem;
  font-family: var(--font-sans); font-size: 1rem;
  border: 1px solid var(--color-border);
  background: var(--color-card-bg); color: var(--color-text);
  transition: border-color 0.2s ease;
}
.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus { outline: none; border-color: var(--color-secondary); }
.form-message { margin-top: 1rem; padding: 1rem; font-weight: 500; }
.form-message-success { background: #f0fdf4; color: #166534; border: 1px solid #bbf7d0; }
.form-message-error { background: #fef2f2; color: #991b1b; border: 1px solid #fecaca; }
```

## Telegram Bot Integration

Бот из `CLAUDE.md §Telegram Bot`. Токен и chat_id — в env vars CF (`TG_BOT_TOKEN`, `TG_CHAT_ID`), уведомление шлётся из Pages Function (см. выше). **Скрытно** — нигде не упоминать Telegram на сайте.

## Contact Page Structure

Every contact page MUST include:
1. H1 with contact-related keyword
2. Brief description (1-2 sentences)
3. Contact form (Resend via `/api/contact`)
4. Alternative contact methods (email, phone)
5. Office address (if applicable)
6. Schema.org ContactPage markup

## NEVER

- Never use FormSubmit, Google Forms, Typeform — **Resend через Cloudflare Pages Function only**.
- Never put API keys (Resend/Turnstile/Telegram) в HTML или публичный код — только env vars Cloudflare.
- Never omit honeypot field — required for spam protection.
- Never omit Cloudflare Turnstile — required для умных ботов.
- Never omit rate limit (KV) — защита от флуда.
- Never make phone field required — only name, email, message.
- Never omit privacy policy link near submit button.
- Never omit HTML5 `required` validation.
- Never show Telegram on the site.
- Never use one Resend account for multiple projects — один аккаунт на сайт.
- Never send forms to an email not declared in `CLAUDE.md §Contact Email`.
