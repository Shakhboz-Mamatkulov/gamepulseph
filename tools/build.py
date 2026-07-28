#!/usr/bin/env python3
import json, os, re, html, datetime

ROOT = "/home/claude/gamepulse"
SITE_URL = "https://gamepulseph.example.com"  # placeholder deployment domain, edit before going live

with open(f"{ROOT}/data/articles.json") as f:
    ARTICLES = json.load(f)
with open(f"{ROOT}/data/reviews.json") as f:
    REVIEWS = json.load(f)

CATEGORIES = ["pc","console","mobile","esports","hardware","reviews","releases","events","community","news"]
CATEGORY_LABELS = {
    "pc": "PC Gaming", "console": "Console Gaming", "mobile": "Mobile Gaming",
    "esports": "Esports", "hardware": "Hardware", "reviews": "Reviews",
    "releases": "Game Releases", "events": "Gaming Events", "community": "Community",
    "news": "Video Game News"
}
CAT_TAG_CLASS = {
    "pc":"blue","console":"purple","mobile":"cyan","esports":"purple","hardware":"blue",
    "reviews":"cyan","releases":"blue","events":"purple","community":"cyan","news":"blue"
}

NAV_ITEMS = [
    ("nav.home", "index.html", "home"),
    ("nav.news", "news.html", "news"),
    ("nav.reviews", "reviews.html", "reviews"),
    ("nav.esports", "esports.html", "esports"),
    ("nav.releases", "releases.html", "releases"),
    ("nav.guides", "guides.html", "guides"),
    ("nav.community", "community.html", "community"),
    ("nav.videos", "videos.html", "videos"),
    ("nav.about", "about.html", "about"),
    ("nav.contact", "contact.html", "contact"),
]

ICONS = ["facebook","twitter","youtube","discord"]

def fmt_date(iso, pretty=True):
    d = datetime.date.fromisoformat(iso)
    return d.strftime("%B %d, %Y") if pretty else iso

def esc(s):
    return html.escape(s, quote=True)

def icon(name, cls=""):
    return f'<svg class="{cls}"><use href="{{P}}assets/img/icons/{name}.svg#icon"/></svg>'

def inline_icon(name):
    path = f"{ROOT}/assets/img/icons/{name}.svg"
    with open(path) as f:
        return f.read()

ICON_CACHE = {}
def icon_svg(name):
    if name not in ICON_CACHE:
        ICON_CACHE[name] = inline_icon(name)
    return ICON_CACHE[name]

def head(title, description, canonical_path, og_image="assets/img/og-image.svg", depth=0, page_type="website", schema=None):
    P = "../" * depth
    og_type = page_type
    canonical = f"{SITE_URL}/{canonical_path}"
    schema_block = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    return f"""<!DOCTYPE html>
<html lang="en" data-depth="{depth}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<link rel="icon" type="image/svg+xml" href="{P}favicon.svg">
<link rel="apple-touch-icon" href="{P}favicon.svg">
<link rel="manifest" href="{P}manifest.json">
<meta name="theme-color" content="#090909">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{SITE_URL}/{og_image}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="GamePulse PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{SITE_URL}/{og_image}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}assets/css/tokens.css">
<link rel="stylesheet" href="{P}assets/css/base.css">
<link rel="stylesheet" href="{P}assets/css/components.css">
{schema_block}
</head>
<body>
<div id="page-loader" aria-hidden="true">
  <svg class="loader-mark" viewBox="0 0 240 60" xmlns="http://www.w3.org/2000/svg">{icon_svg('close') if False else ''}
    <defs><linearGradient id="loaderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#4D7FFF"/><stop offset="55%" stop-color="#9D4DFF"/><stop offset="100%" stop-color="#33E7FF"/></linearGradient></defs>
    <path d="M6 30 L14 30 L18 14 L24 46 L30 22 L34 30 L44 30" fill="none" stroke="url(#loaderGrad)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
      <animate attributeName="stroke-dasharray" values="0,120;120,120" dur="1.1s" repeatCount="indefinite"/>
    </path>
  </svg>
</div>
<a href="#main" class="skip-link">Skip to content</a>
<canvas id="particles-bg" aria-hidden="true"></canvas>
"""

