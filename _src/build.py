import json, os, re, html, importlib.util, glob
BASE = 'https://todoen1ia.com'
OUT = os.environ.get('OUT') or os.path.join(os.path.dirname(__file__), '..', 'site')
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23E0281C'/%3E%3Ctext x='33' y='48' font-family='Arial Black,Arial' font-weight='900' font-style='italic' font-size='44' fill='white' text-anchor='middle'%3E1%3C/text%3E%3C/svg%3E"

CSS = """:root{color-scheme:dark;--bg:#08080A;--bg2:#101014;--line:#24242b;--ink:#F4F4F5;--mute:#A1A1AA;--red:#E0281C;--red2:#FF3B26}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.7 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--red2)}
header.top{position:sticky;top:0;z-index:5;background:rgba(8,8,10,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header.top .in{max-width:1080px;margin:0 auto;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.logo{display:flex;align-items:center;gap:2px;text-decoration:none;color:#fff;font:800 20px "Inter Tight",Inter,sans-serif;letter-spacing:-.02em}
.logo b{background:var(--red);color:#fff;border-radius:7px;padding:0 7px;font-style:italic}
.navl{display:flex;gap:18px;align-items:center}.navl a{color:#D4D4D8;text-decoration:none;font-size:15px;font-weight:600}
.btn{display:inline-block;background:var(--red);color:#fff!important;text-decoration:none;font-weight:700;padding:11px 18px;border-radius:12px;font-size:15px;white-space:nowrap}
main{max-width:760px;margin:0 auto;padding:28px 16px 40px}
.crumbs{font-size:14px;color:var(--mute)}.crumbs a{color:var(--mute)}
h1,h2,h3{font-family:"Inter Tight",Inter,sans-serif;letter-spacing:-.025em;line-height:1.15}
h1{font-size:clamp(32px,5vw,46px);margin:14px 0 12px}
h2{font-size:clamp(24px,3.2vw,30px);margin:44px 0 10px}
h3{font-size:21px;margin:28px 0 6px}
.meta{color:var(--mute);font-size:15px;margin-bottom:26px}
.lead{font-size:20px;color:#E4E4E7}
p,li{color:#D9D9DE}ul,ol{padding-left:22px}li{margin:6px 0}
strong{color:#fff}
.box{background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:18px 20px;margin:24px 0}
.box.red{border-color:rgba(224,40,28,.5);background:linear-gradient(180deg,rgba(224,40,28,.12),rgba(224,40,28,.03))}
.box p{margin:6px 0}
.toc{font-size:16px}.toc ol{margin:6px 0}
.cta{margin:44px 0 10px;text-align:left}
.cta h2{margin-top:0}
table{width:100%;border-collapse:collapse;font-size:16px;margin:16px 0;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top}th{background:var(--bg2)}
.cards{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));margin-top:20px}
.card{display:block;background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:20px;text-decoration:none;color:var(--ink)}
.card:hover{border-color:rgba(224,40,28,.6)}.card h2{font-size:21px;margin:0 0 8px}.card p{margin:0;color:var(--mute);font-size:16px}
.rel a{display:block;margin:6px 0}
footer{border-top:1px solid var(--line);color:var(--mute);font-size:14px}
footer .in{max-width:1080px;margin:0 auto;padding:22px 16px;display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between}
footer a{color:var(--mute)}
@media(max-width:560px){.navl .hide{display:none}body{font-size:17px}}
"""

TRK=open(os.path.join(os.path.dirname(__file__),'track.txt')).read().split('@@@')
def page(title, desc, path, body, schema, og_type='article'):
    url = BASE + path
    sc = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#08080A">
