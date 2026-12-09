# Carga assets/cabecera.css la última en todas las páginas y marca la sección activa del menú.
# Uso: py _build/cabecera.py  (después de build.py, guias_nuevas.py, confianza.py y terceros.py)
import os, re, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
LINK = '<link href="/assets/cabecera.css" rel="stylesheet"/>'
n = 0
for p in glob.glob('**/*.html', recursive=True):
    if p.startswith('_build'): continue
    s = open(p, encoding='utf-8').read(); o = s
    if '<header class="aq-header"' not in s: continue
    s = s.replace(LINK, '')
    s = s.replace('</head>', LINK + '</head>', 1)
    # Sección activa: Inicio en la portada, Herramientas en las herramientas, Guías en las guías
    ruta = '/'.join(p.split(os.sep))
    seccion = 'Inicio' if ruta == 'index.html' else 'Herramientas' if ruta.startswith('herramientas/') else 'Guías' if ruta.startswith('guias/') else None
    if seccion:
        cab = re.search(r'<nav aria-label="Navegación principal">.*?</nav>', s, re.S)
        if cab and 'aria-current' not in cab.group(0):
            nuevo = re.sub(r'(<a href="[^"]*")(>' + seccion + '</a>)', r'\1 aria-current="page"\2', cab.group(0), count=1)
            s = s[:cab.start()] + nuevo + s[cab.end():]
    if s != o:
        open(p, 'w', encoding='utf-8', newline='\n').write(s); n += 1
print('Páginas con la cabecera unificada:', n)