def header(depth=0, active=""):
    P = "../" * depth
    li_parts = []
    for key, href, slug in NAV_ITEMS:
        aria = 'aria-current="page"' if slug == active else ""
        li_parts.append(f'<li><a href="{P}{href}" data-i18n="{key}" {aria}></a></li>')
    items = "".join(li_parts)
    return f"""
<header class="site-header">
  <div class="container">
    <a href="{P}index.html" class="brand" aria-label="GamePulse PH home">
      <img src="{P}assets/img/logo/logo.svg" alt="GamePulse PH logo">
    </a>
    <nav class="main-nav" id="main-nav" aria-label="Main navigation">
      <ul>{items}</ul>
    </nav>
    <div class="header-actions">
      <div class="lang-switch" role="group" aria-label="Language switcher">
        <button type="button" data-lang="en">EN</button>
        <button type="button" data-lang="fil">FIL</button>
      </div>
      <button class="search-toggle" aria-label="Open search" data-i18n-aria="header.search">{icon_svg('search')}</button>
      <button class="menu-toggle" aria-label="Open menu" aria-expanded="false" data-i18n-aria="header.menu">{icon_svg('menu')}</button>
    </div>
  </div>
</header>
<div class="search-overlay">
  <button class="search-close" aria-label="Close search">{icon_svg('close')}</button>
  <div class="search-box">
    <input type="text" placeholder="Search for news, reviews, guides..." data-i18n-placeholder="search.placeholder" aria-label="Search">
    <div class="search-results"></div>
  </div>
</div>
"""

def footer(depth=0):
    P = "../" * depth
    explore_links = "".join(
        f'<li><a href="{P}{href}" data-i18n="{key}"></a></li>' for key, href, slug in NAV_ITEMS[:8]
    )
    social = "".join(f'<a href="#" aria-label="{n}">{icon_svg(n)}</a>' for n in ICONS)
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img src="{P}assets/img/logo/logo.svg" alt="GamePulse PH" style="height:28px;margin-bottom:1rem;">
        <p data-i18n="footer.tagline" style="max-width:32ch;"></p>
        <div class="footer-social">{social}</div>
      </div>
      <div>
        <h4 data-i18n="footer.explore"></h4>
        <ul>{explore_links}</ul>
      </div>
      <div>
        <h4 data-i18n="footer.company"></h4>
        <ul>
          <li><a href="{P}about.html" data-i18n="footer.about"></a></li>
          <li><a href="{P}contact.html" data-i18n="footer.contact"></a></li>
        </ul>
      </div>
      <div>
        <h4 data-i18n="footer.legal"></h4>
        <ul>
          <li><a href="{P}privacy.html" data-i18n="footer.privacy"></a></li>
          <li><a href="{P}terms.html" data-i18n="footer.terms"></a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year></span> GamePulse PH. <span data-i18n="footer.rights"></span></span>
      <span data-i18n="footer.fictional" style="opacity:0.7;"></span>
    </div>
  </div>
</footer>
<script src="{P}assets/js/i18n.js"></script>
<script src="{P}assets/js/particles.js"></script>
<script src="{P}assets/js/main.js"></script>
</body>
</html>"""

def breadcrumb(depth, trail):
    """trail: list of (label_or_i18n_key, href_or_None)"""
    P = "../" * depth
    parts = []
    for i, (label, href) in enumerate(trail):
        is_i18n = label.startswith("nav.") or label.startswith("breadcrumb.")
        text_attr = f'data-i18n="{label}"' if is_i18n else ""
        text = "" if is_i18n else esc(label)
        if href:
            parts.append(f'<a href="{P}{href}" {text_attr}>{text}</a>')
        else:
            parts.append(f'<span {text_attr}>{text}</span>')
    return f'<nav class="breadcrumb" aria-label="Breadcrumb">{" &rsaquo; ".join(parts)}</nav>'

def pulse_divider_defs():
    return """<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="pulseGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#00ffa3"/><stop offset="100%" stop-color="#33e7ff"/></linearGradient></defs></svg>"""

def pulse_divider():
    return f"""<div class="pulse-divider" aria-hidden="true">{pulse_divider_defs()}
<svg viewBox="0 0 1200 40" preserveAspectRatio="none"><path d="M0 20 L200 20 L230 4 L260 36 L290 20 L1200 20"/></svg>
</div>"""

def article_card(a, depth):
    P = "../" * depth
    return f"""<a href="{P}articles/{a['slug']}.html" class="card reveal" data-cat="{a['category']}">
  <div class="card-media"><img src="{P}{a['image']}" alt="{esc(a['title'])}" loading="lazy"></div>
  <div class="card-body">
    <span class="tag {CAT_TAG_CLASS[a['category']]}" data-i18n="categories.{a['category']}"></span>
    <h3>{esc(a['title'])}</h3>
    <p>{esc(a['summary'])}</p>
    <div class="meta-row">
      <span class="meta-item">{icon_svg('clock')}<span>{a['readingTime']} <span data-i18n="meta.min_read"></span></span></span>
      <span class="meta-item">{icon_svg('calendar')}<span>{fmt_date(a['date'])}</span></span>
    </div>
  </div>
</a>"""

def review_card(r, depth):
    P = "../" * depth
    return f"""<a href="{P}reviews/{r['slug']}.html" class="card reveal">
  <div class="card-media"><img src="{P}{r['image']}" alt="{esc(r['game'])} review" loading="lazy"></div>
  <div class="card-body">
    <div class="flex" style="justify-content:space-between;">
      <h3>{esc(r['game'])}</h3>
      <span class="score-badge" style="width:40px;height:40px;font-size:0.9rem;">{r['score']}</span>
    </div>
    <p>{esc(r['platforms'])}</p>
  </div>
