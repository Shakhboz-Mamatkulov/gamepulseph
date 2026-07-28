(function () {
  'use strict';

  function dataDepth() {
    return Number(document.documentElement.getAttribute('data-depth') || '0');
  }
  function withPrefix(path) {
    const depth = dataDepth();
    return depth === 0 ? path : '../'.repeat(depth) + path;
  }
  window.GamePulsePaths = { withPrefix };

  document.addEventListener('DOMContentLoaded', () => {
    /* Loader */
    const loader = document.getElementById('page-loader');
    if (loader) {
      window.addEventListener('load', () => {
        setTimeout(() => loader.classList.add('hide'), 250);
      });
    }

    /* Mobile nav */
    const menuToggle = document.querySelector('.menu-toggle');
    const mainNav = document.querySelector('.main-nav');
    if (menuToggle && mainNav) {
      menuToggle.addEventListener('click', () => {
        const open = mainNav.classList.toggle('open');
        menuToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        document.body.classList.toggle('no-scroll', open);
      });
      mainNav.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => {
        mainNav.classList.remove('open');
        document.body.classList.remove('no-scroll');
      }));
    }

    /* Header scroll shadow */
    const header = document.querySelector('.site-header');
    if (header) {
      window.addEventListener('scroll', () => {
        header.style.boxShadow = window.scrollY > 10 ? '0 8px 30px rgba(0,0,0,0.35)' : 'none';
      }, { passive: true });
    }

    /* Reveal on scroll */
    const revealEls = document.querySelectorAll('.reveal');
    if ('IntersectionObserver' in window && revealEls.length) {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.15 });
      revealEls.forEach((el) => io.observe(el));
    } else {
      revealEls.forEach((el) => el.classList.add('is-visible'));
    }

    /* Sliders */
    document.querySelectorAll('[data-slider]').forEach((wrap) => {
      const track = wrap.querySelector('.slider-track');
      const prev = wrap.querySelector('.slider-btn.prev');
      const next = wrap.querySelector('.slider-btn.next');
      if (!track) return;
      let index = 0;
      function cardWidth() {
        const card = track.querySelector('.card');
        return card ? card.getBoundingClientRect().width + 16 : 300;
      }
      function update() {
        track.style.transform = `translateX(-${index * cardWidth()}px)`;
      }
      next && next.addEventListener('click', () => {
        const maxIndex = Math.max(0, track.children.length - 3);
        index = Math.min(index + 1, maxIndex);
        update();
      });
      prev && prev.addEventListener('click', () => {
        index = Math.max(index - 1, 0);
        update();
      });
      window.addEventListener('resize', update);
    });

    /* Search overlay */
    const searchToggle = document.querySelector('.search-toggle');
    const searchOverlay = document.querySelector('.search-overlay');
    const searchClose = document.querySelector('.search-close');
    const searchInput = document.querySelector('.search-box input');
    const searchResults = document.querySelector('.search-results');
    let articlesCache = null;

    async function ensureArticles() {
      if (articlesCache) return articlesCache;
      try {
        const res = await fetch(withPrefix('data/articles.json'));
        articlesCache = await res.json();
      } catch (e) {
        articlesCache = [];
      }
      return articlesCache;
    }

    function articleUrl(a) {
      return withPrefix(`articles/${a.slug}.html`);
    }

    if (searchToggle && searchOverlay) {
      searchToggle.addEventListener('click', async () => {
        searchOverlay.classList.add('open');
        searchInput && searchInput.focus();
        await ensureArticles();
      });
      searchClose && searchClose.addEventListener('click', () => searchOverlay.classList.remove('open'));
      searchOverlay.addEventListener('click', (e) => {
        if (e.target === searchOverlay) searchOverlay.classList.remove('open');
      });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') searchOverlay.classList.remove('open');
      });
      searchInput && searchInput.addEventListener('input', async () => {
        const q = searchInput.value.trim().toLowerCase();
        const list = await ensureArticles();
        if (!searchResults) return;
        if (!q) { searchResults.innerHTML = ''; return; }
        const matches = list.filter((a) =>
          a.title.toLowerCase().includes(q) || a.summary.toLowerCase().includes(q) || a.categoryLabel.toLowerCase().includes(q)
        ).slice(0, 8);
        searchResults.innerHTML = matches.length
          ? matches.map((a) => `<a href="${articleUrl(a)}"><strong>${a.title}</strong><br><span style="color:var(--text-faint);font-size:0.8rem">${a.categoryLabel} &middot; ${a.readingTime} min read</span></a>`).join('')
          : `<p style="padding:1rem;color:var(--text-faint)">No results found.</p>`;
      });
    }

    /* Newsletter form (client-side only, no backend configured) */
    document.querySelectorAll('.newsletter-form').forEach((form) => {
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        const status = form.querySelector('.form-status');
        if (status) {
          const dict = window.GAMEPULSE_DICT || {};
          status.textContent = (dict.newsletter && dict.newsletter.success) || "You're subscribed!";
          status.classList.add('success');
        }
        form.reset();
      });
    });

    /* Contact form (client-side demo only) */
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
      contactForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const status = document.getElementById('contact-status');
        if (status) {
          const dict = window.GAMEPULSE_DICT || {};
          status.textContent = (dict.contact && dict.contact.success) || 'Message sent! We will get back to you soon.';
          status.classList.add('success');
        }
        contactForm.reset();
      });
    }

    /* Footer year */
    document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

    /* Filter chips (category filtering on listing pages) */
    document.querySelectorAll('[data-filter-bar]').forEach((bar) => {
      const chips = bar.querySelectorAll('.filter-chip');
      const targetSelector = bar.getAttribute('data-filter-bar');
      const items = document.querySelectorAll(targetSelector);
      chips.forEach((chip) => {
        chip.addEventListener('click', () => {
          chips.forEach((c) => c.classList.remove('active'));
          chip.classList.add('active');
          const cat = chip.getAttribute('data-cat');
          items.forEach((item) => {
            const show = cat === 'all' || item.getAttribute('data-cat') === cat;
            item.style.display = show ? '' : 'none';
          });
        });
      });
    });
  });
})();
