# Reconstruye el contenido editorial de cada herramienta.
# Uso: py _build/build.py   (desde la raíz del repo)
# Carpeta _build: Jekyll (GitHub Pages) no publica carpetas que empiezan por "_".
import re, os, glob, html, importlib.util, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)

T = {}
for f in sorted(glob.glob('_build/content_*.py')):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    T.update(m.T)

# Ampliación (diciembre de 2026): usos, ejemplo resuelto, limitaciones y más preguntas frecuentes
A = {}
for f in sorted(glob.glob('_build/ampliacion_*.py')):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    A.update(m.A)

_c = importlib.util.spec_from_file_location('config_sitio', '_build/config_sitio.py')
_cfg = importlib.util.module_from_spec(_c); _c.loader.exec_module(_cfg)
SITE = _cfg.SITE
FIRMA = (f'Revisado por <a href="../../sobre-appquickutils/">{html.escape(SITE["titular"])}</a>' if SITE.get('titular')
         else 'Revisado por el equipo de <a href="../../sobre-appquickutils/">AppQuickUtils</a>') + f' · actualizado en {SITE["updated"]}'

# Páginas duplicadas -> página que se conserva
REDIRECTS = {
    'media': 'calculadora-notas',
    'calculadora-mcm': 'mcd-mcm',
    'media-ponderada-notas': 'media-ponderada',
    'calculadora-porcentaje': 'porcentaje',
    'numero-binario': 'decimal-binario',
    'generador-hash': 'hash-sha256',
    'generador-color': 'color-picker',
    'generador-texto-placeholder': 'lorem-ipsum',
    'generador-qr-simple': 'generador-qr-plus',
    'quitar-saltos': 'limpiador-texto',
    'contador-frases': 'contador-caracteres',
    'url-slug': 'slug-generator',
}

def read(p): return open(p, encoding='utf-8').read()
def write(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)

def h1_of(s):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    return html.unescape(re.sub('<[^>]+>', '', m.group(1))).strip()

def esc(x): return html.escape(x, quote=False)

def para(x):
    # Permite <code> y <strong> en el texto de contenido
    return x

def render(slug, d, titles):
    out = []
    out.append('<section class="aq-rich-content aq-unique" id="aq-unique" aria-labelledby="aq-rich-title">')
    out.append(f'<div class="aq-rich-head"><span class="aq-info-kicker">{d.get("kicker","Guía")}</span>'
               f'<h2 id="aq-rich-title">{d["h2"]}</h2><p class="aq-firma">{FIRMA}</p>' + ''.join(f'<p>{para(p)}</p>' for p in d['intro']) + '</div>')
    out.append('<div class="aq-rich-grid">')
    out.append(f'<article><h3>{d.get("how_title","Cómo funciona")}</h3>' + ''.join(f'<p>{para(p)}</p>' for p in d['how']) + '</article>')
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in d['ex'])
    exh = d.get('ex_head', ('Entrada', 'Resultado'))
    out.append(f'<article class="aq-rich-example"><h3>{d.get("ex_title","Ejemplos")}</h3>'
               f'<table class="aq-ex-table"><thead><tr><th>{exh[0]}</th><th>{exh[1]}</th></tr></thead><tbody>{rows}</tbody></table>'
               + (f'<p>{d["ex_note"]}</p>' if d.get('ex_note') else '') + '</article>')
    a = A.get(slug)
    if a:
        out.append('</div><div class="aq-rich-grid">')
        out.append('<article><h3>Para qué se usa</h3><ul>' + ''.join(f'<li>{x}</li>' for x in a['u']) + '</ul></article>')
        out.append(f'<article><h3>Ejemplo resuelto paso a paso</h3><p>{a["p"][0]}</p><ol class="aq-pasos">' + ''.join(f'<li>{x}</li>' for x in a['p'][1]) + '</ol></article>')
        out.append('</div><div class="aq-rich-grid aq-rich-one">')
        out.append('<article><h3>Limitaciones y cuándo no usarla</h3>' + ''.join(f'<p>{x}</p>' for x in a['l']) + '</article>')
    out.append('</div><div class="aq-rich-grid">')
    out.append(f'<article><h3>{d.get("tips_title","Consejos y errores habituales")}</h3><ul>' + ''.join(f'<li>{t}</li>' for t in d['tips']) + '</ul></article>')
    rel = ''.join(f'<li><a href="../{r}/">{esc(titles.get(r, r))}</a></li>' for r in d.get('rel', []) if r in titles)
    extra = ''.join(f'<li><a href="../../guias/{g}/">{esc(n)}</a></li>' for g, n in d.get('guides', []))
    out.append(f'<article><h3>Relacionado</h3><ul class="aq-rel">{rel}{extra}</ul></article>')
    out.append('</div>')
    faq = list(d.get('faq', [])) + list((A.get(slug) or {}).get('f', []))
    if faq:
        out.append('<div class="aq-rich-faq"><h3>Preguntas frecuentes</h3>' + ''.join(
            f'<details><summary>{q}</summary><p>{r}</p></details>' for q, r in faq) + '</div>')
    out.append('</section>')
    return '\n'.join(out)