</a>"""

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

# ---------------------------------------------------------------------------
# HOME PAGE
# ---------------------------------------------------------------------------
def build_home():
    depth = 0
    P = ""
    featured = [a for a in ARTICLES if a["featured"]]
    trending = [a for a in ARTICLES if a["trending"]][:6]
    latest = ARTICLES[:8]
    featured_review = REVIEWS[0]
    upcoming = ARTICLES_RELEASES = [a for a in ARTICLES if a["category"] == "releases"][:3]
    editors_choice = ARTICLES[8:12]
    community_posts = [a for a in ARTICLES if a["category"] == "community"][:3]

    schema = {
        "@context": "https://schema.org", "@type": "WebSite",
        "name": "GamePulse PH", "url": SITE_URL,
        "potentialAction": {"@type": "SearchAction", "target": f"{SITE_URL}/news.html?q={{search_term_string}}", "query-input": "required name=search_term_string"}
    }

    trending_cards = "".join(article_card(a, depth) for a in trending)
    latest_cards = "".join(article_card(a, depth) for a in latest)
    releases_cards = "".join(article_card(a, depth) for a in upcoming)
    editors_cards = "".join(article_card(a, depth) for a in editors_choice)
    community_cards = "".join(article_card(a, depth) for a in community_posts)

    cat_grid = "".join(f"""<a href="{P}news.html#{c}" class="glass reveal" style="padding:1.5rem;display:flex;flex-direction:column;gap:.5rem;">
      <span class="tag {CAT_TAG_CLASS[c]}" data-i18n="categories.{c}"></span>
    </a>""" for c in CATEGORIES if c not in ("reviews",))

    video_cards = "".join(f"""<div class="card reveal">
      <div class="card-media" style="display:flex;align-items:center;justify-content:center;background:var(--surface-2);">
        <span style="width:56px;height:56px;border-radius:50%;background:var(--grad-main);display:flex;align-items:center;justify-content:center;">{icon_svg('play')}</span>
      </div>
      <div class="card-body"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>
    </div>""" for t, d in [
        ("Top 10 Esports Moments This Month", "The clutch plays, the upsets, the moments PH fans are still talking about."),
        ("Hardware Corner: Budget Builds That Actually Perform", "We test three sub-40k builds against the latest AAA releases."),
        ("Behind the Scenes: Manila Games Festival", "A look at what it takes to put on the country's biggest gaming expo."),
    ])

    body = f"""
