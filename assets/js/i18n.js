(function () {
  'use strict';

  const SUPPORTED = ['en', 'fil'];
  const DEFAULT_LANG = 'en';
  const STORAGE_KEY = 'gamepulse_lang';

  function detectLang() {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored && SUPPORTED.includes(stored)) return stored;
    const nav = (navigator.language || navigator.userLanguage || '').toLowerCase();
    if (nav.startsWith('fil') || nav.startsWith('tl')) return 'fil';
    return DEFAULT_LANG;
  }

  function localeUrl(lang) {
    const depth = document.documentElement.getAttribute('data-depth') || '0';
    const prefix = depth === '0' ? '' : '../'.repeat(Number(depth));
    return `${prefix}locales/${lang}.json`;
  }

  async function loadLocale(lang) {
    try {
      const res = await fetch(localeUrl(lang));
      if (!res.ok) throw new Error('Locale fetch failed');
      return await res.json();
    } catch (e) {
      console.warn('Locale load failed, falling back to en', e);
      if (lang !== 'en') return loadLocale('en');
      return {};
    }
  }

  function applyStrings(dict) {
    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.getAttribute('data-i18n');
      const val = key.split('.').reduce((o, k) => (o && o[k] !== undefined ? o[k] : undefined), dict);
      if (val !== undefined) el.textContent = val;
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
      const key = el.getAttribute('data-i18n-placeholder');
      const val = key.split('.').reduce((o, k) => (o && o[k] !== undefined ? o[k] : undefined), dict);
      if (val !== undefined) el.setAttribute('placeholder', val);
    });
    document.querySelectorAll('[data-i18n-aria]').forEach((el) => {
      const key = el.getAttribute('data-i18n-aria');
      const val = key.split('.').reduce((o, k) => (o && o[k] !== undefined ? o[k] : undefined), dict);
      if (val !== undefined) el.setAttribute('aria-label', val);
    });
  }

  function updateSwitchUI(lang) {
    document.querySelectorAll('.lang-switch button').forEach((btn) => {
      btn.classList.toggle('active', btn.getAttribute('data-lang') === lang);
    });
    document.documentElement.setAttribute('lang', lang === 'fil' ? 'fil' : 'en');
  }

  async function setLang(lang) {
    if (!SUPPORTED.includes(lang)) lang = DEFAULT_LANG;
    localStorage.setItem(STORAGE_KEY, lang);
    const dict = await loadLocale(lang);
    window.GAMEPULSE_DICT = dict;
    applyStrings(dict);
    updateSwitchUI(lang);
    document.dispatchEvent(new CustomEvent('gamepulse:langchange', { detail: { lang, dict } }));
  }

  window.GamePulseI18n = { setLang, detectLang, SUPPORTED };

  document.addEventListener('DOMContentLoaded', () => {
    const lang = detectLang();
    setLang(lang);
    document.querySelectorAll('.lang-switch button').forEach((btn) => {
      btn.addEventListener('click', () => setLang(btn.getAttribute('data-lang')));
    });
  });
})();
