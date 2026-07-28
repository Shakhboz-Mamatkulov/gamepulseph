# GamePulse PH

A premium, production-ready static website for **GamePulse PH** — a fictional gaming news and entertainment portal covering PC, console, and mobile gaming, esports, hardware, reviews, and community stories for the Philippines.

> This is a fictional demo brand built for portfolio/demonstration purposes. It is **not** a gambling site — it's a gaming news and culture publication.

## Stack

Pure HTML5, CSS3, and vanilla JavaScript. No frameworks, no build step, no Bootstrap/Tailwind. Google Fonts are loaded via CDN link tags (Chakra Petch, Inter, JetBrains Mono).

## Structure

```
├── index.html, news.html, reviews.html, esports.html, releases.html,
│   guides.html, community.html, videos.html, about.html, contact.html,
│   privacy.html, terms.html, 404.html
├── articles/            40 article detail pages
├── reviews/              6 game review detail pages
├── assets/
│   ├── css/              tokens.css (design system), base.css, components.css
│   ├── js/               i18n.js, main.js, particles.js, minigame.js
│   └── img/              logo, favicon, OG image, per-article/review SVG art, icon set
├── data/                 articles.json, reviews.json (consumed by client-side search)
├── locales/              en.json, fil.json (UI string translations)
├── robots.txt, sitemap.xml, manifest.json
└── tools/                Python scripts used to generate content/assets (not required at runtime)
```

## Internationalization

- Two languages: English (`en`) and Filipino (`fil`).
- Browser language is auto-detected on first visit (`navigator.language`); Filipino/Tagalog browsers land on `fil`, everyone else defaults to `en`.
- The language switcher in the header persists the choice to `localStorage` (`gamepulse_lang`).
- UI chrome (navigation, buttons, forms, mini-game, footer, etc.) is fully localized via `data-i18n` attributes and the two locale JSON files.
- **Scope note:** the 40 article bodies and 6 review bodies are written in English only (real PH gaming outlets typically publish primarily in English with Filipino used conversationally). Full bilingual long-form article translation was out of scope for this build — let us know if you'd like that added.

## Mini-game

A 6-second "Star Runner" canvas mini-game lives on the homepage. Move the ship with the mouse, a finger, or arrow keys, collect stars, avoid asteroids. After 6 seconds it shows your score, plays a confetti burst, and opens a modal with a single CTA button.

The CTA destination is a single constant at the top of `assets/js/minigame.js`:

```js
const CTA_DESTINATION_URL = ...; // currently points to news.html
```

Edit that one line to point the button anywhere else.

## SEO

Every page includes semantic HTML5, meta description, canonical URL, OpenGraph + Twitter Card tags, and JSON-LD Schema.org markup (`WebSite`, `CollectionPage`, `NewsArticle`, or `Review` depending on page type). `sitemap.xml`, `robots.txt`, and `manifest.json` are included at the root.

**Before going live:** update the `SITE_URL` placeholder (`https://gamepulseph.example.com`) in `tools/build.py` and rerun the build, or find/replace it directly across the HTML/XML files, so canonical URLs, sitemap entries, and OG tags point to your real domain.

## Forms

The newsletter and contact forms are client-side only (no backend is wired up) — they show a success state on submit but don't send data anywhere. Connect them to a form service (e.g. Formspree) or your own endpoint before relying on them in production.

## Validation performed

- All 59 HTML pages parsed with balanced/matched tags.
- All 4 JS files pass `node --check` (syntax valid).
- All JSON files (locales, article/review data, manifest) parsed successfully.
- All 2,600+ internal `href`/`src` references resolve to real files on disk (zero broken links).
- Served locally and spot-checked HTTP 200 responses across every page type, both locale files, both data files, and the SEO files.

## Deploying

**Vercel:** import the repo, no build command needed, output directory is the project root.

**GitHub Pages:** push to a repo and enable Pages from the root of the default branch.

Either way, this is a static site — any static host works.
