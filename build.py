#!/usr/bin/env python3
"""Builds the Adwam landing page in every language from src/i18n/<lang>.json.

    python3 build.py

Writes index.html (en), ar/index.html, uk/index.html and sitemap.xml.
Never hand-edit those; edit src/i18n, assets/ or this file and rebuild.
privacy/, terms/, delete-data/, config.json and style.css are hand-written and stay as they are.
"""
import json
from datetime import date
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://yondaime0.github.io/qindeel-site"  # change when the site moves to its own domain
PLAY = "https://play.google.com/store/apps/details?id=com.yondaime.qindeel"
LANGS = {  # code: (folder, switcher label, full name, og locale)
    "en": ("", "EN", "English", "en_US"),
    "ar": ("ar/", "العربية", "العربية", "ar_AR"),
    "uk": ("uk/", "UK", "Українська", "uk_UA"),
}

# The Adwam mark: five prayer segments around a flame (same geometry as the app icon).
LANTERN = (
    '<svg class="lantern" width="{w}" height="{w}" viewBox="0 0 1024 1024" fill="none" aria-hidden="true">'
    '<path d="M558.9 215.7 A300 300 0 0 1 779.3 375.8" stroke="#2F9C8C" stroke-width="64" stroke-linecap="round"/>'
    '<path d="M808.3 465.1 A300 300 0 0 1 724.1 724.1" stroke="#2F9C8C" stroke-width="64" stroke-linecap="round"/>'
    '<path d="M648.2 779.3 A300 300 0 0 1 375.8 779.3" stroke="#2F9C8C" stroke-width="64" stroke-linecap="round"/>'
    '<path d="M299.9 724.1 A300 300 0 0 1 215.7 465.1" stroke="#2F9C8C" stroke-width="64" stroke-linecap="round"/>'
    '<path d="M244.7 375.8 A300 300 0 0 1 465.1 215.7" stroke="#F2B544" stroke-width="64" stroke-linecap="round"/>'
    '<path transform="translate(512 555) scale(1.15)" d="M0 -150 C38 -92 80 -52 80 8 A80 80 0 0 1 -80 8 C-80 -52 -38 -92 0 -150 Z" fill="#F2B544"/>'
    '<path transform="translate(512 600) scale(.55)" d="M0 -150 C38 -92 80 -52 80 8 A80 80 0 0 1 -80 8 C-80 -52 -38 -92 0 -150 Z" fill="#FFF3D6"/></svg>'
)
CHECK = (
    '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" aria-hidden="true"><circle cx="11" cy="11" r="10" fill="#F2B544"/>'
    '<path d="m6.5 11.3 3 3 6-6.5" stroke="#1C1404" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
)
PLAY_ICON = (
    '<svg width="26" height="28" viewBox="0 0 26 28" aria-hidden="true">'
    '<path d="M2 2.5v23a1.5 1.5 0 0 0 2.3 1.3L24 15.3a1.5 1.5 0 0 0 0-2.6L4.3 1.2A1.5 1.5 0 0 0 2 2.5Z" fill="#1C1404"/></svg>'
)


def url(lang):
    return f"{SITE}/{LANGS[lang][0]}"


def arc(t, rtl):
    """The sun's path with the five prayers; mirrored for RTL so the day still reads in text direction."""
    mx = (lambda x: 1152 - x) if rtl else (lambda x: x)
    pts = [(120, 193, 232), (460, 68, 110), (644, 54, 100), (930, 130, 172), (1060, 211, 190)]
    out = [
        f'<svg viewBox="0 0 1152 300" role="img" aria-label="{e(t["arc_aria"])}">',
        '<path d="M36 250 Q576 -150 1116 250" fill="none" stroke="#2A3448" stroke-width="2" stroke-dasharray="3 9" stroke-linecap="round"/>',
        f'<path class="done" pathLength="1" d="M{mx(36)} 250 Q{mx(340)} 25 {mx(644)} 54" fill="none" stroke="#F2B544" stroke-width="2.5" stroke-linecap="round"/>',
        '<line x1="0" y1="250" x2="1152" y2="250" stroke="#2A3448"/>',
        f'<circle class="ping" cx="{mx(644)}" cy="54" r="15" fill="none" stroke="#F2B544" stroke-width="1.5"/>',
        '<g text-anchor="middle">',
    ]
    for i, (x, y, ly) in enumerate(pts):
        x = mx(x)
        if i < 2:
            dot, col = f'<circle cx="{x}" cy="{y}" r="9" fill="#F2B544"/>', "#EEF0F4"
        elif i == 2:
            dot = f'<circle cx="{x}" cy="{y}" r="15" fill="#0C1715" stroke="#F2B544" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="6" fill="#F2B544"/>'
            col = "#F2B544"
        else:
            dot, col = f'<circle cx="{x}" cy="{y}" r="9" fill="#0C1715" stroke="#6C7D77" stroke-width="2"/>', "#ABBAB4"
        out.append(
            f'{dot}<text x="{x}" y="{ly}" fill="{col}" font-size="19" font-weight="700">{e(t["prayers"][i])}</text>'
            f'<text class="part" x="{x}" y="282" fill="#8A93A5" font-size="15">{e(t["dayparts"][i])}</text>'
        )
    out.append("</g></svg>")
    return "".join(out)