<div id="confetti-canvas"></div>
{head("GamePulse PH — Stay Ahead. Play Smarter.", "Video game news, reviews, esports coverage, and gaming culture for the Philippines and beyond.", "index.html", depth=0, schema=schema)}
{header(depth, "home")}
<main id="main" class="page-transition">

  <section class="hero">
    <div class="container hero-inner">
      <div>
        <span class="eyebrow" data-i18n="hero.eyebrow"></span>
        <h1 data-i18n="hero.title"></h1>
        <p class="lead" data-i18n="hero.lead"></p>
        <div class="hero-actions">
          <a href="news.html" class="btn btn-primary" data-i18n="hero.cta_primary"></a>
          <a href="reviews.html" class="btn btn-ghost" data-i18n="hero.cta_secondary"></a>
        </div>
        <div class="hero-stats">
          <div class="stat"><b data-i18n="hero.stat1_num"></b><span data-i18n="hero.stat1_label"></span></div>
          <div class="stat"><b data-i18n="hero.stat2_num"></b><span data-i18n="hero.stat2_label"></span></div>
          <div class="stat"><b data-i18n="hero.stat3_num"></b><span data-i18n="hero.stat3_label"></span></div>
        </div>
      </div>
      <div class="hero-visual" aria-hidden="true">
        <svg viewBox="0 0 500 500" xmlns="http://www.w3.org/2000/svg">
          <defs><linearGradient id="heroGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#4d7fff"/><stop offset="55%" stop-color="#9d4dff"/><stop offset="100%" stop-color="#33e7ff"/></linearGradient></defs>
          <circle cx="250" cy="250" r="180" fill="none" stroke="url(#heroGrad)" stroke-width="1.5" opacity="0.35"/>
          <circle cx="250" cy="250" r="130" fill="none" stroke="url(#heroGrad)" stroke-width="1.5" opacity="0.5"/>
          <polygon points="250,90 380,320 120,320" fill="url(#heroGrad)" opacity="0.85"/>
          <polygon points="250,150 320,280 180,280" fill="#090909"/>
        </svg>
      </div>
    </div>
  </section>

  {pulse_divider()}

  <section class="tight">
    <div class="container">
      <div class="section-head">
        <div><span class="eyebrow" data-i18n="home.trending_eyebrow"></span><h2 data-i18n="home.trending_title"></h2></div>
        <div class="slider-controls">
          <button class="slider-btn prev" aria-label="Previous">{icon_svg('arrow-right')}</button>
          <button class="slider-btn next" aria-label="Next">{icon_svg('arrow-right')}</button>
        </div>
      </div>
      <div data-slider>
        <div class="slider-track-wrap"><div class="slider-track">{trending_cards}</div></div>
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head">
        <div><span class="eyebrow" data-i18n="home.latest_eyebrow"></span><h2 data-i18n="home.latest_title"></h2></div>
        <a href="news.html" class="btn btn-ghost btn-sm" data-i18n="home.latest_cta"></a>
      </div>
      <div class="grid grid-4">{latest_cards}</div>
    </div>
  </section>

  <section>
    <div class="container">
      <span class="eyebrow" data-i18n="home.featured_eyebrow"></span>
      <h2 data-i18n="home.featured_title" class="mb-4"></h2>
      <a href="reviews/{featured_review['slug']}.html" class="glass reveal" style="display:grid;grid-template-columns:1fr 1.2fr;overflow:hidden;">
        <img src="{featured_review['image']}" alt="{esc(featured_review['game'])}" style="width:100%;height:100%;object-fit:cover;">
        <div style="padding:var(--sp-6);">
          <span class="score-badge mb-3">{featured_review['score']}</span>
          <h3 style="font-size:1.6rem;margin-bottom:.5rem;">{esc(featured_review['game'])}</h3>
          <p class="mb-3">{esc(featured_review['platforms'])} &middot; {fmt_date(featured_review['releaseDate'])}</p>
          <span class="btn btn-primary btn-sm" data-i18n="meta.read_more"></span>
        </div>
      </a>
    </div>
  </section>

  <section>
    <div class="container">
      <span class="eyebrow" data-i18n="home.releases_eyebrow"></span>
      <h2 data-i18n="home.releases_title" class="mb-4"></h2>
      <div class="grid grid-3">{releases_cards}</div>
    </div>
  </section>

  <section>
    <div class="container">
      <span class="eyebrow" data-i18n="home.editors_eyebrow"></span>
      <h2 data-i18n="home.editors_title" class="mb-4"></h2>
      <div class="grid grid-4">{editors_cards}</div>
    </div>
  </section>

  <section>
    <div class="container">
      <span class="eyebrow" data-i18n="home.categories_eyebrow"></span>
      <h2 data-i18n="home.categories_title" class="mb-4"></h2>
      <div class="grid grid-4">{cat_grid}</div>
    </div>
  </section>

  <section>
    <div class="container">
      <span class="eyebrow" data-i18n="home.videos_eyebrow"></span>
      <h2 data-i18n="home.videos_title" class="mb-4"></h2>
      <div class="grid grid-3">{video_cards}</div>
    </div>
  </section>

  <section>
    <div class="container">
      <span class="eyebrow" data-i18n="home.community_eyebrow"></span>
      <h2 data-i18n="home.community_title" class="mb-4"></h2>
      <div class="grid grid-3">{community_cards}</div>
    </div>
  </section>

  <section class="game-section tight">
    <div class="container">
      <span class="eyebrow" data-i18n="home.game_eyebrow"></span>
      <h2 data-i18n="home.game_title" class="mb-4"></h2>
      <p class="mb-4" data-i18n="game.instructions" style="max-width:50ch;margin-inline:auto;"></p>
      <div class="game-frame">
        <div class="game-hud"><span><span data-i18n="game.score"></span>: <span data-score>0</span></span><span><span data-i18n="game.time"></span>: <span data-time>6.0s</span></span></div>
        <canvas></canvas>
        <div class="game-start-overlay">
          <h3 data-i18n="game.title"></h3>
          <button class="btn btn-primary game-start-btn" data-i18n="game.start"></button>
        </div>
        <div class="game-result-overlay">
          <h3 data-i18n="game.result_title"></h3>
          <p data-i18n="game.result_lead"></p>
          <p><span data-i18n="game.final_score_label"></span>: <strong data-final-score>0</strong></p>
          <div class="flex gap-3" style="justify-content:center;flex-wrap:wrap;">
            <button class="btn btn-ghost btn-sm" data-play-again data-i18n="game.play_again"></button>
            <a class="btn btn-primary btn-sm" data-game-cta data-i18n="game.explore_cta" href="news.html"></a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="tight">
    <div class="container">
      <div class="newsletter reveal">
        <div>
          <span class="eyebrow" data-i18n="newsletter.eyebrow"></span>
          <h3 data-i18n="newsletter.title"></h3>
          <p data-i18n="newsletter.lead"></p>
        </div>
        <form class="newsletter-form">
          <input type="email" required data-i18n-placeholder="newsletter.placeholder" placeholder="you@email.com" aria-label="Email">
          <button type="submit" class="btn btn-primary" data-i18n="newsletter.cta"></button>
        </form>
      </div>
      <p class="form-status" style="text-align:center;margin-top:1rem;"></p>
    </div>
  </section>

