// =========================
// Pomocné zkratky
// =========================
const $  = (sel, ctx = document) => ctx.querySelector(sel);
const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));

// =========================
// Mobilní menu (hamburger)
// =========================
(() => {
  const navToggle = $('.nav-toggle');
  const nav = $('.site-nav');
  if (!navToggle || !nav) return;

  navToggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  $$('.site-nav a').forEach(a => {
    a.addEventListener('click', () => {
      nav.classList.remove('open');
      navToggle.setAttribute('aria-expanded', 'false');
    });
  });
})();

// =========================
// Plynulé scrollování na sekce
// =========================
(() => {
  $$('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', e => {
      const target = document.querySelector(anchor.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth' });
      }
    });
  });
})();

// =========================
// Zvýraznění aktivní sekce v navigaci
// =========================
(() => {
  const highlight = () => {
    const sections = $$('main section[id]');
    const y = window.scrollY + 120;
    sections.forEach(sec => {
      const top = sec.offsetTop;
      const bottom = top + sec.offsetHeight;
      const id = sec.getAttribute('id');
      const link = $(`.nav a[href="#${id}"]`);
      if (!link) return;
      if (y >= top && y < bottom) link.classList.add('active');
      else link.classList.remove('active');
    });
  };
  document.addEventListener('scroll', highlight, { passive: true });
  window.addEventListener('load', highlight);
})();

// =========================
/* Rok v patičce – necháno kvůli kompatibilitě (i když máš rok v šabloně) */
(() => {
  const el = $('#year');
  if (el) el.textContent = new Date().getFullYear();
})();

// =========================
// Lightbox – skupiny (works gallery) – EXPLICITNÍ POSLUCHAČE
// =========================
(() => {
  const lb = document.getElementById("lightbox");
  if (!lb) return;

  const img       = lb.querySelector("img");
  const captionEl = lb.querySelector(".lb-caption");
  const btnPrev   = lb.querySelector(".lb-prev");
  const btnNext   = lb.querySelector(".lb-next");
  const btnClose  = lb.querySelector(".lb-close");

  let group = [];   // [{src, caption}]
  let index = 0;

  const lockScroll = (on) => {
    document.documentElement.style.overflow = on ? "hidden" : "";
    document.body.style.overflow = on ? "hidden" : "";
  };

  const showAt = (i) => {
    if (!group.length) return;
    index = (i + group.length) % group.length;
    const item = group[index];
    img.src = item.src;
    captionEl.textContent = item.caption || "";
  };

  // vystavíme funkci globálně, ať ji můžeme volat z listenerů
  window._LB_openFrom = (trigger) => {
    const groupName = trigger.getAttribute("data-group");
    const nodes = Array.from(document.querySelectorAll(`[data-group="${groupName}"]`));

    group = nodes
      .map(node => ({
        src: node.getAttribute("data-lightbox-src"),
        caption: node.getAttribute("aria-label") || ""
      }))
      .filter(x => !!x.src);

    const startSrc = trigger.getAttribute("data-lightbox-src");
    const startIdx = group.findIndex(x => x.src === startSrc);
    showAt(startIdx >= 0 ? startIdx : 0);

    lb.classList.add("show");
    lb.setAttribute("aria-hidden", "false");
    lockScroll(true);
  };

  const close = () => {
    lb.classList.remove("show");
    lb.setAttribute("aria-hidden", "true");
    img.src = "";
    captionEl.textContent = "";
    group = [];
    index = 0;
    lockScroll(false);
  };

  // EXPLICITNĚ navážeme click na všechny thumb prvky
  document.addEventListener("DOMContentLoaded", () => {
    const thumbs = document.querySelectorAll("[data-lightbox-src]");
    thumbs.forEach(el => {
      el.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        window._LB_openFrom(el);
      });
    });
  });

  btnPrev.addEventListener("click", (e) => { e.stopPropagation(); showAt(index - 1); });
  btnNext.addEventListener("click", (e) => { e.stopPropagation(); showAt(index + 1); });
  btnClose.addEventListener("click", (e) => { e.stopPropagation(); close(); });

  // klik mimo obrázek zavře
  lb.addEventListener("click", (e) => {
    if (e.target === lb) close();
  });

  // klávesy
  document.addEventListener("keydown", (e) => {
    if (!lb.classList.contains("show")) return;
    if (e.key === "ArrowLeft")  showAt(index - 1);
    if (e.key === "ArrowRight") showAt(index + 1);
    if (e.key === "Escape")     close();
  });
})();

// =========================
// Dark / Light switch (class="theme-light" na <html>)
// =========================
(() => {
  const KEY  = 'theme'; // 'dark' | 'light'
  const html = document.documentElement;
  const btn  = document.querySelector('.theme-toggle');
  const mql  = window.matchMedia('(prefers-color-scheme: light)');

  const apply = (mode) => {
    if (mode === 'light') html.classList.add('theme-light');
    else html.classList.remove('theme-light');
    html.style.colorScheme = (mode === 'light' ? 'light' : 'dark');
  };

  // start: ber uložené, jinak systém
  const stored = localStorage.getItem(KEY);
  apply(stored || (mql.matches ? 'light' : 'dark'));

  if (btn) {
    btn.addEventListener('click', () => {
      const now = html.classList.contains('theme-light') ? 'light' : 'dark';
      const next = (now === 'light' ? 'dark' : 'light');
      apply(next);
      localStorage.setItem(KEY, next);
    });
  }

  // když není uloženo a systém se přepne, následuj
  mql.addEventListener('change', (e) => {
    if (!localStorage.getItem(KEY)) apply(e.matches ? 'light' : 'dark');
  });
})();