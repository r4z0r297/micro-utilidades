# Páginas de confianza y textos legales: aviso legal, privacidad, cookies, términos y contacto,
# enlaces del pie, autoría en guías y la sección «Quién está detrás» de Sobre nosotros.
# Uso (desde la raíz del repo, DESPUÉS de build.py):  py _build/confianza.py
# Los datos salen de _build/config_sitio.py. El script se puede ejecutar varias veces.
import re, os, glob, html, importlib.util, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)
spec = importlib.util.spec_from_file_location('config_sitio', '_build/config_sitio.py')
cfg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cfg)
S = cfg.SITE
E = lambda x: html.escape(x, quote=True)

def read(p): return open(p, encoding='utf-8').read()
def write(p, s):
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

FALTA = [c for c in ('titular', 'nif', 'domicilio', 'email') if not S.get(c)]
N = S['name']
# Los datos que falten no se muestran (sin «[PENDIENTE]»). Antes de volver a pedir AdSense deben estar TODOS.
tit = E(S['titular'] or ''); nif = E(S['nif'] or ''); dom = E(S.get('domicilio') or ''); mail = E(S['email'] or '')
mail_a = f'<a href="mailto:{mail}">{mail}</a>' if mail else ''
HAY_CONTACTO = bool(mail)
li = lambda etq, v: f'<li><strong>{etq}:</strong> {v}</li>' if v else ''
GOOGLE_ADS = 'https://policies.google.com/technologies/ads?hl=es'
GOOGLE_PRIV = 'https://policies.google.com/privacy?hl=es'
act = f'<p class="text-slate-400">Última actualización: {S["updated"]}.</p>'

# ---------- ¿Qué recursos externos cargan de verdad las páginas? ----------
todas = [p for p in glob.glob('**/*.html', recursive=True) if not p.startswith('_build')]
texto_todas = ''.join(read(p) for p in todas)
externos_carga = []
if 'src="https://cdn.tailwindcss.com' in texto_todas: externos_carga.append('el servicio de estilos Tailwind CSS (cdn.tailwindcss.com)')
if 'href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome' in texto_todas: externos_carga.append('los iconos de Font Awesome desde cdnjs (Cloudflare)')
if 'href="https://fonts.googleapis.com' in texto_todas: externos_carga.append('la tipografía Inter desde Google Fonts')

# ---------- Textos ----------
AVISO = f'''{act}
<h2>1. Datos del titular</h2><p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de los datos del titular de esta web:</p>
<ul>{li('Titular', tit)}{li('NIF', nif)}{li('Domicilio a efectos de notificaciones', dom)}{li('Correo electrónico', mail_a)}<li><strong>Sitio web:</strong> {E(S['domain'])}</li></ul>
<h2>2. Objeto</h2><p>{N} ofrece gratuitamente herramientas online (calculadoras, conversores, utilidades de texto, programación, redes, PDF e imágenes) y guías que explican cómo usarlas y cómo comprobar sus resultados. El uso de la web implica la aceptación de las <a href="../terminos/">condiciones de uso</a>.</p>
<h2>3. Publicidad</h2><p>Esta web se financia con anuncios de Google AdSense. Los anuncios se muestran claramente separados del contenido y su contenido es responsabilidad de cada anunciante. Puedes consultar cómo usa Google los datos en su <a href="{GOOGLE_ADS}" target="_blank" rel="noopener">información sobre publicidad</a>.</p>
<h2>4. Propiedad intelectual</h2><p>Los textos, las guías, el diseño y el código propio de esta web pertenecen al titular. Las herramientas utilizan bibliotecas de código abierto de terceros, cada una con su licencia: pdf.js (Apache 2.0), pdf-lib (MIT), jsPDF (MIT), Transformers.js (Apache 2.0), qrcode-generator (MIT), Tailwind CSS (MIT), Font Awesome Free (iconos CC BY 4.0, fuentes SIL OFL, código MIT) y la tipografía Inter (SIL OFL).</p>
<h2>5. Enlaces externos</h2><p>Algunas páginas enlazan a documentación de terceros. El titular no controla ni es responsable de sus contenidos ni de sus políticas.</p>
<h2>6. Legislación aplicable</h2><p>Estas condiciones se rigen por la legislación española.</p>'''