</main>
{footer(depth)}
<script src="{P}assets/js/minigame.js"></script>
"""
    write("index.html", body)

# ---------------------------------------------------------------------------
# GENERIC LISTING PAGE (news, esports, releases-as-listing not needed separately)
# ---------------------------------------------------------------------------
def build_listing(filename, title, description, eyebrow_key, title_key, filter_cats, active_nav):
    depth = 0
    items = [a for a in ARTICLES if a["category"] in filter_cats] if filter_cats else ARTICLES
    chips = "".join(f'<button class="filter-chip{" active" if c=="all" else ""}" data-cat="{c}" data-i18n="categories.{c}"></button>'
                     for c in (["all"] + (filter_cats if filter_cats else CATEGORIES)))
    cards = "".join(article_card(a, depth) for a in items)
    schema = {"@context":"https://schema.org","@type":"CollectionPage","name":title,"url":f"{SITE_URL}/{filename}"}
    body = f"""{head(title, description, filename, depth=0, schema=schema)}
{header(depth, active_nav)}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), (title_key, None)])}
      <span class="eyebrow" data-i18n="{eyebrow_key}"></span>
      <h1 data-i18n="{title_key}"></h1>
    </div>
  </section>
  <section class="tight">
    <div class="container">
      <div class="filter-bar" data-filter-bar=".article-grid .card">{chips}</div>
      <div class="grid grid-4 article-grid">{cards}</div>
    </div>
  </section>
</main>
{footer(depth)}
"""
    write(filename, body)

# ---------------------------------------------------------------------------
# REVIEWS LISTING
# ---------------------------------------------------------------------------
def build_reviews_listing():
    depth = 0
    cards = "".join(review_card(r, depth) for r in REVIEWS)
    schema = {"@context":"https://schema.org","@type":"CollectionPage","name":"Reviews","url":f"{SITE_URL}/reviews.html"}
    body = f"""{head("Game Reviews — GamePulse PH", "In-depth, honest reviews of the latest PC and console games.", "reviews.html", depth=0, schema=schema)}
{header(depth, "reviews")}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), ("nav.reviews", None)])}
      <span class="eyebrow" data-i18n="home.featured_eyebrow"></span>
      <h1 data-i18n="nav.reviews"></h1>
    </div>
  </section>
  <section class="tight">
    <div class="container">
      <div class="grid grid-3">{cards}</div>
    </div>
  </section>
</main>
{footer(depth)}
"""
    write("reviews.html", body)

# ---------------------------------------------------------------------------
# GUIDES / VIDEOS / COMMUNITY simple content pages
# ---------------------------------------------------------------------------
def build_guides():
    depth = 0
    guides = [
        ("Beginner's Guide to Ranked Play", "How to climb without tilting: draft priorities, comms, and mindset."),
        ("Building a Budget Gaming PC in 2026", "Component picks that maximize frame rates without draining your wallet."),
        ("Getting Started in Mobile Esports", "From scrims to sanctioned tournaments — a roadmap for aspiring pros."),
        ("Optimizing Your Console Settings for Competitive Play", "Display, audio, and control tweaks that give you a real edge."),
        ("A Newcomer's Guide to PH Esports Leagues", "Which leagues to follow, when they run, and how brackets work."),
        ("Setting Up Your First Streaming Channel", "Hardware, software, and scheduling tips for aspiring streamers."),
    ]
    cards = "".join(f"""<div class="card reveal">
      <div class="card-body">
        <span class="tag blue" data-i18n="categories.news"></span>
        <h3>{esc(t)}</h3><p>{esc(d)}</p>
      </div>
    </div>""" for t, d in guides)
    body = f"""{head("Guides — GamePulse PH", "Practical gaming guides for PC, console, and mobile players.", "guides.html", depth=0)}
{header(depth, "guides")}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), ("nav.guides", None)])}
      <span class="eyebrow" data-i18n="home.categories_eyebrow"></span>
      <h1 data-i18n="nav.guides"></h1>
    </div>
  </section>
  <section class="tight"><div class="container"><div class="grid grid-3">{cards}</div></div></section>
