# Sustituye recursos que se cargaban desde servidores de terceros por copias locales.
# Uso (desde la raíz del repo): py _build/terceros.py   — se puede ejecutar varias veces.
import re, os, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
LOCAL_FUENTE = '<link href="/assets/fuentes/inter.css" rel="stylesheet"/>'
# Tailwind: antes se compilaba en cada visita con el CDN (cdn.tailwindcss.com). Ahora se sirve assets/tailwind.css,
# generado una vez con todas las clases que aparecen en el HTML y en assets/*.js. Si algún día añades clases
# de Tailwind nuevas, hay que regenerarlo (ver la nota del commit que lo creó) o escribir ese estilo en CSS propio.
LOCAL_TW = '<link href="/assets/tailwind.css" rel="stylesheet"/>'
n = 0
for p in glob.glob('**/*.html', recursive=True):
    if p.startswith('_build'): continue
    s = open(p, encoding='utf-8').read(); o = s
    if 'fonts.googleapis' in s or 'fonts.gstatic' in s:
        s = re.sub(r'<link[^>]*fonts\.googleapis\.com/css2[^>]*>', LOCAL_FUENTE, s)
        s = re.sub(r'<link[^>]*fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*', '', s)
    if 'cdn.tailwindcss.com' in s:
        s = re.sub(r'<link href="https://cdn\.tailwindcss\.com" rel="preconnect"/>\s*', '', s)
        s = re.sub(r'<script src="https://cdn\.tailwindcss\.com"></script>\s*', '', s)
        if LOCAL_TW not in s: s = s.replace('</head>', LOCAL_TW + '</head>', 1)
    if s != o:
        open(p, 'w', encoding='utf-8', newline='\n').write(s); n += 1
print('Páginas actualizadas:', n)