ext_txt = ('<li><strong>Recursos que se cargan al abrir las páginas:</strong> para mostrar la web se cargan ' + ', '.join(externos_carga) +
           '. Esos proveedores reciben tu dirección IP y datos técnicos del navegador, como ocurre al visitar cualquier web. Base legal: interés legítimo en mostrar la web correctamente (art. 6.1.f RGPD).</li>') if externos_carga else ''
PRIV = f'''{act}
<h2>1. Responsable del tratamiento</h2><p>{' · '.join(x for x in [tit or f'El titular de {N}', f'NIF {nif}' if nif else '', dom, mail_a] if x)}.</p>
<h2>2. Tus archivos y textos no salen de tu dispositivo</h2><p>Las herramientas de {N} funcionan <strong>dentro de tu navegador</strong>: los textos que escribes y los archivos que eliges (PDF, imágenes, audio…) se procesan en tu propio dispositivo y <strong>no se envían a ningún servidor nuestro</strong>. No hay registro de usuarios, ni formularios, ni comentarios, ni herramientas de analítica.</p>
<h2>3. Qué datos se tratan</h2><ul>
<li><strong>Correos que nos envíes:</strong> tu dirección y el contenido del mensaje, para responderte. Base legal: tu consentimiento al escribirnos (art. 6.1.a RGPD). Se conservan el tiempo necesario para atender la consulta.</li>
<li><strong>Registros técnicos del alojamiento:</strong> la web se aloja en GitHub Pages (GitHub, Inc.), que puede registrar la dirección IP de los visitantes por seguridad y para el funcionamiento del servicio. Base legal: interés legítimo (art. 6.1.f RGPD). GitHub está adherida al Marco de Privacidad de Datos UE-EE. UU.</li>
{ext_txt}
<li><strong>Bibliotecas que descargan algunas herramientas al usarlas:</strong> las herramientas de PDF descargan sus bibliotecas desde jsDelivr y cdnjs, y la herramienta de audio a texto descarga además un modelo de reconocimiento de voz desde Hugging Face. Solo ocurre si usas esas herramientas. Esos servidores reciben tu dirección IP y datos técnicos, pero <strong>no tus archivos</strong>, que se procesan en tu dispositivo.</li>
<li><strong>Publicidad de Google AdSense:</strong> Google, como responsable independiente, puede usar cookies e identificadores del dispositivo para mostrar anuncios, medir su rendimiento y, si lo aceptas, personalizarlos. Base legal: tu consentimiento, que se pide con la plataforma de consentimiento certificada de Google antes de instalar cookies publicitarias (art. 6.1.a RGPD). Puedes retirarlo en cualquier momento desde la <a href="../cookies/">política de cookies</a>. Más información en la <a href="{GOOGLE_PRIV}" target="_blank" rel="noopener">política de privacidad de Google</a>.</li></ul>
<h2>4. Destinatarios</h2><p>No vendemos ni cedemos datos a terceros salvo obligación legal. Los proveedores citados actúan según lo indicado en el apartado anterior.</p>
<h2>5. Tus derechos</h2><p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad {('escribiendo a ' + mail_a) if mail_a else 'dirigiéndote al titular de la web'}. Si consideras que no se han atendido correctamente, puedes reclamar ante la <a href="https://www.aepd.es/" target="_blank" rel="noopener">Agencia Española de Protección de Datos</a>.</p>'''