</main>
{footer(depth)}
"""
    write("guides.html", body)

def build_videos():
    depth = 0
    videos = [
        ("Top 10 Esports Moments This Month", "The clutch plays, the upsets, the moments PH fans are still talking about."),
        ("Hardware Corner: Budget Builds That Actually Perform", "We test three sub-40k builds against the latest AAA releases."),
        ("Behind the Scenes: Manila Games Festival", "A look at what it takes to put on the country's biggest gaming expo."),
        ("Reviewing Starforge Horizon in 10 Minutes", "Our full review, condensed into a quick watch."),
        ("Pro Player Interview: Life Inside an MLBB Bootcamp", "A day in the life of a professional Mobile Legends roster."),
        ("Retro Corner: Revisiting PH LAN Culture of the 2000s", "A nostalgic look back at where competitive gaming in the country began."),
    ]
    cards = "".join(f"""<div class="card reveal">
      <div class="card-media" style="display:flex;align-items:center;justify-content:center;background:var(--surface-2);">
        <span style="width:56px;height:56px;border-radius:50%;background:var(--grad-main);display:flex;align-items:center;justify-content:center;">{icon_svg('play')}</span>
      </div>
      <div class="card-body"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>
    </div>""" for t, d in videos)
    body = f"""{head("Videos — GamePulse PH", "Watch gaming highlights, reviews, and behind-the-scenes features.", "videos.html", depth=0)}
{header(depth, "videos")}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), ("nav.videos", None)])}
      <span class="eyebrow" data-i18n="home.videos_eyebrow"></span>
      <h1 data-i18n="nav.videos"></h1>
    </div>
  </section>
  <section class="tight"><div class="container"><div class="grid grid-3">{cards}</div></div></section>
</main>
{footer(depth)}
"""
    write("videos.html", body)

def build_community():
    depth = 0
    items = [a for a in ARTICLES if a["category"] == "community"]
    cards = "".join(article_card(a, depth) for a in items)
    body = f"""{head("Community — GamePulse PH", "Stories from the Filipino gaming community: modders, guilds, and grassroots events.", "community.html", depth=0)}
{header(depth, "community")}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), ("nav.community", None)])}
      <span class="eyebrow" data-i18n="home.community_eyebrow"></span>
      <h1 data-i18n="nav.community"></h1>
    </div>
  </section>
  <section class="tight"><div class="container"><div class="grid grid-3">{cards}</div></div></section>
</main>
{footer(depth)}
"""
    write("community.html", body)

# ---------------------------------------------------------------------------
# ABOUT / CONTACT / PRIVACY / TERMS / 404
# ---------------------------------------------------------------------------
def build_about():
    depth = 0
    body = f"""{head("About Us — GamePulse PH", "Learn about GamePulse PH, a fictional gaming news and culture publication.", "about.html", depth=0)}
{header(depth, "about")}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), ("nav.about", None)])}
      <h1 data-i18n="nav.about"></h1>
    </div>
  </section>
  <section class="tight">
    <div class="container" style="max-width:820px;">
      <p class="mb-3">GamePulse PH is a gaming news and culture publication built for players across the Philippines. We cover PC, console, and mobile gaming, competitive esports, hardware, and the communities that make up the local scene.</p>
      <p class="mb-3">Our team is spread across Manila, Cebu, and Davao, and we work with contributors who play, compete, and build alongside the readers we cover.</p>
      <p>This site is a fictional demo brand created to showcase web design and development work. All articles, reviews, and staff are for demonstration purposes.</p>
    </div>
  </section>
</main>
{footer(depth)}
"""
    write("about.html", body)

def build_contact():
    depth = 0
    body = f"""{head("Contact — GamePulse PH", "Get in touch with the GamePulse PH team.", "contact.html", depth=0)}
{header(depth, "contact")}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), ("nav.contact", None)])}
      <h1 data-i18n="contact.title"></h1>
      <p data-i18n="contact.lead" style="max-width:50ch;"></p>
    </div>
  </section>
  <section class="tight">
    <div class="container" style="max-width:640px;">
      <form id="contact-form">
        <div class="form-field"><label data-i18n="contact.name"></label><input type="text" name="name" required></div>
        <div class="form-field"><label data-i18n="contact.email"></label><input type="email" name="email" required></div>
        <div class="form-field"><label data-i18n="contact.subject"></label><input type="text" name="subject"></div>
        <div class="form-field"><label data-i18n="contact.message"></label><textarea name="message" required></textarea></div>
        <button type="submit" class="btn btn-primary btn-block" data-i18n="contact.submit"></button>
        <p class="form-status" id="contact-status"></p>
      </form>
    </div>
  </section>
</main>
{footer(depth)}
"""
    write("contact.html", body)

def build_legal(filename, title, active, heading_key, paragraphs):
    depth = 0
    content = "".join(f'<p class="mb-3">{p}</p>' for p in paragraphs)
    body = f"""{head(f"{title} — GamePulse PH", f"{title} for GamePulse PH.", filename, depth=0)}
{header(depth, active)}
<main id="main" class="page-transition">
  <section class="page-hero tight">
    <div class="container">
      {breadcrumb(0, [("nav.home","index.html"), (title, None)])}
      <h1>{title}</h1>
    </div>
  </section>
  <section class="tight"><div class="container" style="max-width:780px;">{content}</div></section>
