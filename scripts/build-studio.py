"""Generate studio landing and catalog pages. Run from the repository root."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://jjmeowstudios.com"
LANG = {
    "es": {
        "games": "Juegos", "apps": "Apps", "studio": "El estudio",
        "gamepath": "juegos", "apppath": "apps",
        "hero": "Creamos juegos", "accent": "y apps.",
        "intro": "JJ Meow Studios es un estudio indie que diseña y desarrolla juegos y aplicaciones móviles para iOS y Android.",
        "explore": "Explorar juegos", "exploreapps": "Explorar apps",
        "catalog": "Nuestro catálogo", "catalogdesc": "Descubre los proyectos del estudio.",
        "about": "Sobre el estudio", "aboutdesc": "Creamos productos móviles con identidad propia. Nuestro catálogo reúne juegos de lógica y aplicaciones de entretenimiento para iOS y Android.",
        "gamecopy": "Un juego de bloques y puzles con tres modos, combos y desafíos de lógica.",
        "appcopy": "Un reproductor IPTV para organizar listas M3U y Xtream Codes y explorar canales, películas y series.",
        "view": "Ver producto", "all": "Ver catálogo", "back": "Volver al estudio",
        "gameintro": "Juegos móviles desarrollados por JJ Meow Studios. Descubre nuestros juegos de bloques y lógica.",
        "appintro": "Aplicaciones móviles de JJ Meow Studios. Explora nuestras herramientas de entretenimiento para iOS y Android.",
        "desc": "Estudio indie de juegos y aplicaciones móviles para iOS y Android.",
        "mark": "Identidad del estudio", "game": "Juego de puzles", "app": "App de entretenimiento",
        "home": "Inicio", "skip": "Saltar al contenido"
    },
    "en": {
        "games": "Games", "apps": "Apps", "studio": "The studio",
        "gamepath": "games", "apppath": "apps",
        "hero": "We make games", "accent": "and apps.",
        "intro": "JJ Meow Studios is an independent studio designing and developing mobile games and apps for iOS and Android.",
        "explore": "Explore games", "exploreapps": "Explore apps",
        "catalog": "Our catalog", "catalogdesc": "Discover the studio's projects.",
        "about": "About the studio", "aboutdesc": "We create mobile products with their own identity. Our catalog brings together logic games and entertainment apps for iOS and Android.",
        "gamecopy": "A block puzzle game with three modes, combos and logic challenges.",
        "appcopy": "An IPTV player for organizing M3U and Xtream Codes playlists and browsing channels, movies and series.",
        "view": "View product", "all": "View catalog", "back": "Back to studio",
        "gameintro": "Mobile games developed by JJ Meow Studios. Discover our block and logic games.",
        "appintro": "Mobile applications by JJ Meow Studios. Explore our entertainment apps for iOS and Android.",
        "desc": "Independent studio for mobile games and apps on iOS and Android.",
        "mark": "Studio identity", "game": "Puzzle game", "app": "Entertainment app",
        "home": "Home", "skip": "Skip to content"
    }
}

def route(lang, kind):
    d = LANG[lang]
    suffix = {"home": "", "games": d["gamepath"] + "/", "apps": d["apppath"] + "/",
              "brain": "brainbloq/", "xtrivo": "xtrivo/"}[kind]
    return "/" + lang + "/" + suffix

def link(lang, kind, text, cls=""):
    return f'<a class="{cls}" href="{route(lang, kind)}">{escape(text)}</a>'

def header(lang, kind):
    d = LANG[lang]
    nav = "".join(f'<a href="{route(lang,k)}"' + (' aria-current="page"' if k == kind else '') +
                  f'>{d[k]}</a>' for k in ("games", "apps"))
    nav += f'<a href="{route(lang,"home")}#estudio">{d["studio"]}</a>'
    switches = "".join(f'<a href="{route(l,kind)}" lang="{l}" hreflang="{l}"' +
                       (' aria-current="page"' if l == lang else '') + f'>{l.upper()}</a>' for l in LANG)
    return f'''<a class="skip" href="#main">{d["skip"]}</a>
<header class="site-header"><div class="shell header-inner">
<a class="wordmark" href="{route(lang,"home")}"><img src="/site-assets/studio-wordmark.svg" alt="JJ Meow Studios" width="171" height="48"></a>
<nav class="site-nav" aria-label="{d["home"]}">{nav}<span class="languages">{switches}</span></nav>
</div></header>'''

def artwork(lang, kind):
    if kind == "games":
        shots = [f"brain-{lang}-{mode}.jpg" for mode in ("classic", "adventure", "puzzle")]
        icon, cls = "brain-web.jpg", "game-art"
    else:
        shots = [f"{mode}-web.jpg" for mode in ("home", "live", "movies")]
        icon, cls = "xtrivo-web.jpg", "app-art"
    imgs = "".join(f'<img class="shot {pos}" src="/site-assets/{shot}" alt="" loading="lazy" width="400" height="800">'
                   for pos, shot in zip(("one", "two", "three"), shots))
    return f'<div class="collection-art {cls}" aria-hidden="true">{imgs}<img class="art-icon" src="/site-assets/{icon}" alt="" loading="lazy"></div>'

def card(lang, kind, in_catalog=False):
    d = LANG[lang]
    product = "brain" if kind == "games" else "xtrivo"
    title = "BrainBloq" if kind == "games" else "Xtrivo IPTV"
    label = d["game"] if kind == "games" else d["app"]
    copy = d["gamecopy"] if kind == "games" else d["appcopy"]
    return f'''<article class="collection">{artwork(lang,kind)}
<div class="collection-copy"><p class="overline">{label}</p>
<h3>{title}</h3><div class="platform-tags"><span>iOS</span><span>Android</span></div><p>{copy}</p><div class="collection-links">
{link(lang,product,d["view"]+" →","text-link")}
{"" if in_catalog else link(lang,kind,d["all"]+" →","text-link")}</div></div></article>'''

def document(lang, kind, title, description, body):
    canonical = BASE + route(lang,kind)
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{route(l,kind)}">' for l in LANG)
    alternates += f'<link rel="alternate" hreflang="x-default" href="{BASE}{route("en",kind)}">'
    data = {"@context":"https://schema.org", "@graph":[
        {"@type":"Organization","@id":BASE+"/#studio","name":"JJ Meow Studios","url":BASE+"/"},
        {"@type":"WebPage","@id":canonical+"#page","url":canonical,"name":title,"description":description,
         "inLanguage":lang,"publisher":{"@id":BASE+"/#studio"}},
        {"@type":"ItemList","name":title,"itemListElement":[
            {"@type":"ListItem","position":i,"url":BASE+route(lang,product),"name":name}
            for i,(product,name) in enumerate(
                [("brain","BrainBloq"),("xtrivo","Xtrivo IPTV")] if kind=="home" else
                [("brain","BrainBloq")] if kind=="games" else [("xtrivo","Xtrivo IPTV")],1)]}
    ]}
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description,quote=True)}">
<link rel="canonical" href="{canonical}">{alternates}
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title,quote=True)}">
<meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/site-assets/studio-social.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/site-assets/studio-logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/site-assets/studio-apple-touch.png">
<link rel="stylesheet" href="/site-assets/studio.css">
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script>
</head><body class="studio-site">{header(lang,kind)}<main id="main">{body}</main>
<footer class="site-footer"><div class="shell footer-inner"><span>© JJ Meow Studios</span>
{link(lang,"home",LANG[lang]["home"])}</div></footer></body></html>'''

def home(lang):
    d = LANG[lang]
    body = f'''<section class="shell hero-studio">
<div><p class="overline">JJ Meow Studios · Indie studio</p>
<h1>{d["hero"]}<br><span>{d["accent"]}</span></h1>
<p class="hero-description">{d["intro"]}</p><div class="actions">
{link(lang,"games",d["explore"]+" →","solid-link")}
{link(lang,"apps",d["exploreapps"]+" →","solid-link outline-link")}</div></div>
<figure class="hero-visual"><img src="/site-assets/studio-visual.svg" alt="" width="640" height="500" fetchpriority="high"><figcaption>JJ / {d["mark"]}</figcaption></figure>
</section>
<section class="shell"><div class="section-head"><h2>{d["catalog"]}</h2><p>{d["catalogdesc"]}</p></div>
<div class="collections">
<section class="catalog-block"><h2 class="category-title">{link(lang,"games",d["games"])}</h2>{card(lang,"games")}</section>
<section class="catalog-block"><h2 class="category-title">{link(lang,"apps",d["apps"])}</h2>{card(lang,"apps")}</section></div></section>
<section class="about" id="estudio"><div class="shell about-inner">
<div><p class="overline">JJ Meow Studios</p><h2>{d["about"]}</h2></div>
<p>{d["aboutdesc"]}</p></div></section>'''
    return document(lang,"home","JJ Meow Studios | "+d["desc"],d["desc"],body)

def catalog(lang,kind):
    d = LANG[lang]
    intro = d["gameintro"] if kind=="games" else d["appintro"]
    body = f'''<section class="shell catalog-intro"><p class="overline">JJ Meow Studios</p>
<h1>{d[kind]}<span>.</span></h1><p class="hero-description">{intro}</p></section>
<section class="shell"><div class="section-head"><h2>{d["catalog"]}</h2></div>
<div class="collections">{card(lang,kind,True)}</div>
<div class="actions" style="margin:0 0 42px">{link(lang,"home","← "+d["back"],"text-link")}</div></section>'''
    return document(lang,kind,d[kind]+" | JJ Meow Studios",intro,body)

for lang in LANG:
    for kind in ("home","games","apps"):
        path = ROOT / route(lang,kind).strip("/") / "index.html"
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(home(lang) if kind=="home" else catalog(lang,kind),encoding="utf-8")
(ROOT/"index.html").write_text(home("en"),encoding="utf-8")
urls = [route(lang,kind) for lang in LANG for kind in ("home","games","apps","brain","xtrivo")]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{BASE}{url}</loc></url>\n" for url in urls) + "</urlset>\n",encoding="utf-8")