COOKIES = f'''{act}
<h2>¿Usa cookies esta web?</h2><p>{N} <strong>no instala cookies propias</strong> ni guarda datos en tu navegador. Para financiarse muestra anuncios de <strong>Google AdSense</strong>, que puede usar cookies de terceros. <strong>Antes de instalar cualquier cookie publicitaria se te pide el consentimiento</strong> con la plataforma de gestión del consentimiento de Google, certificada según el marco TCF de IAB Europe, que permite aceptar, rechazar o configurar con la misma facilidad. Si rechazas, Google puede mostrar anuncios no personalizados con cookies limitadas a fines técnicos y de prevención del fraude.</p>
<div class="overflow-x-auto"><table><thead><tr><th>Cookie</th><th>Titular</th><th>Finalidad</th><th>Duración</th></tr></thead><tbody>
<tr><td>FCCDCF, FCNEC</td><td>Google (plataforma de consentimiento)</td><td>Guardar tus preferencias de cookies</td><td>Hasta 13 meses</td></tr>
<tr><td>__gads, __gpi, __eoi</td><td>Google AdSense</td><td>Mostrar anuncios, limitar su frecuencia y medir su rendimiento</td><td>Hasta 13 meses</td></tr>
<tr><td>IDE, DSID</td><td>Google (doubleclick.net)</td><td>Publicidad personalizada, solo si la aceptas</td><td>Hasta 13 meses</td></tr></tbody></table></div>
<p>La lista exacta puede cambiar: Google la mantiene actualizada en su <a href="{GOOGLE_ADS}" target="_blank" rel="noopener">información sobre publicidad</a>.</p>
<h2>Cambiar o retirar tu consentimiento</h2><p>Puedes cambiar tu elección en cualquier momento:</p>
<p><button class="aq-btn-cookies" type="button" onclick="window.googlefc&amp;&amp;googlefc.callbackQueue.push(googlefc.showRevocationMessage)">Cambiar mis preferencias de cookies</button></p>
<h2>Cómo borrar cookies</h2><p>También puedes borrar o bloquear las cookies desde la configuración de tu navegador (Chrome, Firefox, Safari o Edge, en el apartado de privacidad).</p>'''

TERMINOS = f'''{act}
<h2>1. Uso de las herramientas</h2><p>Las herramientas de {N} son gratuitas y no requieren registro. Puedes usarlas para fines personales, educativos y profesionales. No está permitido usarlas para actividades ilícitas ni intentar dañar o sobrecargar la web.</p>
<h2>2. Resultados orientativos</h2><p>Las herramientas y guías se revisan con ejemplos comprobados, pero pueden contener errores y no sustituyen a la documentación oficial, a un profesional ni a las normas de evaluación de tu centro de estudios. <strong>Comprueba los resultados importantes</strong> antes de usarlos (cálculos de red, conversiones, notas, documentos…).</p>
<h2>3. Tus datos y archivos</h2><p>Los textos y archivos que usas en las herramientas se procesan en tu navegador y no se suben a nuestros servidores. Aun así, te recomendamos no introducir contraseñas, claves privadas ni datos sensibles que la tarea no necesite. Más detalles en la <a href="../privacidad/">política de privacidad</a>.</p>
<h2>4. Responsabilidad</h2><p>El titular no se hace responsable de los daños derivados de un uso indebido de las herramientas ni de decisiones tomadas únicamente a partir de sus resultados. La web puede cambiar, mejorar o retirar herramientas en cualquier momento.</p>
<h2>5. Contacto</h2><p>Para cualquier duda sobre estas condiciones, {('escribe a ' + mail_a + ' o visita la página de <a href="../contacto/">contacto</a>.') if mail_a else 'dirígete al titular de la web.'} Los datos del titular están en el <a href="../aviso-legal/">aviso legal</a>.</p>'''

CONTACTO = f'''<p>¿Una herramienta da un resultado incorrecto, has encontrado un error en una guía o echas en falta alguna utilidad? Escríbenos:</p>
<p style="font-size:1.25rem;margin:1.2rem 0"><strong>Correo: {mail_a}</strong></p>
<h2>Para que podamos ayudarte mejor</h2><ul>
<li><strong>Si es un error:</strong> indica la herramienta o la página (copia su dirección), qué datos introdujiste y qué resultado esperabas.</li>
<li><strong>Si es una propuesta:</strong> cuéntanos qué tarea quieres resolver y para qué la necesitas (estudios, trabajo, FP…).</li>
<li><strong>Si eres docente:</strong> puedes enlazar las herramientas y guías en clase libremente. Tus sugerencias para el aula son bienvenidas.</li></ul>
<p>Respondemos normalmente en unos días. No usamos formularios para no tratar más datos de los necesarios: tu correo solo se usa para contestarte, como explica la <a href="../privacidad/">política de privacidad</a>.</p>
<p>Más información sobre el proyecto en <a href="../sobre-appquickutils/">Sobre nosotros</a> y sobre el titular en el <a href="../aviso-legal/">aviso legal</a>.</p>'''