</main>
{footer(depth)}
"""
    write(filename, body)

def build_404():
    depth = 0
    body = f"""{head("Signal Lost — GamePulse PH", "The page you're looking for could not be found.", "404.html", depth=0)}
{header(depth, "")}
<main id="main" class="page-transition">
  <div class="error-page">
    <span class="code gradient-text">404</span>
    <h1 data-i18n="404.title" class="mb-2"></h1>
    <p data-i18n="404.lead" class="mb-4" style="max-width:44ch;"></p>
    <a href="index.html" class="btn btn-primary" data-i18n="404.cta"></a>
  </div>
</main>
{footer(depth)}
"""
    write("404.html", body)

# ---------------------------------------------------------------------------
# ARTICLE DETAIL PAGES
# ---------------------------------------------------------------------------
def article_body_paragraphs(a):
    return [
        f"{a['summary']}",
        f"Industry watchers say the timing lines up with broader shifts across the {a['categoryLabel'].lower()} space this quarter, with several studios and publishers adjusting their roadmaps in response to player feedback and market conditions.",
        "For Filipino players specifically, the development is likely to influence how local communities plan around updates, tournaments, and content schedules in the coming weeks. Community discussion across forums and social channels has been active since the news broke.",
        "GamePulse PH will continue to track developments and update this story as more official details are confirmed."
    ]

def build_article(a):
    depth = 1
    related = [x for x in ARTICLES if x["category"] == a["category"] and x["id"] != a["id"]][:3]
    related_cards = "".join(article_card(x, depth) for x in related)
    paragraphs = "".join(f'<p class="mb-3">{esc(p)}</p>' for p in article_body_paragraphs(a))
    schema = {
        "@context": "https://schema.org", "@type": "NewsArticle",
        "headline": a["title"], "datePublished": a["date"], "author": {"@type":"Person","name": a["author"]},
        "publisher": {"@type":"Organization","name":"GamePulse PH"}, "description": a["summary"]
    }
    body = f"""{head(f"{a['title']} — GamePulse PH", a['summary'], f"articles/{a['slug']}.html", og_image=a['image'], depth=1, page_type="article", schema=schema)}
{header(depth, a["category"] if a["category"] in [n[2] for n in NAV_ITEMS] else "news")}
<main id="main" class="page-transition">
  <article>
    <section class="page-hero tight">
      <div class="container" style="max-width:780px;">
        {breadcrumb(1, [("nav.home","index.html"), ("nav.news","news.html"), (a["title"], None)])}
        <span class="tag {CAT_TAG_CLASS[a['category']]}" data-i18n="categories.{a['category']}"></span>
        <h1 class="mt-2 mb-3">{esc(a['title'])}</h1>
        <div class="meta-row mb-4">
          <span class="meta-item"><span data-i18n="meta.by"></span> {esc(a['author'])}</span>
          <span class="meta-item">{icon_svg('calendar')} {fmt_date(a['date'])}</span>
          <span class="meta-item">{icon_svg('clock')} {a['readingTime']} <span data-i18n="meta.min_read"></span></span>
        </div>
      </div>
    </section>
    <section class="tight">
      <div class="container" style="max-width:780px;">
        <img src="../{a['image']}" alt="{esc(a['title'])}" style="border-radius:var(--radius-lg);margin-bottom:var(--sp-5);width:100%;">
        {paragraphs}
      </div>
    </section>
  </article>
  <section class="tight">
    <div class="container">
      <h2 class="mb-4" data-i18n="meta.related"></h2>
      <div class="grid grid-3">{related_cards}</div>
    </div>
  </section>
