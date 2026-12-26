"""Refresh product metadata and structured data after editing product copy."""
from pathlib import Path
from html import escape, unescape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://jjmeowstudios.com"

for lang in ("es", "en"):
    for product in ("brainbloq", "xtrivo"):
        path = ROOT / lang / product / "index.html"
        s = path.read_text(encoding="utf-8")
        url = f"{BASE}/{lang}/{product}/"
        if product == "brainbloq":
            def fix_graph(match):
                data = json.loads(match.group(1))
                for node in data.get("@graph", []):
                    if node.get("@type") == "MobileApplication":
                        node["@id"] = BASE + "/#game"
                    if node.get("@type") == "Organization":
                        node["url"] = BASE + "/"
                    if node.get("@type") == "WebSite":
                        node["url"] = BASE + "/"
                        node["name"] = "JJ Meow Studios"
                return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
            s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_graph, s, flags=re.S)
            s = re.sub(r'<link rel="alternate" hreflang="(?:en|es|x-default)"[^>]*>', '', s)
            links = ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{l}/brainbloq/">' for l in ("en","es"))
            s = s.replace('</head>', links + f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/brainbloq/"></head>')
        else:
            title = ("Xtrivo IPTV: reproductor M3U y Xtream Codes" if lang == "es" else
                     "Xtrivo IPTV: M3U and Xtream Codes player")
            description = ("Explora Xtrivo IPTV para iOS y Android. Organiza listas M3U y Xtream Codes, "
                           "consulta canales en directo y navega por películas y series." if lang == "es" else
                           "Discover Xtrivo IPTV for iOS and Android. Organize M3U and Xtream Codes playlists "
                           "and browse live channels, movies and series.")
            s = re.sub(r'<title>.*?</title>', '<title>'+title+' | JJ Meow Studios</title>', s, flags=re.S)
            s = re.sub(r'<meta name="description"[^>]*>', '', s)
            s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
            s = re.sub(r'<!-- product-seo:start -->.*?<!-- product-seo:end -->', '', s, flags=re.S)
            s = s.replace('<h1>Tus listas.<br><em>Tu pantalla.</em></h1>', '<h1>Xtrivo <em>IPTV</em></h1>')
            s = s.replace('<h1>Your playlists.<br><em>Your screen.</em></h1>', '<h1>Xtrivo <em>IPTV</em></h1>')
            alternates = ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{l}/xtrivo/">' for l in ("es","en"))
            schema = {"@context":"https://schema.org","@graph":[
                {"@type":"Organization","@id":BASE+"/#studio","name":"JJ Meow Studios","url":BASE+"/"},
                {"@type":"MobileApplication","@id":BASE+"/#xtrivo","name":"Xtrivo IPTV",
                 "downloadUrl":"https://apps.apple.com/app/id6841043529","sameAs":["https://apps.apple.com/app/id6841043529"],
                 "applicationCategory":"MultimediaApplication","operatingSystem":"iOS, Android",
                 "description":description,"publisher":{"@id":BASE+"/#studio"}},
                {"@type":"WebPage","@id":url+"#page","url":url,"name":title,"description":description,
                 "inLanguage":lang,"mainEntity":{"@id":BASE+"/#xtrivo"}}
            ]}
            extra = ('<!-- product-seo:start -->'
                     f'<meta name="description" content="{escape(description,quote=True)}">{alternates}'
                     f'<meta property="og:type" content="website"><meta property="og:title" content="{title}">'
                     f'<meta property="og:description" content="{escape(description,quote=True)}">'
                     f'<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/site-assets/home-web.jpg">'
                     '<meta name="twitter:card" content="summary_large_image">'
                     '<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>'
                     '<!-- product-seo:end -->')
            s = s.replace('</head>', extra+'</head>')
        path.write_text(s, encoding="utf-8")