PAGINAS = {
 'aviso-legal': ('Legal', 'Aviso legal', f'Aviso legal de {N}: datos del titular (LSSI), objeto de la web, publicidad y propiedad intelectual.', AVISO),
 'privacidad': ('Privacidad', 'Política de privacidad', f'Política de privacidad de {N}: tus archivos se procesan en el navegador; qué datos tratan el alojamiento y Google AdSense y cuáles son tus derechos.', PRIV),
 'cookies': ('Cookies', 'Política de cookies', f'Política de cookies de {N}: qué cookies usa Google AdSense, cómo se pide tu consentimiento y cómo cambiarlo.', COOKIES),
 'terminos': ('Condiciones', 'Condiciones de uso', f'Condiciones de uso de las herramientas y guías de {N}: uso gratuito, resultados orientativos, privacidad de tus archivos y responsabilidad.', TERMINOS),
 'contacto': ('Contacto', 'Contacto', f'Cómo contactar con {N}: correo para avisar de errores en las herramientas, proponer nuevas utilidades o hacer consultas.', CONTACTO),
}

LEGAL_CSS = ('<style id="aq-legal-style">.aq-legal-text{max-width:860px;font-size:1.02rem;line-height:1.75}'
             '.aq-legal-text h2{font-size:1.35rem;font-weight:800;color:#e2e8f0;margin:2.1rem 0 .7rem}'
             '.aq-legal-text p{margin:.7rem 0}.aq-legal-text ul{list-style:disc;padding-left:1.3rem;margin:.7rem 0}.aq-legal-text li{margin:.55rem 0}'
             '.aq-legal-text a{color:#34d399;text-decoration:underline;text-underline-offset:3px}.aq-legal-text strong{color:#f1f5f9}'
             '.aq-legal-text table{width:100%;border-collapse:collapse;margin:1rem 0;font-size:.95rem}.aq-legal-text th,.aq-legal-text td{border-bottom:1px solid #20364e;padding:.55rem .5rem;text-align:left;vertical-align:top}'
             '.aq-legal-text th{color:#34d399}.aq-btn-cookies{background:#34d399;color:#04121f;font-weight:800;border-radius:12px;padding:.7rem 1.1rem}</style>')

if not HAY_CONTACTO:
    PAGINAS.pop('contacto', None)
    import shutil
    if os.path.isdir('contacto'): shutil.rmtree('contacto')

# ---------- Generar las páginas a partir de la plantilla de una página legal ----------
plantilla = read('privacidad/index.html')
for slug, (kicker, h1, desc, cuerpo) in PAGINAS.items():
    s = plantilla
    full = f'{h1} | {N}'
    url = f"{S['domain']}/{slug}/"
    s = re.sub(r'<title>.*?</title>', f'<title>{E(full)}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{E(desc)}" name="description"/>', s, count=1)
    s = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{E(full)}" property="og:title"/>', s, count=1)
    s = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{E(desc)}" property="og:description"/>', s, count=1)
    s = re.sub(r'https://appquickutils\.com/[a-z-]+/(?=")', url, s)  # canonical y og:url
    s = re.sub(r'<main class="aq-legal-main([^"]*)">.*?</main>',
               lambda m: f'<main class="aq-legal-main{m.group(1)}"><p class="text-emerald-400 font-bold">{kicker}</p><h1 class="text-4xl font-black mt-2">{E(h1)}</h1>'
                         f'<div class="prose prose-invert max-w-none mt-10 text-slate-300 aq-legal-text">{cuerpo}</div></main>', s, count=1, flags=re.S)
    s = re.sub(r'<style id="aq-legal-style">.*?</style>', '', s, flags=re.S)
    s = s.replace('</head>', LEGAL_CSS + '</head>', 1)
    s = s.replace(' aria-current="page"', '')
    s = s.replace(f'href="../{slug}/">', f'href="../{slug}/" aria-current="page">', 1) if f'<nav aria-label="Navegación principal">' in s and f'href="../{slug}/"' in s.split('</nav>')[0] else s
    write(f'{slug}/index.html', s)