</main>
{footer(depth)}
"""
    write(f"articles/{a['slug']}.html", body)

# ---------------------------------------------------------------------------
# REVIEW DETAIL PAGES
# ---------------------------------------------------------------------------
def build_review(r):
    depth = 1
    pros = "".join(f"<li>{esc(p)}</li>" for p in r["pros"])
    cons = "".join(f"<li>{esc(c)}</li>" for c in r["cons"])
    others = [x for x in REVIEWS if x["id"] != r["id"]][:3]
    other_cards = "".join(review_card(x, depth) for x in others)
    schema = {
        "@context":"https://schema.org","@type":"Review",
        "itemReviewed": {"@type":"VideoGame","name": r["game"]},
        "reviewRating": {"@type":"Rating","ratingValue": r["score"], "bestRating": 10},
        "author": {"@type":"Person","name": r["reviewer"]}, "datePublished": r["releaseDate"]
    }
    body = f"""{head(f"{r['game']} Review — GamePulse PH", f"Our full review of {r['game']}: pros, cons, and final score.", f"reviews/{r['slug']}.html", og_image=r['image'], depth=1, page_type="article", schema=schema)}
{header(depth, "reviews")}
<main id="main" class="page-transition">
  <article>
    <section class="page-hero tight">
      <div class="container" style="max-width:820px;">
        {breadcrumb(1, [("nav.home","index.html"), ("nav.reviews","reviews.html"), (r["game"], None)])}
        <div class="flex gap-4 mb-3">
          <h1>{esc(r['game'])}</h1>
          <span class="score-badge">{r['score']}</span>
        </div>
        <div class="meta-row mb-4">
          <span class="meta-item"><span data-i18n="meta.platforms"></span>: {esc(r['platforms'])}</span>
          <span class="meta-item">{icon_svg('calendar')} <span data-i18n="meta.release_date"></span>: {fmt_date(r['releaseDate'])}</span>
          <span class="meta-item"><span data-i18n="meta.by"></span> {esc(r['reviewer'])}</span>
        </div>
      </div>
    </section>
    <section class="tight">
      <div class="container" style="max-width:820px;">
        <img src="../{r['image']}" alt="{esc(r['game'])}" style="border-radius:var(--radius-lg);margin-bottom:var(--sp-5);width:100%;">
        <p class="mb-4">{esc(r['game'])} arrives as one of this season's most talked-about releases, and after extensive time with the full game, it largely lives up to the anticipation while leaving a few rough edges for a future patch to smooth over.</p>
        <div class="pros-cons mb-4">
          <div class="pros"><h4 data-i18n="meta.pros"></h4><ul>{pros}</ul></div>
          <div class="cons"><h4 data-i18n="meta.cons"></h4><ul>{cons}</ul></div>
        </div>
        <p>Overall, {esc(r['game'])} earns a score of <strong>{r['score']}/10</strong> from GamePulse PH, recommended for players who prioritize the strengths noted above.</p>
      </div>
    </section>
  </article>
  <section class="tight">
    <div class="container">
      <h2 class="mb-4" data-i18n="meta.related"></h2>
      <div class="grid grid-3">{other_cards}</div>
    </div>
  </section>
</main>
{footer(depth)}
"""
    write(f"reviews/{r['slug']}.html", body)

# ---------------------------------------------------------------------------
# SEO FILES
# ---------------------------------------------------------------------------
def build_seo():
    urls = ["index.html","news.html","reviews.html","esports.html","releases.html","guides.html",
            "community.html","videos.html","about.html","contact.html","privacy.html","terms.html"]
    urls += [f"articles/{a['slug']}.html" for a in ARTICLES]
    urls += [f"reviews/{r['slug']}.html" for r in REVIEWS]
    now = datetime.date.today().isoformat()
    entries = "".join(f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{now}</lastmod></url>\n" for u in urls)
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}</urlset>
"""
    write("sitemap.xml", sitemap)

    robots = f"""User-agent: *
Allow: /
Sitemap: {SITE_URL}/sitemap.xml
"""
    write("robots.txt", robots)

    manifest = {
        "name": "GamePulse PH", "short_name": "GamePulse", "description": "Stay Ahead. Play Smarter.",
        "start_url": "/index.html", "display": "standalone", "background_color": "#090909", "theme_color": "#090909",
        "icons": [{"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]
    }
    write("manifest.json", json.dumps(manifest, indent=2))

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    build_home()
    build_listing("news.html", "Latest News — GamePulse PH", "Breaking video game news from the Philippines and around the world.", "home.latest_eyebrow", "nav.news", None, "news")
    build_listing("esports.html", "Esports — GamePulse PH", "Esports coverage: results, rosters, and regional league news.", "home.trending_eyebrow", "nav.esports", ["esports"], "esports")
    build_listing("releases.html", "Upcoming Releases — GamePulse PH", "Confirmed release dates and announcements for upcoming games.", "home.releases_eyebrow", "nav.releases", ["releases"], "releases")
    build_reviews_listing()
    build_guides()
    build_videos()
    build_community()
    build_about()
    build_contact()
    build_legal("privacy.html", "Privacy Policy", "", "Privacy Policy", [
        "GamePulse PH (\"we\", \"our\", \"us\") respects your privacy. This fictional demo policy outlines, for illustrative purposes, how a site like this would typically handle visitor information.",
        "Information collected: basic analytics data such as pages visited and general location may be collected to understand readership trends. Newsletter subscriptions, if enabled, would store only the email address provided.",
        "We do not sell personal information to third parties. Any cookies used are limited to functional purposes such as remembering your language preference.",
        "This is a demonstration document only and does not reflect an active data collection practice, as this site is a fictional portfolio project."
    ])
    build_legal("terms.html", "Terms of Service", "", "Terms of Service", [
        "By accessing GamePulse PH, you agree to use the site for lawful purposes only and not to reproduce or redistribute its content without permission.",
        "Content on this site, including articles and reviews, is provided for informational and entertainment purposes. GamePulse PH makes reasonable efforts toward accuracy but cannot guarantee it.",
        "This is a fictional demo brand created for portfolio and demonstration purposes; these terms are illustrative and not a binding legal agreement."
    ])
    build_404()
    for a in ARTICLES:
        build_article(a)
    for r in REVIEWS:
        build_review(r)
    build_seo()
    print("Build complete.")
