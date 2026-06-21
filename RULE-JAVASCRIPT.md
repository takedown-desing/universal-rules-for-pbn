# RULE: JavaScript — Patterns by Framework

Use when: adding interactivity to pages.

Related rules: [HTML-STRUCTURE](RULE-HTML-STRUCTURE.md), [FORMS](RULE-FORMS.md), [FRAMEWORK-SELECTION](RULE-FRAMEWORK-SELECTION.md)

---

## Core Principle

**Minimal JavaScript.** Every interactive element must work without JavaScript if possible (progressive enhancement). Use HTML5 native elements first (`<details>`, `<dialog>`, form validation).

**JavaScript and animation patterns follow the framework declared in `CLAUDE.md §Framework`.** See [RULE-FRAMEWORK-SELECTION.md](RULE-FRAMEWORK-SELECTION.md) § Per-Framework Implementation Guide for framework-specific JS/animation conventions. The patterns below document the static-HTML baseline as the canonical reference.

## File placement — external only

**All JavaScript lives in external files under `/js/` and loads via `<script src="..." defer></script>`.** No inline `<script>` blocks with executable code. The single exception is `<script type="application/ld+json">` for schema data — that is structured data, not executable JS, and Google requires it inline for parsing.

```html
<!-- GOOD: external, deferred -->
<script src="/js/nav.js" defer></script>

<!-- GOOD: inline schema data (not executable) -->
<script type="application/ld+json">{ "@context": "https://schema.org", "@graph": [...] }</script>

<!-- FORBIDDEN: inline executable JS -->
<script>
  document.querySelector('.nav-burger').addEventListener('click', ...);
</script>
```

Rationale:
- **Caching.** External JS is cached across pages; inline JS is re-transferred on every page load.
- **CSP.** Strict Content-Security-Policy that disallows `unsafe-inline` is easy to adopt when all JS is external.
- **Reviewability.** A PR that changes `/js/nav.js` shows a clean diff of JS logic; a PR that changes inline JS is mixed with HTML noise.

Rescue for legacy pages: a simple walker script that finds `<script>...</script>` (excluding `type="application/ld+json"`) and moves the body into `/js/<page-slug>.js` with an external reference.

## Standard Interactive Patterns

### 1. Mobile Navigation Toggle

```javascript
<script>
(function() {
  const burger = document.getElementById('burger-btn');
  const mobileNav = document.getElementById('mobile-nav');
  const closeBtn = document.getElementById('mobile-nav-close');
  if (!burger || !mobileNav) return;

  burger.addEventListener('click', function() {
    mobileNav.classList.add('is-open');
    burger.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  });

  function closeMenu() {
    mobileNav.classList.remove('is-open');
    burger.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }

  if (closeBtn) closeBtn.addEventListener('click', closeMenu);

  // Close on link click
  mobileNav.querySelectorAll('a').forEach(function(link) {
    link.addEventListener('click', closeMenu);
  });

  // Close on Escape
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') closeMenu();
  });
})();
</script>
```

### 2. FAQ Accordion

**Option A: Native HTML (Preferred)**

```html
<details class="faq-item">
  <summary class="faq-q">
    <span>Question text?</span>
    <span class="faq-icon">+</span>
  </summary>
  <div class="faq-a">
    <p>Answer text.</p>
  </div>
</details>
```

**Option B: JavaScript Toggle (if custom animation needed)**

```javascript
<script>
(function() {
  document.querySelectorAll('.faq-item').forEach(function(item) {
    var question = item.querySelector('.faq-q');
    if (!question) return;
    question.addEventListener('click', function() {
      item.classList.toggle('open');
    });
  });
})();
</script>
```

### 3. Desktop Dropdown Navigation

```javascript
<script>
(function() {
  document.querySelectorAll('.nav-dropdown').forEach(function(dropdown) {
    var trigger = dropdown.querySelector('.nav-dropdown-trigger');
    if (!trigger) return;

    trigger.addEventListener('click', function(e) {
      e.stopPropagation();
      var isOpen = dropdown.classList.contains('open');
      // Close all others
      document.querySelectorAll('.nav-dropdown.open').forEach(function(d) {
        d.classList.remove('open');
      });
      if (!isOpen) dropdown.classList.add('open');
    });
  });

  // Close on outside click
  document.addEventListener('click', function() {
    document.querySelectorAll('.nav-dropdown.open').forEach(function(d) {
      d.classList.remove('open');
    });
  });
})();
</script>
```

### 4. Smooth Scroll to Anchor

```javascript
<script>
(function() {
  document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
    anchor.addEventListener('click', function(e) {
      var target = document.querySelector(this.getAttribute('href'));
      if (!target) return;
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
})();
</script>
```

## Analytics Integration

### Ahrefs Analytics (Default)

```html
<script src="https://analytics.ahrefs.com/analytics.js"
        data-key="[PROJECT-AHREFS-KEY]"
        async></script>
```

Place before `</body>`. Key is per-project, configured in CLAUDE.md.

## JavaScript Placement

- All `<script>` tags go before `</body>` (never in `<head>`)
- Exception: analytics scripts can be `async` in `<head>`
- Use IIFE pattern `(function() { ... })();` to avoid global scope pollution
- Always check element existence before adding listeners

## ES5 vs ES6

- Use **ES5** syntax for inline scripts in pure HTML projects (broader compatibility)
- Use **ES6+** in Astro projects (transpiled at build time)
- Never use `let`/`const`/arrow functions in inline HTML scripts for pure HTML sites
- Wait — actually modern browsers all support ES6. Use `const`/`let` and arrow functions in inline scripts. No need for ES5.

Decision: Use modern JavaScript (const, let, arrow functions, template literals). All target browsers support ES6+.

## NEVER

- Never add a JS framework or animation library without it being reflected in `CLAUDE.md §Framework` / `DESIGN.md`
- Never use `document.write()`
- Never use inline `onclick` attributes in HTML — use addEventListener
- Never block rendering with synchronous scripts in `<head>`
- Never load external scripts from untrusted CDNs
- Never use `alert()`, `prompt()`, or `confirm()` in production
- Never add JavaScript for what CSS can do (hover states, simple animations)
- Never add JavaScript for what HTML5 can do (`<details>` for accordions, `required` for validation)
- Never use `var` — use `const` or `let`
- Never leave `console.log()` in production code
