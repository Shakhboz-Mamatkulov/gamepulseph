#!/usr/bin/env python3
import json, os, random, math

random.seed(7)

ROOT = "/home/claude/gamepulse"
IMG_ARTICLES = f"{ROOT}/assets/img/articles"
IMG_REVIEWS = f"{ROOT}/assets/img/reviews"
IMG_LOGO = f"{ROOT}/assets/img/logo"
IMG_ICONS = f"{ROOT}/assets/img/icons"

CAT_COLORS = {
    "pc": ("#4D7FFF", "#33E7FF"),
    "console": ("#9D4DFF", "#4D7FFF"),
    "mobile": ("#33E7FF", "#9D4DFF"),
    "esports": ("#FF4D6D", "#9D4DFF"),
    "hardware": ("#4D7FFF", "#00FFA3"),
    "reviews": ("#FFC24D", "#FF4D6D"),
    "releases": ("#33E7FF", "#4D7FFF"),
    "events": ("#9D4DFF", "#FF4D6D"),
    "community": ("#00FFA3", "#33E7FF"),
    "news": ("#4D7FFF", "#9D4DFF"),
}

def poly_points(cx, cy, r, sides, rot=0):
    pts = []
    for i in range(sides):
        a = rot + i * (2 * math.pi / sides)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def article_svg(seed_id, c1, c2):
    random.seed(seed_id)
    w, h = 640, 360
    shapes = []
    grad_id = f"g{seed_id}"
    shapes.append(f'<defs><linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="100%">'
                  f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient>'
                  f'<radialGradient id="glow{seed_id}" cx="50%" cy="50%" r="60%">'
                  f'<stop offset="0%" stop-color="{c1}" stop-opacity="0.35"/>'
                  f'<stop offset="100%" stop-color="{c1}" stop-opacity="0"/></radialGradient></defs>')
    shapes.append(f'<rect width="{w}" height="{h}" fill="#0d0d10"/>')
    shapes.append(f'<circle cx="{random.randint(100,540)}" cy="{random.randint(60,300)}" r="180" fill="url(#glow{seed_id})"/>')
    # hex grid accent
    for i in range(5):
        cx = random.randint(40, w-40)
        cy = random.randint(40, h-40)
        r = random.randint(30, 90)
        rot = random.random() * math.pi
        opacity = round(random.uniform(0.08, 0.22), 2)
        shapes.append(f'<polygon points="{poly_points(cx,cy,r,6,rot)}" fill="none" stroke="url(#{grad_id})" stroke-width="1.5" opacity="{opacity}"/>')
    # central emblem: triangle/diamond cluster
    cx, cy = w/2, h/2
    shapes.append(f'<polygon points="{poly_points(cx,cy,70,3,-math.pi/2)}" fill="url(#{grad_id})" opacity="0.85"/>')
    shapes.append(f'<polygon points="{poly_points(cx,cy,40,3,math.pi/2)}" fill="#0d0d10" opacity="0.9"/>')
    # scanlines
    for y in range(0, h, 6):
        shapes.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="#ffffff" stroke-opacity="0.015"/>')
    svg = f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{"".join(shapes)}</svg>'
    return svg

def review_svg(seed_id, c1, c2, score):
    random.seed(seed_id + 1000)
    w, h = 640, 480
    grad_id = f"rg{seed_id}"
    shapes = [f'<defs><linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="100%">'
              f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient></defs>']
    shapes.append(f'<rect width="{w}" height="{h}" fill="#0d0d10"/>')
    for i in range(8):
        cx, cy = random.randint(0,w), random.randint(0,h)
        r = random.randint(20,70)
        shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{grad_id})" opacity="{round(random.uniform(0.04,0.12),2)}"/>')
    cx, cy = w/2, h/2 - 20
    shapes.append(f'<polygon points="{poly_points(cx,cy,100,6,math.pi/6)}" fill="none" stroke="url(#{grad_id})" stroke-width="2.5" opacity="0.7"/>')
    shapes.append(f'<polygon points="{poly_points(cx,cy,60,6,math.pi/6)}" fill="url(#{grad_id})" opacity="0.9"/>')
    shapes.append(f'<text x="{cx}" y="{cy+16}" font-family="monospace" font-size="42" fill="#0d0d10" text-anchor="middle" font-weight="bold">{score}</text>')
    svg = f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{"".join(shapes)}</svg>'
    return svg