<link rel="icon" href="{FAV}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="TodoEn1">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og.png">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@700;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}{TRK[0].replace('var(--red)','#E0281C').replace('bottom:calc(80px + env(safe-area-inset-bottom,0px))','bottom:calc(12px + env(safe-area-inset-bottom,0px))')}</style>
{sc}
</head>
<body>
<header class="top"><div class="in"><a class="logo" href="/">TodoEn<b>1</b></a><nav class="navl"><a class="hide" href="/blog/">Blog</a><a class="btn" href="/#planes">Quiero empezar →</a></nav></div></header>
{body}
<footer><div class="in"><span>© 2026 TodoEn1 · Ayoub Afilal</span><span><a href="/">Inicio</a> · <a href="/blog/">Blog</a> · <a href="https://www.instagram.com/todoen1.ia/" target="_blank" rel="noopener">Instagram @todoen1.ia</a></span></div></footer>
<script>{TRK[1]}</script>
</body>
</html>
'''

CTA = '''<div class="box red cta"><h2>Hazlo con TodoEn1</h2><p>TodoEn1 hace por ti todo lo que explica esta guía: analiza el nicho con datos, saca las ideas, crea el vídeo completo (guion, voz, edición, miniatura, título, descripción y capítulos) y lo publica en tu canal. Sin salir en cámara, sin editar y 100% en la nube.</p><p style="margin-top:14px"><a class="btn" href="/#planes">Ver planes y empezar →</a></p></div>'''

def load_articles():
    arts = []
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'a*.py'))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        arts.append(m.A)
    return arts

def build():
    arts = load_articles()
    for a in arts:
        path = f"/blog/{a['slug']}/"
        rel = ''.join(f'<a href="/blog/{o["slug"]}/">{html.escape(o["h1"])}</a>' for o in arts if o is not a)
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', a['body'])
        toc = '<div class="box toc"><strong>En esta guía</strong><ol>' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads) + '</ol></div>'
        body = f'''<main><article>
<div class="crumbs"><a href="/">Inicio</a> › <a href="/blog/">Blog</a></div>
<h1>{a['h1']}</h1>
<div class="meta">Por <strong>Ayoub Afilal</strong>, creador de TodoEn1 · Actualizado el {a['date_h']} · {a['mins']} min de lectura</div>
<p class="lead">{a['lead']}</p>
{toc}
{a['body']}
{CTA}
<div class="box rel"><strong>Sigue leyendo</strong>{rel}</div>
</article></main>'''
        schema = [{
            "@context": "https://schema.org", "@type": "BlogPosting", "headline": a['h1'], "description": a['desc'],
            "datePublished": a['date'], "dateModified": a['date'], "inLanguage": "es",
            "mainEntityOfPage": BASE + path, "image": BASE + "/og.png",
            "author": {"@type": "Person", "name": "Ayoub Afilal", "url": BASE + "/"},
            "publisher": {"@type": "Organization", "name": "TodoEn1", "url": BASE + "/"}},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
                {"@type": "ListItem", "position": 3, "name": a['h1'], "item": BASE + path}]}]
        if a.get('faq'):
            schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a['faq']]})
        d = os.path.join(OUT, 'blog', a['slug']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(page(a['title'], a['desc'], path, body, schema))
    cards = ''.join(f'<a class="card" href="/blog/{a["slug"]}/"><h2>{html.escape(a["h1"])}</h2><p>{html.escape(a["desc"])}</p></a>' for a in arts)
    body = f'''<main style="max-width:1080px"><div class="crumbs"><a href="/">Inicio</a> › Blog</div>
<h1>Blog de TodoEn1: YouTube automatizado con IA</h1>
<p class="lead">Guías prácticas para crear, automatizar y monetizar un canal de YouTube sin salir en cámara: nichos con datos, ideas, edición y las normas de YouTube, explicadas por quien vive de esto.</p>
<div class="cards">{cards}</div></main>'''
    open(os.path.join(OUT, 'blog', 'index.html'), 'w').write(page('Blog de TodoEn1 · Guías de YouTube automatizado con IA', 'Guías prácticas para crear, automatizar y monetizar un canal de YouTube sin salir en cámara, con IA y con datos.', '/blog/', body,
        [{"@context": "https://schema.org", "@type": "Blog", "name": "Blog de TodoEn1", "url": BASE + "/blog/", "inLanguage": "es"}], og_type='website'))
    urls = [('/', '2026-12-10'), ('/blog/', '2026-12-10')] + [(f"/blog/{a['slug']}/", a['date']) for a in arts]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>' for u, d in urls) + '</urlset>\n'
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(sm)
    print('built', len(arts), 'articles')

if __name__ == '__main__':
    build()