def store(t):
    return (
        f'<a class="store" href="{PLAY}" rel="noopener">{PLAY_ICON}'
        f'<span><small>{e(t["gp_small"])}</small><b dir="ltr">Google Play</b></span></a>'
    )


def phone(lang, shot, alt, cls="", lazy=True, base=""):
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (
        f'<div class="phone {cls}"><img src="{base}assets/img/{lang}/{shot}.webp" width="600" height="1347" '
        f'alt="{e(alt)}"{load}></div>'
    )


def li(items):
    return "".join(f"<li>{e(x)}</li>" for x in items)


def page(lang, t):
    folder, _, _, og_locale = LANGS[lang]
    base = "../" if folder else "./"
    rtl = lang == "ar"
    fonts = (
        "family=Noto+Kufi+Arabic:wght@400;500;600;700&family=Manrope:wght@700"
        if rtl
        else "family=Unbounded:wght@500&family=Manrope:wght@400;500;600;700"
    )
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in LANGS)
    alternates += f'<link rel="alternate" hreflang="x-default" href="{url("en")}">'
    og_alt = "".join(
        f'<meta property="og:locale:alternate" content="{LANGS[l][3]}">\n' for l in LANGS if l != lang
    )
    ld = [
        {
            "@context": "https://schema.org",
            "@type": "MobileApplication",
            "name": "Adwam",
            "alternateName": ["أدوم", "Adwam: Prayer & Qada Tracker"],
            "operatingSystem": "Android",
            "applicationCategory": "LifestyleApplication",
            "description": t["meta_desc"],
            "url": url(lang),
            "installUrl": PLAY,
            "image": f"{SITE}/assets/img/og-{lang}.jpg",
            "inLanguage": ["en", "ar", "uk"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "inLanguage": lang,
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in t["faq"]
            ],
        },
    ]
    ld_html = "\n".join(
        '<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("</", "<\\/") + "</script>"
        for x in ld
    )
    anchors = ["tracker", "qada", "times", "privacy", "faq"]
    menu = "".join(f'<a href="#{a}">{e(x)}</a>' for a, x in zip(anchors, t["nav"]))

    def switch(full):
        out = []
        for l, (f, short, name, _) in LANGS.items():
            cur = ' aria-current="page"' if l == lang else ""
            out.append(f'<a href="{base}{f}" lang="{l}" hreflang="{l}"{cur}>{name if full else short}</a>')
        return "".join(out)

    checks = "".join(f"<li>{CHECK}<span>{e(x)}</span></li>" for x in t["t_list"])
    steps = "".join(f"<li><b>{i}</b>{e(x)}</li>" for i, x in enumerate(t["q_steps"], 1))
    cards = "".join(
        f'<article class="card reveal" style="--d:{i % 3 * 0.08:.2f}s"><h3>{e(h)}</h3><p>{e(p)}</p></article>'
        for i, (h, p) in enumerate(t["more"])
    )
    faq = "".join(f'<div class="reveal"><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in t["faq"])
    h1 = f'<span>{e(t["h1"][0])}</span><span>{e(t["h1"][1])}</span><span class="glow">{e(t["h1"][2])}</span>'

    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["meta_title"])}</title>
<meta name="description" content="{e(t["meta_desc"])}">
<link rel="canonical" href="{url(lang)}">
{alternates}
<meta name="theme-color" content="#0C1715">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Adwam">
<meta property="og:title" content="{e(t["meta_title"])}">
<meta property="og:description" content="{e(t["meta_desc"])}">
<meta property="og:url" content="{url(lang)}">
<meta property="og:image" content="{SITE}/assets/img/og-{lang}.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta property="og:image:alt" content="{e(t["og_alt"])}">
<meta property="og:locale" content="{og_locale}">
{og_alt}<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="{base}assets/img/icon-48.png">
<link rel="apple-touch-icon" href="{base}assets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<link rel="stylesheet" href="{base}assets/site.css">
<script>if('IntersectionObserver' in window)document.documentElement.classList.add('js')</script>
{ld_html}
</head>
<body>
<header class="wrap top">
<a class="logo" href="{base}{folder}">{LANTERN.format(w=26, h=34)}{e(t["name"])}</a>
<nav class="menu" aria-label="{e(t["nav_label"])}">{menu}</nav>
<nav class="langs" aria-label="{e(t["lang_label"])}">{switch(False)}</nav>
<a class="pill" href="{PLAY}" rel="noopener">{e(t["cta_short"])}</a>
</header>