STYLE = '<style id="aq-unique-style">.aq-ex-table{width:100%;border-collapse:collapse;margin:.4rem 0 .8rem;font-size:.95rem}.aq-ex-table th,.aq-ex-table td{border-bottom:1px solid #20364e;padding:.5rem .4rem;text-align:left;vertical-align:top;overflow-wrap:anywhere}.aq-ex-table th{color:#34d399;font-weight:700}.aq-unique code{background:#0f1c2e;border:1px solid #20364e;border-radius:6px;padding:.05rem .35rem;font-size:.9em}.aq-unique ul{padding-left:1.1rem;list-style:disc}.aq-unique li{margin:.35rem 0}.aq-rel a{color:#34d399}.aq-pasos{list-style:decimal;padding-left:1.3rem}.aq-pasos li{margin:.4rem 0}.aq-rich-one{grid-template-columns:1fr!important}.aq-firma{font-size:.85rem;color:#91a6ba;margin:.2rem 0 .8rem}.aq-firma a{color:#34d399}</style>'

def redirect_page(target, title):
    url = f'https://appquickutils.com/herramientas/{target}/'
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"/><title>{esc(title)} | AppQuickUtils</title>
<link rel="canonical" href="{url}"/><meta name="robots" content="noindex,follow"/>
<meta http-equiv="refresh" content="0; url=../{target}/"/>
<script>location.replace("../{target}/"+location.search+location.hash)</script></head>
<body><p>Esta herramienta se ha unificado con <a href="../{target}/">{esc(title)}</a>.</p></body></html>
'''

def main():
    pages = sorted(glob.glob('herramientas/*/index.html'))
    titles = {}
    for p in pages:
        slug = os.path.basename(os.path.dirname(p))
        if slug not in REDIRECTS:
            titles[slug] = h1_of(read(p))
    missing = [s for s in titles if s not in T]
    if missing:
        print('SIN CONTENIDO:', missing)
    done = 0
    for p in pages:
        slug = os.path.basename(os.path.dirname(p))
        s = read(p)
        if slug in REDIRECTS:
            if 'http-equiv="refresh"' not in s:
                write(p, redirect_page(REDIRECTS[slug], titles[REDIRECTS[slug]]))
            continue
        if slug not in T:
            continue
        d = T[slug]
        # 1) Quitar bloques de plantilla (antiguo y ya generado)
        s = re.sub(r'<section class="mt-10 bg-slate-900 border border-slate-800 rounded-2xl p-6">.*?</section>', '', s, flags=re.S)
        s = re.sub(r'<section id="aq-specific-guide".*?</section>', '', s, flags=re.S)
        s = re.sub(r'<section class="aq-rich-content[^"]*"[^>]*>.*?</section>', '', s, flags=re.S)
        # 2) Insertar contenido propio justo antes de </main>
        s = s.replace('</main>', render(slug, d, titles) + '</main>', 1)
        # 3) Quitar relleno en inglés
        s = re.sub(r'<p class="text-slate-500 mt-2">English:.*?</p>', '', s, flags=re.S)
        s = re.sub(r'(<p class="text-emerald-400 text-sm font-bold">)([^<]*?) / [^<]*(</p>)', r'\1\2\3', s)
        s = s.replace('"inLanguage":["es","en"]', '"inLanguage":"es"')
        if d.get('desc'):
            s = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{html.escape(d["desc"])}" name="description"/>', s, count=1)
            s = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{html.escape(d["desc"])}" property="og:description"/>', s, count=1)
        if d.get('lead'):
            s = re.sub(r'(<h1[^>]*>.*?</h1><p class="text-slate-400[^"]*">).*?(</p>)', lambda m: m.group(1) + d['lead'] + m.group(2), s, count=1, flags=re.S)
        s = re.sub(r'<style id="aq-unique-style">.*?</style>', '', s, flags=re.S)
        s = s.replace('</head>', STYLE + '</head>', 1)
        write(p, s); done += 1
    print('páginas actualizadas:', done, 'de', len(titles))

    # Listado de herramientas: quitar tarjetas de páginas unificadas
    p = 'herramientas/index.html'; s = read(p)
    for slug in REDIRECTS:
        s = re.sub(r'<a [^>]*href="' + re.escape(slug) + r'/"[^>]*>.*?</a>', '', s, flags=re.S)
    write(p, s)
    # Enlaces internos hacia páginas unificadas
    for p in glob.glob('**/*.html', recursive=True):
        if p.startswith('_build'): continue
        slug = os.path.basename(os.path.dirname(p))
        if slug in REDIRECTS: continue
        s = read(p); o = s
        for a, b in REDIRECTS.items():
            s = re.sub(r'(href="[^"]*?)(?<![\w-])' + re.escape(a) + r'/"', r'\1' + b + '/"', s)
        if s != o: write(p, s)
    # Sitemap
    p = 'sitemap.xml'; s = read(p)
    today = datetime.date.today().isoformat()
    for slug in REDIRECTS:
        s = re.sub(r'\s*<url><loc>https://appquickutils.com/herramientas/' + re.escape(slug) + r'/</loc>.*?</url>', '', s)
    s = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{today}</lastmod>', s)
    write(p, s)

if __name__ == '__main__':
    main()