def logo_svg():
    svg = '''<svg viewBox="0 0 240 60" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="logoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="#4D7FFF"/><stop offset="55%" stop-color="#9D4DFF"/><stop offset="100%" stop-color="#33E7FF"/>
</linearGradient>
</defs>
<g>
<path d="M6 30 L14 30 L18 14 L24 46 L30 22 L34 30 L44 30" fill="none" stroke="url(#logoGrad)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="6" cy="30" r="3" fill="#33E7FF"/>
<circle cx="44" cy="30" r="3" fill="#4D7FFF"/>
</g>
<text x="54" y="38" font-family="'Chakra Petch', 'Arial Narrow', sans-serif" font-size="26" font-weight="700" fill="#F5F5F7" letter-spacing="0.5">GamePulse</text>
<text x="54" y="38" font-family="'Chakra Petch', 'Arial Narrow', sans-serif" font-size="26" font-weight="700" fill="url(#logoGrad)" letter-spacing="0.5" opacity="0.001">GamePulse</text>
<text x="205" y="24" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" fill="#0d0d10">PH</text>
<rect x="199" y="10" width="30" height="18" rx="4" fill="url(#logoGrad)"/>
<text x="205" y="24" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" fill="#0d0d10">PH</text>
</svg>'''
    return svg

def favicon_svg():
    svg = '''<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="favGrad" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="#4D7FFF"/><stop offset="55%" stop-color="#9D4DFF"/><stop offset="100%" stop-color="#33E7FF"/>
</linearGradient>
</defs>
<rect width="64" height="64" rx="14" fill="#090909"/>
<path d="M12 34 L20 34 L25 16 L32 48 L39 22 L44 34 L52 34" fill="none" stroke="url(#favGrad)" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''
    return svg

def og_image_svg():
    svg = '''<svg viewBox="0 0 1200 630" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="ogGrad" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="#4D7FFF"/><stop offset="55%" stop-color="#9D4DFF"/><stop offset="100%" stop-color="#33E7FF"/>