<main>
<section class="wrap hero">
<div class="hero-copy">
<p class="kicker rise">{e(t["kicker"])}</p>
<h1 class="rise d1">{h1}</h1>
<p class="lead rise d2">{e(t["lead"])}</p>
<div class="cta-row rise d3">{store(t)}<span class="soon">{e(t["appstore"])}</span></div>
<ul class="chips rise d4">{li(t["chips"])}</ul>
</div>
<div class="hero-art"><div class="halo" aria-hidden="true"></div>{phone(lang, "today", t["alt_today"], lazy=False, base=base)}</div>
</section>

<section class="wrap arc">{arc(t, rtl)}<p class="reveal">{e(t["arc_text"])}</p></section>

<section id="tracker" class="band"><div class="wrap row">
<div class="art reveal">{phone(lang, "history", t["alt_history"], "md", base=base)}</div>
<div class="copy reveal" style="--d:.1s">
<p class="kicker">{e(t["t_kicker"])}</p>
<h2>{e(t["t_h2"])}</h2>
<p class="lead">{e(t["t_p"])}</p>
<ul class="checks">{checks}</ul>
</div>
</div></section>

<section id="qada"><div class="wrap row rev">
<div class="copy reveal">
<p class="kicker cool">{e(t["q_kicker"])}</p>
<h2>{e(t["q_h2"])}</h2>
<p class="lead">{e(t["q_p"])}</p>
<ol class="steps" style="margin:0;padding:0;list-style:none">{steps}</ol>
<p class="note">{e(t["q_note"])}</p>
</div>
<div class="art reveal" style="--d:.1s"><div class="halo cool" aria-hidden="true"></div>{phone(lang, "qada", t["alt_qada"], "md tilt", base=base)}</div>
</div></section>

<section id="times" class="band"><div class="wrap row">
<div class="art reveal">{phone(lang, "times", t["alt_times"], "sm", base=base)}{phone(lang, "qibla", t["alt_qibla"], "sm drop", base=base)}</div>
<div class="copy reveal" style="--d:.1s">
<p class="kicker">{e(t["p_kicker"])}</p>
<h2>{e(t["p_h2"])}</h2>
<p class="lead">{e(t["p_p"])}</p>
<ul class="tags">{li(t["methods"])}</ul>
</div>
</div></section>

<section class="wrap more">
<h2 class="reveal">{e(t["more_h2"])}</h2>
<div class="grid">{cards}</div>
</section>

<section id="privacy" class="wrap privacy"><div class="box reveal">
<div><p class="kicker">{e(t["pr_kicker"])}</p><h2>{e(t["pr_h2"])}</h2></div>
<ul>{li(t["pr_list"])}</ul>
</div></section>

<section id="pricing" class="wrap pricing">
<h2 class="reveal">{e(t["price_h2"])}</h2>
<p class="lead reveal">{e(t["price_sub"])}</p>
<div class="plans">
<div class="plan reveal"><h3>{e(t["free"])}</h3><div class="price"><b dir="ltr">$0</b></div><ul>{li(t["free_list"])}</ul></div>
<div class="plan pro reveal" style="--d:.1s"><h3>{e(t["pro"])}</h3><div class="price"><b dir="ltr">$14.99</b><span>{e(t["pro_tail"])}</span></div><ul>{li(t["pro_list"])}</ul><small>{e(t["pro_note"])}</small></div>
</div>
</section>

<section id="faq" class="band"><div class="faq">
<h2 class="reveal">{e(t["faq_h2"])}</h2>
{faq}
</div></section>

<section id="get" class="final"><div class="reveal">
{LANTERN.format(w=52, h=68)}
<h2>{e(t["final_h2"])}</h2>
<p>{e(t["final_p"])}</p>
{store(t)}
</div></section>
</main>

<footer><div class="wrap foot">
<div><b>{e(t["name"])}</b><span>{e(t["foot_tag"])}</span></div>
<nav aria-label="{e(t["legal_label"])}"><a href="{base}privacy/">{e(t["legal"][0])}</a><a href="{base}terms/">{e(t["legal"][1])}</a><a href="{base}delete-data/">{e(t["legal"][2])}</a></nav>
<nav aria-label="{e(t["lang_label"])}">{switch(True)}</nav>
</div></footer>
<script src="{base}assets/app.js" defer></script>
</body>
</html>
"""


def sitemap():
    today = date.today().isoformat()
    rows = []
    for lang in LANGS:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l)}"/>' for l in LANGS)
        rows.append(f"<url><loc>{url(lang)}</loc><lastmod>{today}</lastmod>{alts}</url>")
    for p in ("privacy/", "terms/", "delete-data/"):
        rows.append(f"<url><loc>{SITE}/{p}</loc></url>")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows)
        + "\n</urlset>\n"
    )


def main():
    for lang, (folder, *_) in LANGS.items():
        t = json.loads((ROOT / "src" / "i18n" / f"{lang}.json").read_text(encoding="utf-8"))
        out = ROOT / folder / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(lang, t), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print("wrote sitemap.xml")


if __name__ == "__main__":
    main()