# ---------- Pie de página: añadir Contacto y Aviso legal en todas las páginas ----------
cambios_pie = 0
for p in todas + [f'{x}/index.html' for x in PAGINAS]:
    if not os.path.exists(p): continue
    s = read(p); o = s
    s = re.sub(r'<a href="([./]*)terminos/">Términos</a>(</div></div><div class="aq-footer-bottom">)',
               lambda m: f'<a href="{m.group(1)}terminos/">Términos</a><a href="{m.group(1)}aviso-legal/">Aviso legal</a>' + (f'<a href="{m.group(1)}contacto/">Contacto</a>' if HAY_CONTACTO else '') + m.group(2), s)
    if HAY_CONTACTO and 'contacto/">Contacto</a>' not in s:
        s = re.sub(r'(<a href="([./]*)aviso-legal/">Aviso legal</a>)(</div></div><div class="aq-footer-bottom">)', lambda m: f'{m.group(1)}<a href="{m.group(2)}contacto/">Contacto</a>{m.group(3)}', s)
    if not HAY_CONTACTO:
        s = re.sub(r'<a href="[./]*contacto/">Contacto</a>', '', s)
    if s != o: write(p, s); cambios_pie += 1

# ---------- Autoría en las guías ----------
firma_txt = (f'Escrita y revisada por {E(S["titular"])}' if S['titular'] else f'Escrita y revisada por el equipo de {N}')
for p in glob.glob('guias/*/index.html'):
    s = read(p)
    s = re.sub(r'<div class="aq-meta-box" data-aq="autor">.*?</div>', '', s, flags=re.S)
    s = s.replace('<div class="aq-meta-box"><small>Revisada</small>',
                  f'<div class="aq-meta-box" data-aq="autor"><small>Autoría</small><strong><a href="../../sobre-appquickutils/" style="color:#34d399;text-decoration:none">{firma_txt}</a></strong></div><div class="aq-meta-box"><small>Revisada</small>', 1)
    write(p, s)

# ---------- Sobre nosotros: quién está detrás y contacto ----------
p = 'sobre-appquickutils/index.html'; s = read(p)
s = re.sub(r'<article data-aq="quien">.*?</article>', '', s, flags=re.S)
quien = (f'<article data-aq="quien"><h2>Quién está detrás</h2><p>{N} es un proyecto personal e independiente' + (f' de <strong>{E(S["titular"])}</strong>' if S['titular'] else '') +
         '. Las herramientas se programan y se prueban con casos resueltos a mano, y las guías se escriben para explicar el procedimiento, no solo el resultado.</p>'
         + (f'<p>Si encuentras un error o quieres proponer una herramienta, escríbenos a {mail_a} o visita la página de <a href="../contacto/">contacto</a>. ' if mail_a else '<p>') + 'Los datos del titular están en el <a href="../aviso-legal/">aviso legal</a>.</p></article>')
s = s.replace('<div class="aq-about-grid">', '<div class="aq-about-grid">' + quien, 1)
write(p, s)

# ---------- Sitemap ----------
p = 'sitemap.xml'; s = read(p)
if not HAY_CONTACTO:
    s = re.sub(r'\s*<url><loc>[^<]*/contacto/</loc>.*?</url>', '', s)
for slug in PAGINAS:
    loc = f"{S['domain']}/{slug}/"
    if loc not in s:
        s = s.replace('</urlset>', f'  <url><loc>{loc}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n</urlset>')
write(p, s)

print(f'Páginas legales y de contacto: {len(PAGINAS)} · pies actualizados: {cambios_pie}')
if externos_carga: print('Recursos externos al cargar las páginas (se citan en la privacidad):', '; '.join(externos_carga))
if FALTA:
    print('\nAVISO: FALTAN DATOS en _build/config_sitio.py:', ', '.join(FALTA))
    print('   Los datos que faltan no se muestran. Sin correo no hay página de contacto. Rellénalos TODOS antes de volver a pedir AdSense.')