</linearGradient>
<radialGradient id="ogGlow" cx="30%" cy="40%" r="60%">
<stop offset="0%" stop-color="#4D7FFF" stop-opacity="0.35"/><stop offset="100%" stop-color="#4D7FFF" stop-opacity="0"/>
</radialGradient>
</defs>
<rect width="1200" height="630" fill="#090909"/>
<circle cx="360" cy="260" r="420" fill="url(#ogGlow)"/>
<path d="M180 340 L230 340 L270 200 L340 460 L410 260 L460 340 L560 340" fill="none" stroke="url(#ogGrad)" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<text x="180" y="480" font-family="'Chakra Petch', Arial, sans-serif" font-size="72" font-weight="800" fill="#F5F5F7">GamePulse PH</text>
<text x="180" y="530" font-family="'Inter', Arial, sans-serif" font-size="30" fill="#9aa0ac">Stay Ahead. Play Smarter.</text>
</svg>'''
    return svg

def icon_svg(name, path_d):
    return f'<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path_d}</svg>'

ICONS = {
 "search": '<circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
 "menu": '<line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/>',
 "close": '<line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15 15"/>',
 "arrow-right": '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><line x1="3" y1="12" x2="21" y2="12"/><path d="M12 3a15 15 0 0 1 0 18a15 15 0 0 1 0-18"/>',
 "trophy": '<path d="M6 4h12v4a6 6 0 0 1-12 0V4z"/><path d="M6 5H3a3 3 0 0 0 3 4"/><path d="M18 5h3a3 3 0 0 1-3 4"/><line x1="12" y1="14" x2="12" y2="18"/><path d="M8 21h8"/><path d="M9 18h6l1 3H8z"/>',
 "cpu": '<rect x="6" y="6" width="12" height="12" rx="1"/><rect x="9" y="9" width="6" height="6"/><line x1="12" y1="1" x2="12" y2="4"/><line x1="12" y1="20" x2="12" y2="23"/><line x1="1" y1="12" x2="4" y2="12"/><line x1="20" y1="12" x2="23" y2="12"/>',
 "star": '<polygon points="12 2 15 9 22 9.5 17 14.5 18.5 22 12 18 5.5 22 7 14.5 2 9.5 9 9 12 2"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
 "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 "play": '<polygon points="6 3 20 12 6 21 6 3"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><polyline points="2 6 12 13 22 6"/>',
 "chevron-down": '<polyline points="6 9 12 15 18 9"/>',
 "facebook": '<path d="M14 9h3V6h-3a4 4 0 0 0-4 4v2H8v3h2v6h3v-6h3l1-3h-4v-2a1 1 0 0 1 1-1z"/>',
 "twitter": '<path d="M22 5.9c-.7.3-1.5.6-2.3.7a4 4 0 0 0 1.8-2.2 8 8 0 0 1-2.5 1 4 4 0 0 0-6.9 3.6A11.4 11.4 0 0 1 3.7 4.7a4 4 0 0 0 1.2 5.3 4 4 0 0 1-1.8-.5v.1a4 4 0 0 0 3.2 3.9 4 4 0 0 1-1.8.1 4 4 0 0 0 3.7 2.8A8 8 0 0 1 2 17.6a11.3 11.3 0 0 0 6.1 1.8c7.3 0 11.3-6.1 11.3-11.3v-.5A8 8 0 0 0 22 5.9z"/>',
 "youtube": '<rect x="2" y="5" width="20" height="14" rx="3"/><polygon points="10 9 16 12 10 15 10 9"/>',
 "discord": '<path d="M9 12h.01M15 12h.01M8 6.5c3.5-1 4.5-1 8 0M6 8c-2 3.5-2.5 6.5-2 9.5 2 1.5 4 2.3 6 2.5l1-2M18 8c2 3.5 2.5 6.5 2 9.5-2 1.5-4 2.3-6 2.5l-1-2"/>',
}

def main():
    with open(f"{ROOT}/data_articles.json") as f:
        articles = json.load(f)
    with open(f"{ROOT}/data_reviews.json") as f:
        reviews = json.load(f)

    for a in articles:
        c1, c2 = CAT_COLORS.get(a["category"], ("#4D7FFF","#9D4DFF"))
        svg = article_svg(int(a["id"][1:]), c1, c2)
        with open(f"{IMG_ARTICLES}/{a['id']}.svg", "w") as f:
            f.write(svg)

    for r in reviews:
        c1, c2 = CAT_COLORS["reviews"]
        svg = review_svg(int(r["id"][1:]), c1, c2, r["score"])
        with open(f"{IMG_REVIEWS}/{r['id']}.svg", "w") as f:
            f.write(svg)

    with open(f"{IMG_LOGO}/logo.svg", "w") as f:
        f.write(logo_svg())
    with open(f"{ROOT}/favicon.svg", "w") as f:
        f.write(favicon_svg())
    with open(f"{ROOT}/assets/img/og-image.svg", "w") as f:
        f.write(og_image_svg())

    for name, path_d in ICONS.items():
        with open(f"{IMG_ICONS}/{name}.svg", "w") as f:
            f.write(icon_svg(name, path_d))

    print(f"Generated {len(articles)} article SVGs, {len(reviews)} review SVGs, logo, favicon, og-image, {len(ICONS)} icons")

if __name__ == "__main__":
    main()
