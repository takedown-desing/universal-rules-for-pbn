// Onboarding — shared scripts (Mermaid + copy buttons + sidebar)

// Copy-to-clipboard on <pre> blocks
document.querySelectorAll('pre').forEach(pre => {
  const btn = document.createElement('button');
  btn.className = 'copy-btn';
  btn.textContent = 'copy';
  btn.addEventListener('click', async () => {
    const code = pre.querySelector('code')?.innerText ?? pre.innerText;
    try {
      await navigator.clipboard.writeText(code);
      btn.textContent = '✓ copied';
      btn.classList.add('ok');
      setTimeout(() => {
        btn.textContent = 'copy';
        btn.classList.remove('ok');
      }, 1500);
    } catch {
      btn.textContent = 'error';
    }
  });
  pre.appendChild(btn);
});

// Active sidebar highlight on scroll (for sections within the current page)
const sections = document.querySelectorAll('section.block, article > section[id]');
const navLinks = document.querySelectorAll('aside.sidebar a[href^="#"]');
if (sections.length && navLinks.length) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const id = entry.target.id;
        navLinks.forEach(a => a.classList.remove('active'));
        const active = document.querySelector(`aside.sidebar a[href="#${id}"]`);
        if (active) active.classList.add('active');
      }
    });
  }, { rootMargin: '-30% 0px -60% 0px', threshold: 0 });
  sections.forEach(s => observer.observe(s));
}

// Close mobile sidebar after link click
document.querySelectorAll('aside.sidebar a').forEach(a => {
  a.addEventListener('click', () => {
    if (window.innerWidth < 1024) {
      document.querySelector('.sidebar')?.classList.remove('open');
    }
  });
});

// Mermaid init (if present on page)
if (document.querySelector('.mermaid')) {
  import('https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs').then(({ default: mermaid }) => {
    mermaid.initialize({
      startOnLoad: true,
      theme: 'dark',
      themeVariables: {
        darkMode: true,
        background: '#161922',
        primaryColor: '#1c2030',
        primaryTextColor: '#e6e8ee',
        primaryBorderColor: '#39405a',
        lineColor: '#5d6478',
        secondaryColor: '#262b3b',
        tertiaryColor: '#0f1115',
        fontFamily: 'Inter, -apple-system, system-ui, sans-serif'
      },
      flowchart: { curve: 'basis', padding: 20, nodeSpacing: 40, rankSpacing: 50 }
    });
  });
}
