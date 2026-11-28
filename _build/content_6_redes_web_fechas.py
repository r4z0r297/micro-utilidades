T = {}

# ---------- Redes ----------
T['calculadora-ipv4'] = dict(
 kicker='Redes · IPv4',
 desc='Calcula dirección de red, máscara, broadcast, rango de hosts y número de hosts a partir de una IPv4 y su prefijo CIDR.',
 h2='Calcular la red, el broadcast y los hosts de una IPv4',
 intro=['Introduce una dirección IPv4 y su prefijo (por ejemplo 192.168.1.25 /24) y obtén la dirección de red, la máscara, el broadcast, el primer y el último host y el número de hosts utilizables. Es el cálculo básico de cualquier práctica de redes.'],
 how=['La <strong>dirección de red</strong> se obtiene con un AND bit a bit entre la IP y la máscara. El <strong>broadcast</strong> es la dirección de red con todos los bits de host a 1. Los hosts utilizables van de red + 1 a broadcast − 1, y son <code>2^(32 − prefijo) − 2</code>.',
      'Ejemplo: 192.168.1.25/24 → máscara 255.255.255.0, red 192.168.1.0, broadcast 192.168.1.255, hosts de 192.168.1.1 a 192.168.1.254 (254 hosts).'],
 ex=[('192.168.1.25 /24','red .0 · broadcast .255 · 254 hosts'),('10.0.5.130 /26','red 10.0.5.128 · broadcast 10.0.5.191 · 62 hosts'),('172.16.20.7 /20','red 172.16.16.0 · broadcast 172.16.31.255 · 4094 hosts'),('192.168.0.9 /30','red .8 · broadcast .11 · 2 hosts (enlace punto a punto)')],
 tips=['Las redes privadas son 10.0.0.0/8, 172.16.0.0/12 y 192.168.0.0/16.','Un /31 se usa en enlaces punto a punto sin broadcast (RFC 3021) y un /32 identifica un único host.','Para dividir una red en varias subredes, usa la calculadora de subredes.'],
 faq=[('¿Por qué se restan 2 hosts?','Porque la dirección de red y la de broadcast no se pueden asignar a un equipo.'),('¿Qué es la wildcard?','La máscara invertida (0.0.0.255 para un /24). Se usa en ACL de Cisco y en OSPF.')],
 rel=['subnetting','cidr-calculadora','ipv4-binario'],
 guides=[('calcular-subredes-ipv4','Guía: calcular subredes IPv4')])

T['cidr-calculadora'] = dict(
 kicker='Redes · IPv4',
 desc='Convierte un prefijo CIDR (/0 a /32) en máscara decimal, tamaño de bloque y hosts utilizables. Tabla de prefijos habituales.',
 h2='Pasar un prefijo CIDR a máscara de red',
 intro=['Escribe un prefijo entre 0 y 32 y obtén su máscara en decimal, el número total de direcciones y los hosts utilizables. Es útil como referencia rápida al diseñar o revisar una red.'],
 how=['El prefijo indica cuántos bits de la máscara están a 1. Un /26 son 26 unos seguidos de 6 ceros: <code>11111111.11111111.11111111.11000000</code> = 255.255.255.192.',
      'El tamaño del bloque es <code>2^(32 − prefijo)</code>: un /26 tiene 64 direcciones y 62 hosts utilizables.'],
 ex=[('/8','255.0.0.0 · 16.777.214 hosts'),('/16','255.255.0.0 · 65.534 hosts'),('/24','255.255.255.0 · 254 hosts'),('/25','255.255.255.128 · 126 hosts'),('/27','255.255.255.224 · 30 hosts'),('/30','255.255.255.252 · 2 hosts')],
 ex_head=('Prefijo','Máscara · hosts'),
 tips=['Cada bit que sumas al prefijo divide el bloque por la mitad.','En el último octeto, los valores válidos de máscara son 0, 128, 192, 224, 240, 248, 252, 254 y 255.','Para calcular la red concreta de una IP, usa la calculadora IPv4.'],
 faq=[('¿Qué significa CIDR?','Classless Inter-Domain Routing: direccionamiento sin clases que indica la máscara con una barra y un número.'),('¿Las clases A, B y C siguen vigentes?','Ya no se usan para enrutar, pero aparecen en los temarios como referencia: /8, /16 y /24.')],
 rel=['calculadora-ipv4','subnetting','binario-ipv4'],
 guides=[('calcular-subredes-ipv4','Guía: calcular subredes IPv4')])

T['subnetting'] = dict(
 kicker='Redes · IPv4',
 desc='Divide una red IPv4 en subredes con un nuevo prefijo o agrupa varias redes (supernetting). Red, broadcast y hosts de cada subred.',
 h2='Dividir una red IPv4 en subredes',
 intro=['Elige el modo: <strong>dividir</strong> una red en subredes de un nuevo prefijo o <strong>resumir</strong> (supernetting) varias redes en una. Para cada subred verás su dirección, su broadcast, su rango de hosts y cuántos hosts admite.'],
 how=['Al pasar de un prefijo /n a uno /m (m &gt; n) se obtienen <code>2^(m − n)</code> subredes de <code>2^(32 − m)</code> direcciones cada una. 192.168.1.0/24 dividida en /26 da 4 subredes de 64 direcciones: .0, .64, .128 y .192.',
      'Para elegir el prefijo a partir de los hosts necesarios, busca la potencia de 2 que cubra hosts + 2. Para 50 hosts, 64 direcciones → /26.'],
 ex=[('192.168.1.0/24 → /26','4 subredes de 62 hosts'),('10.0.0.0/16 → /24','256 subredes de 254 hosts'),('172.16.0.0/22 → /24','4 subredes'),('Resumir 192.168.0.0/24 y 192.168.1.0/24','192.168.0.0/23')],
 tips=['En VLSM, asigna primero las subredes más grandes para no fragmentar el espacio.','Deja margen de crecimiento: si hoy necesitas 30 hosts, un /26 es más prudente que un /27.','Comprueba cada subred con la calculadora IPv4 al documentar la práctica.'],
 faq=[('¿Qué es VLSM?','Usar máscaras de longitud variable para que cada subred tenga el tamaño justo que necesita.'),('¿Qué condición hace falta para resumir redes?','Que sean contiguas y que la primera esté alineada con el bloque resumido.')],
 rel=['calculadora-ipv4','cidr-calculadora','ipv4-binario'],
 guides=[('calcular-subredes-ipv4','Guía: calcular subredes IPv4')])

T['ipv4-binario'] = dict(
 kicker='Redes · IPv4',
 desc='Convierte una dirección IPv4 y su máscara a binario, octeto a octeto. Ideal para practicar subnetting y operaciones AND.',
 h2='Convertir una IPv4 a binario',
 intro=['Escribe una IPv4 y un prefijo y obtén cada octeto en 8 bits, junto con la máscara en decimal y en binario. Es la forma más clara de ver qué parte de la dirección es red y cuál es host.'],
 how=['Cada octeto (0–255) se convierte a binario y se rellena con ceros hasta 8 bits. La máscara de un /n tiene n unos seguidos de ceros. Comparando bit a bit con la máscara se ve la frontera entre red y host.'],
 ex=[('192.168.1.25','11000000.10101000.00000001.00011001'),('10.0.0.1','00001010.00000000.00000000.00000001'),('Máscara /24','11111111.11111111.11111111.00000000'),('Máscara /27','11111111.11111111.11111111.11100000')],
 ex_head=('Entrada','Binario'),
 tips=['Memoriza los valores de cada bit de un octeto: 128, 64, 32, 16, 8, 4, 2 y 1.','La dirección de red se obtiene haciendo un AND entre la IP y la máscara en binario.','Para el paso contrario usa «Binario a IPv4».'],
 faq=[('¿Por qué 8 bits por octeto?','Porque una IPv4 tiene 32 bits divididos en 4 grupos de 8.'),('¿Funciona con IPv6?','No. IPv6 usa 128 bits en hexadecimal.')],
 rel=['binario-ipv4','calculadora-ipv4','decimal-binario'])

T['binario-ipv4'] = dict(
 kicker='Redes · IPv4',
 desc='Convierte cuatro octetos binarios de 8 bits a una dirección IPv4 decimal y valida el formato.',
 h2='Convertir binario a dirección IPv4',
 intro=['Escribe una IPv4 en binario, con cuatro grupos de 8 bits separados por puntos, y obtén la dirección en notación decimal. La herramienta comprueba que cada octeto tenga exactamente 8 bits.'],
 how=['Cada octeto se convierte de base 2 a base 10 sumando las potencias de 2 de los bits a 1. <code>11000000</code> = 128 + 64 = 192.'],
 ex=[('11000000.10101000.00000001.00000001','192.168.1.1'),('00001010.00000000.00000000.11111111','10.0.0.255'),('11111111.11111111.11111111.11000000','255.255.255.192 (máscara /26)'),('1100000.10101000.1.1','error: cada octeto necesita 8 bits')],
 ex_head=('Binario','IPv4'),
 tips=['Si te dan los 32 bits seguidos, sepáralos en grupos de 8 empezando por la izquierda.','Una máscara válida solo tiene unos seguidos de ceros: 11110000 sí, 11010000 no.','Comprueba tus ejercicios en los dos sentidos con «IPv4 a binario».'],
 faq=[('¿Puedo poner los bits sin puntos?','Usa el formato con puntos para que cada octeto se lea sin ambigüedad.'),('¿Qué pasa si un octeto vale más de 255?','No puede ocurrir con 8 bits: el máximo es 11111111 = 255.')],
 rel=['ipv4-binario','binario-decimal','cidr-calculadora'])

T['mac-formateador'] = dict(
 kicker='Redes · Ethernet',
 desc='Valida una dirección MAC de 48 bits y la muestra con dos puntos, guiones, puntos (Cisco) o sin separadores.',
 h2='Validar y formatear una dirección MAC',
 intro=['Pega una dirección MAC en cualquier formato y obtenla normalizada en los formatos habituales: Linux y macOS (dos puntos), Windows (guiones), Cisco (puntos cada 4) y sin separadores.'],
 how=['Se eliminan los separadores y se comprueba que queden exactamente 12 dígitos hexadecimales (48 bits). Después se agrupan según cada formato.',
      'Los 3 primeros bytes forman el <strong>OUI</strong>, que identifica al fabricante de la tarjeta de red.'],
 ex=[('00:1A:2B:3C:4D:5E','00-1A-2B-3C-4D-5E · 001a.2b3c.4d5e · 001A2B3C4D5E'),('001a2b3c4d5e','00:1A:2B:3C:4D:5E'),('00:1A:2B:3C:4D','error: faltan 2 dígitos')],
 ex_head=('Entrada','Resultado'),
 tips=['En Windows, consulta la MAC con <code>ipconfig /all</code>; en Linux, con <code>ip link</code>.','Los móviles actuales usan MAC aleatorias por red WiFi: la MAC que ve el router puede no ser la real del dispositivo.','Si el segundo dígito es 2, 6, A o E, la MAC está administrada localmente (suele ser aleatoria).'],
 faq=[('¿Una MAC identifica a una persona?','Identifica una interfaz de red y puede servir para rastrear un dispositivo. Trátala como un dato sensible.'),('¿Se puede cambiar la MAC?','Sí, por software, aunque la de fábrica sigue grabada en la tarjeta.')],
 rel=['puertos-protocolos','calculadora-ipv4','registros-dns'])

T['puertos-protocolos'] = dict(
 kicker='Redes · Servicios',
 desc='Consulta qué servicio usa un puerto (22 SSH, 53 DNS, 443 HTTPS…) y si va por TCP o UDP. Tabla de puertos habituales.',
 h2='Puertos y protocolos más habituales',
 intro=['Escribe un número de puerto (0–65535) y consulta el servicio con el que se asocia y su protocolo de transporte. Es una referencia rápida para prácticas de servicios de red, cortafuegos y diagnóstico.'],
 how=['Los puertos del 0 al 1023 son los <strong>puertos bien conocidos</strong>, asignados por la IANA a servicios estándar. Del 1024 al 49151 son puertos registrados, y del 49152 al 65535, dinámicos o efímeros.'],
 ex=[('20 / 21','FTP datos / control · TCP'),('22','SSH · TCP'),('25 / 587','SMTP / envío autenticado · TCP'),('53','DNS · TCP y UDP'),('67 / 68','DHCP servidor / cliente · UDP'),('80 / 443','HTTP / HTTPS · TCP'),('110 / 995','POP3 / POP3S · TCP'),('143 / 993','IMAP / IMAPS · TCP'),('445','SMB · TCP')],
 ex_head=('Puerto','Servicio · transporte'),
 tips=['Que un servicio use un puerto por convenio no impide configurarlo en otro: SSH en el 2222, por ejemplo.','DNS usa UDP para consultas normales y TCP para respuestas grandes y transferencias de zona.','Para ver los puertos abiertos en tu equipo: <code>netstat -an</code> en Windows o <code>ss -tuln</code> en Linux.'],
 faq=[('¿Qué diferencia hay entre TCP y UDP?','TCP establece conexión y garantiza la entrega en orden. UDP es más ligero, sin garantías, y se usa en DNS, DHCP o streaming.'),('¿Por qué HTTPS usa el 443?','Es el puerto asignado por la IANA para HTTP sobre TLS.')],
 rel=['http-status','registros-dns','mac-formateador'])

T['registros-dns'] = dict(
 kicker='Redes · DNS',
 desc='Referencia de los registros DNS A, AAAA, CNAME, MX y TXT con ejemplos de configuración editables.',
 h2='Tipos de registros DNS',
 intro=['Elige un tipo de registro y obtén una plantilla de ejemplo con su formato. Es útil para estudiar DNS o para preparar la configuración de un dominio, como conectar un dominio propio a GitHub Pages o verificar un servicio.'],
 how=['Cada registro asocia un nombre a un dato: <strong>A</strong> a una IPv4, <strong>AAAA</strong> a una IPv6, <strong>CNAME</strong> a otro nombre, <strong>MX</strong> al servidor de correo (con prioridad) y <strong>TXT</strong> a un texto libre, usado para SPF, DKIM y verificaciones.'],
 ex=[('A','ejemplo.com → 185.199.108.153'),('AAAA','ejemplo.com → 2606:50c0:8000::153'),('CNAME','www.ejemplo.com → usuario.github.io'),('MX','ejemplo.com → 10 mail.ejemplo.com'),('TXT','"v=spf1 include:_spf.google.com ~all"')],
 ex_head=('Tipo','Ejemplo'),
 tips=['Un CNAME no puede coexistir con otros registros del mismo nombre. Por eso el dominio raíz suele usar registros A.','En MX, un número más bajo significa más prioridad.','Los cambios de DNS pueden tardar en propagarse según el TTL configurado.'],
 faq=[('¿Cómo consulto los registros de un dominio?','Con <code>nslookup -type=MX ejemplo.com</code> en Windows o <code>dig ejemplo.com MX</code> en Linux y macOS.'),('¿Qué es el TTL?','El tiempo, en segundos, que los resolutores pueden guardar la respuesta en caché.')],
 rel=['puertos-protocolos','parser-url','http-status'])

T['tiempo-transferencia'] = dict(
 kicker='Redes · Rendimiento',
 desc='Calcula cuánto tarda en descargarse o subirse un archivo según su tamaño y la velocidad de conexión. Diferencia entre Mbps y MB/s.',
 h2='Calcular el tiempo de descarga de un archivo',
 intro=['Indica el tamaño del archivo y la velocidad de tu conexión para estimar cuánto tardará la transferencia. Sirve para descargas, copias de seguridad en la nube o subidas de vídeo.'],
 how=['La clave es que las conexiones se miden en <strong>bits</strong> por segundo y los archivos en <strong>bytes</strong>: 1 byte = 8 bits. <code>tiempo = tamaño en bits / velocidad en bits por segundo</code>.',
      'Ejemplo: 700 MB a 100 Mbps → 700 × 8 = 5.600 Mb / 100 Mbps = 56 segundos (en condiciones ideales).'],
 ex=[('700 MB a 100 Mbps','≈ 56 s'),('4 GB a 50 Mbps','≈ 11 min'),('50 GB a 600 Mbps','≈ 11 min 20 s'),('1 GB a 10 Mbps (subida)','≈ 13 min 40 s')],
 tips=['En la práctica suma entre un 5 % y un 15 % por protocolos, latencia y la velocidad real del servidor.','La velocidad de subida suele ser mucho menor que la de bajada en conexiones domésticas.','Por WiFi la velocidad real suele ser menor que la contratada. Mídela con un test de velocidad.'],
 faq=[('¿Por qué mi descarga de 100 Mbps va a 12 MB/s?','Porque 100 Mbps entre 8 son 12,5 MB/s. Es lo esperado.'),('¿Influye la latencia?','Poco en archivos grandes, más en muchos archivos pequeños.')],
 rel=['bytes-unidades','calculadora-ipv4','puertos-protocolos'],
 guides=[('calcular-tiempo-de-descarga','Guía: calcular el tiempo de descarga')])

T['http-status'] = dict(
 kicker='Redes · HTTP',
 desc='Consulta qué significa un código de estado HTTP (200, 301, 404, 500…), su categoría y qué hacer cuando aparece.',
 h2='Qué significa cada código de estado HTTP',
 intro=['Escribe un código como 404 o 503 y obtén su nombre, su categoría y una explicación de cuándo aparece. Es útil para depurar una API, revisar errores de una web o estudiar el protocolo HTTP.'],
 how=['El primer dígito indica la categoría: <strong>1xx</strong> informativo, <strong>2xx</strong> éxito, <strong>3xx</strong> redirección, <strong>4xx</strong> error del cliente y <strong>5xx</strong> error del servidor.'],
 ex=[('200','OK · la petición ha ido bien'),('201','Created · se ha creado un recurso'),('301 / 302','redirección permanente / temporal'),('304','Not Modified · usa la caché'),('401 / 403','sin autenticar / sin permiso'),('404','Not Found · el recurso no existe'),('429','Too Many Requests · límite de peticiones'),('500 / 502 / 503','error interno / pasarela / servicio no disponible')],
 ex_head=('Código','Significado'),
 tips=['Para SEO, usa 301 cuando una página cambia de URL de forma definitiva.','La diferencia entre 401 y 403: con 401 falta autenticarse; con 403 ya estás autenticado pero no tienes permiso.','Para ver el código de una página, abre las herramientas de desarrollo (F12), pestaña Red.'],
 faq=[('¿Un 404 perjudica mi web?','Unos pocos son normales. Revisa los enlaces internos rotos y redirige las páginas importantes que hayan cambiado.'),('¿Qué es el 418?','«I\'m a teapot», una broma de 1998 (RFC 2324) que algunos servidores implementan.')],
 rel=['parser-url','puertos-protocolos','user-agent'],
 guides=[('http-codigos-estado','Guía: códigos de estado HTTP')])

# ---------- Web y SEO ----------
T['parser-url'] = dict(
 kicker='Web · URLs',
 desc='Analiza una URL y separa protocolo, host, ruta, parámetros y fragmento. Útil para depurar enlaces y parámetros UTM.',
 h2='Analizar las partes de una URL',
 intro=['Pega una URL completa y obtén sus partes por separado: protocolo, host (con puerto), ruta, cadena de consulta y fragmento.'],
 how=['Se usa el analizador estándar <code>URL</code> del navegador, que sigue la especificación WHATWG, la misma que usan Chrome y Firefox al interpretar una dirección.'],
 ex=[('https://ejemplo.com:8080/blog/post?id=5&amp;lang=es#comentarios','protocolo https: · host ejemplo.com:8080 · ruta /blog/post · query ?id=5&amp;lang=es · hash #comentarios'),('http://localhost:3000/','host localhost:3000 · ruta /'),('ejemplo.com/ruta','error: falta el protocolo')],
 tips=['La URL debe incluir el protocolo (https://).','El fragmento (#…) nunca se envía al servidor: solo lo usa el navegador.','Para leer parámetros con caracteres codificados, pásalos por el decodificador URL.'],
 faq=[('¿Qué es la query string?','La parte que empieza por ?, con pares clave=valor separados por &amp;.'),('¿Distingue mayúsculas?','El host no; la ruta y los parámetros dependen del servidor.')],
 rel=['codificador-url','decodificador-url','utm-builder'])

T['utm-builder'] = dict(
 kicker='Web · Analítica',
 desc='Crea URLs con parámetros UTM (source, medium, campaign) para medir campañas en Google Analytics. Ejemplos y convenciones.',
 h2='Crear enlaces con parámetros UTM',
 intro=['Escribe en líneas separadas la URL, la fuente, el medio y la campaña. La herramienta añade los parámetros <code>utm_source</code>, <code>utm_medium</code> y <code>utm_campaign</code> correctamente codificados.'],
 how=['Los parámetros UTM se añaden a la query string de la URL. Google Analytics y otras herramientas los leen para atribuir cada visita a su origen.',
      '<strong>utm_source</strong> indica quién envía el tráfico (instagram, newsletter), <strong>utm_medium</strong> el tipo de canal (social, email, cpc) y <strong>utm_campaign</strong> la campaña concreta (rebajas-enero).'],
 ex=[('https://appquickutils.com/ · instagram · social · lanzamiento','https://appquickutils.com/?utm_source=instagram&amp;utm_medium=social&amp;utm_campaign=lanzamiento'),('URL con ?id=3 previo','se conservan los parámetros existentes')],
 tips=['Escribe siempre en minúsculas y con guiones: «Instagram» e «instagram» aparecen como fuentes distintas en Analytics.','No uses UTM en enlaces internos de tu propia web: rompen la atribución de la sesión.','Combínalo con el generador de QR para medir los escaneos de un cartel.'],
 faq=[('¿Afectan al SEO?','No, si la página tiene una URL canónica bien definida.'),('¿Hay más parámetros UTM?','Sí: utm_term y utm_content, que se usan para palabras clave y variantes de anuncios.')],
 rel=['parser-url','generador-qr-plus','codificador-url'])

T['meta-tags'] = dict(
 kicker='Web · SEO',
 desc='Genera las etiquetas title, meta description y Open Graph de una página. Longitudes recomendadas y buenas prácticas SEO.',
 h2='Generar las meta etiquetas de una página',
 intro=['Escribe el título, la descripción y la URL (una por línea) y obtén las etiquetas para pegar en el <code>&lt;head&gt;</code>: title, meta description y las básicas de Open Graph para que el enlace se vea bien al compartirlo.'],
 how=['El <strong>title</strong> es lo que aparece como enlace azul en Google y en la pestaña del navegador. La <strong>meta description</strong> es el texto gris de debajo, aunque Google puede reescribirlo. Las etiquetas <strong>og:</strong> controlan la vista previa en WhatsApp, LinkedIn o Facebook.',
      'Los caracteres especiales (&lt;, &gt;, comillas) se escapan para que el HTML sea válido.'],
 ex=[('Título','50–60 caracteres, con la palabra clave al principio'),('Descripción','120–155 caracteres que inviten a hacer clic'),('URL','la canónica, con https://')],
 ex_head=('Línea','Recomendación'),
 tips=['Cada página debe tener un title y una description únicos. Duplicarlos es una señal de contenido de poca calidad.','Añade og:image con una imagen de 1200 × 630 px para que las vistas previas tengan imagen.','Cuenta los caracteres con el contador de caracteres.'],
 faq=[('¿La meta description mejora el posicionamiento?','No directamente, pero una buena descripción aumenta los clics.'),('¿Y las meta keywords?','Google las ignora desde 2009. No hace falta ponerlas.')],
 rel=['slug-generator','robots-generator','sitemap-generator'])

T['robots-generator'] = dict(
 kicker='Web · SEO',
 desc='Genera un archivo robots.txt básico con la URL de tu sitemap. Qué hace robots.txt, qué no hace y ejemplos de reglas.',
 h2='Crear un archivo robots.txt',
 intro=['Escribe la URL de tu sitemap y obtén un robots.txt básico que permite el rastreo de toda la web e indica dónde está el sitemap. Guárdalo en la raíz del dominio (https://tudominio.com/robots.txt).'],
 how=['robots.txt indica a los rastreadores qué rutas pueden visitar. <code>User-agent: *</code> se aplica a todos, <code>Allow: /</code> permite todo y <code>Disallow: /ruta/</code> pide no rastrear esa ruta.'],
 ex=[('Permitir todo','User-agent: *<br>Allow: /'),('Bloquear una carpeta','Disallow: /admin/'),('Indicar el sitemap','Sitemap: https://tudominio.com/sitemap.xml')],
 ex_head=('Objetivo','Regla'),
 tips=['robots.txt no oculta nada: cualquiera puede leerlo. No lo uses para proteger información privada.','Bloquear una URL en robots.txt no la quita de Google. Para eso usa <code>&lt;meta name="robots" content="noindex"&gt;</code>.','Comprueba el archivo en Google Search Console.'],
 faq=[('¿Es obligatorio?','No, pero es recomendable para indicar el sitemap.'),('¿Dónde va el archivo?','Siempre en la raíz del dominio. En una subcarpeta no funciona.')],
 rel=['sitemap-generator','meta-tags','http-status'])

T['sitemap-generator'] = dict(
 kicker='Web · SEO',
 desc='Genera un sitemap XML a partir de una lista de URLs, con el formato del protocolo sitemaps.org. Cómo enviarlo a Google.',
 h2='Generar un sitemap XML',
 intro=['Pega las URLs de tu web, una por línea, y obtén un sitemap.xml válido. Súbelo a la raíz de tu dominio y envíalo en Google Search Console para que Google descubra tus páginas.'],
 how=['Cada URL se envuelve en <code>&lt;url&gt;&lt;loc&gt;…&lt;/loc&gt;&lt;/url&gt;</code> dentro de <code>&lt;urlset&gt;</code> con el espacio de nombres de sitemaps.org. Los caracteres especiales como &amp; se escapan.'],
 ex=[('https://ejemplo.com/<br>https://ejemplo.com/contacto','sitemap con 2 entradas'),('URL con &amp; en los parámetros','se escribe como &amp;amp;')],
 tips=['Incluye solo URLs canónicas que respondan con 200: ni redirecciones ni páginas con noindex.','Un sitemap admite hasta 50.000 URLs o 50 MB. Por encima, divídelo.','Añade su ubicación al robots.txt con la línea Sitemap:.'],
 faq=[('¿Garantiza que Google indexe mis páginas?','No. Ayuda a descubrirlas, pero la indexación depende de su calidad.'),('¿Debo poner lastmod?','Es opcional. Si lo pones, que sea la fecha real del último cambio.')],
 rel=['robots-generator','meta-tags','validador-xml'])

T['user-agent'] = dict(
 kicker='Web · Navegador',
 desc='Muestra el User-Agent de tu navegador y explica cómo leerlo: navegador, motor, sistema operativo y dispositivo.',
 h2='Ver y entender tu User-Agent',
 intro=['Pulsa Ejecutar para ver la cadena User-Agent que tu navegador envía a cada web. Es útil para depurar problemas de compatibilidad o para indicar a soporte técnico qué navegador usas.'],
 how=['El User-Agent es una cabecera HTTP que identifica el navegador. Por motivos históricos casi todos empiezan por «Mozilla/5.0» y mencionan varios motores. Lo importante suele estar al final: «Chrome/131…», «Firefox/133…» o «Safari/…».',
      'Los navegadores modernos están reduciendo la información del User-Agent por privacidad, así que la versión exacta o el modelo del dispositivo pueden no aparecer.'],
 ex=[('…Windows NT 10.0; Win64; x64… Chrome/131…','Chrome en Windows 10 u 11 de 64 bits'),('…iPhone; CPU iPhone OS 18_1… Safari…','Safari en iPhone'),('…Android 14… Mobile…','navegador móvil Android'),('…Firefox/133.0','Firefox 133')],
 ex_head=('Fragmento','Significado'),
 tips=['«Windows NT 10.0» aparece tanto en Windows 10 como en Windows 11.','No bases la lógica de una web en el User-Agent: es mejor detectar si una función existe.','Los rastreadores también se identifican: Googlebot, Bingbot…'],
 faq=[('¿Se puede cambiar?','Sí, desde las herramientas de desarrollo o con extensiones. Por eso no es una forma fiable de identificar a nadie.'),('¿Se guarda mi User-Agent?','Esta herramienta solo lo muestra en tu pantalla.')],
 rel=['viewport-checker','http-status','parser-url'])

T['viewport-checker'] = dict(
 kicker='Web · Responsive',
 desc='Muestra el ancho y alto del viewport y el devicePixelRatio de tu pantalla. Breakpoints responsive habituales.',
 h2='Comprobar el tamaño del viewport',
 intro=['Pulsa Ejecutar para ver el ancho y el alto útiles de la ventana del navegador en píxeles CSS y el <em>pixel ratio</em> de tu pantalla. Es útil para probar diseños responsive y entender por qué una web se ve distinta en cada dispositivo.'],
 how=['El viewport es el área visible de la página (<code>innerWidth</code> × <code>innerHeight</code>). El <code>devicePixelRatio</code> indica cuántos píxeles físicos hay por cada píxel CSS: un móvil con ratio 3 y 390 px de ancho tiene 1170 píxeles reales.'],
 ex=[('Móvil típico','360–430 px de ancho · ratio 2–3'),('Tablet','768–1024 px'),('Portátil','1280–1536 px · ratio 1–2'),('Monitor Full HD al 100 %','1920 px · ratio 1')],
 ex_head=('Dispositivo','Viewport habitual'),
 tips=['Breakpoints comunes: 640, 768, 1024 y 1280 px (los de Tailwind).','El zoom del navegador cambia el viewport: al 125 %, una pantalla de 1920 px pasa a 1536 px CSS.','Redimensiona la ventana y vuelve a ejecutar para ver cómo cambia.'],
 faq=[('¿Por qué no coincide con la resolución de mi pantalla?','Por el escalado del sistema y el zoom: el viewport se mide en píxeles CSS, no físicos.'),('¿Necesito la etiqueta meta viewport?','Sí, en móviles: &lt;meta name="viewport" content="width=device-width, initial-scale=1"&gt;.')],
 rel=['user-agent','color-contrast','meta-tags'])

# ---------- Fechas y tiempo ----------
T['convertidor-fecha'] = dict(
 kicker='Fecha y hora · Formatos',
 desc='Convierte una fecha ISO (AAAA-MM-DD) al formato español DD/MM/AAAA y obtén el día de la semana y el mes en letra.',
 h2='Convertir una fecha ISO al formato español',
 intro=['Escribe una fecha en formato ISO 8601 (AAAA-MM-DD) y obtén su versión en formato español (DD/MM/AAAA), el día de la semana y el nombre del mes.'],
 how=['La fecha se interpreta como medianoche en tu zona horaria y se formatea con la configuración regional <code>es-ES</code> del navegador.',
      'El formato ISO (año-mes-día) es el estándar para bases de datos, nombres de archivo y programación, porque ordena bien alfabéticamente y no se confunde con el formato estadounidense (mes/día).'],
 ex=[('2026-11-28','28/11/2026 · sábado · noviembre'),('2025-01-06','06/01/2025 · lunes · enero'),('2024-02-29','29/02/2024 · jueves (año bisiesto)'),('2026-02-30','fecha no válida o desplazada')],
 ex_head=('ISO','Resultado'),
 tips=['Nombra tus archivos con fechas ISO (2026-11-28-informe.pdf) para que se ordenen solos.','En EE. UU. 03/04 es 4 de marzo, no 3 de abril. El formato ISO evita la confusión.','Para pasar una fecha a timestamp Unix, usa el conversor de timestamp.'],
 faq=[('¿Admite horas?','Esta herramienta trabaja con fechas. Para fecha y hora usa el conversor de timestamp.'),('¿Por qué el formato ISO va al revés?','Porque ordena de la unidad mayor a la menor, igual que se escriben los números.')],
 rel=['dia-semana','convertidor-timestamp','semana-iso'])

T['dia-semana'] = dict(
 kicker='Fecha y hora · Calendario',
 desc='Descubre qué día de la semana fue o será cualquier fecha. Útil para cumpleaños, festivos, historia y planificación.',
 h2='Saber qué día de la semana cae una fecha',
 intro=['Escribe una fecha (AAAA-MM-DD) y descubre si fue o será lunes, martes, miércoles… Sirve para saber en qué día cae un cumpleaños, un festivo o una fecha histórica.'],
 how=['Se usa el calendario gregoriano del navegador, válido para fechas desde 1582. Matemáticamente se puede calcular con la congruencia de Zeller, pero la herramienta te da el resultado directamente.'],
 ex=[('2026-12-25','viernes (Navidad 2026)'),('2027-01-01','viernes'),('1992-07-25','sábado (inauguración de Barcelona 92)'),('2000-01-01','sábado')],
 ex_head=('Fecha','Día'),
 tips=['Un año normal desplaza el mismo día una posición: si tu cumpleaños es lunes este año, el siguiente será martes (dos posiciones si hay un 29 de febrero en medio).','Para contar días laborables entre dos fechas, cuenta las semanas con la diferencia de fechas y resta los fines de semana.','Para la semana del año, usa la herramienta de semana ISO.'],
 faq=[('¿Funciona con fechas antiguas?','Sí, aunque antes de 1582 se usaba el calendario juliano y el resultado no coincide con los documentos de la época.'),('¿Y con fechas futuras?','Sí, sin límite práctico.')],
 rel=['convertidor-fecha','diferencia-fechas','semana-iso'])

T['diferencia-fechas'] = dict(
 kicker='Fecha y hora · Calendario',
 desc='Calcula cuántos días hay entre dos fechas. Ejemplos de plazos, vacaciones, embarazos y fechas de entrega.',
 h2='Calcular los días entre dos fechas',
 intro=['Introduce una fecha inicial y una final y obtén el número de días que las separa. Es útil para plazos administrativos, días hasta las vacaciones o la duración de un contrato.'],
 how=['Se restan las dos fechas a medianoche y el resultado se divide entre los milisegundos de un día, redondeado para evitar el desfase del cambio de hora. No se cuenta el día inicial: del 1 al 2 de enero hay 1 día.'],
 ex=[('2026-09-16 → 2026-10-01','15 días'),('2026-01-01 → 2026-12-31','364 días'),('2024-01-01 → 2025-01-01','366 días (2024 es bisiesto)'),('2026-11-28 → 2026-12-25','27 días')],
 ex_head=('Fechas','Diferencia'),
 tips=['Si un plazo cuenta «ambos días incluidos», suma 1 al resultado.','Los plazos administrativos en España se cuentan en días hábiles (sin sábados, domingos ni festivos), salvo que se indique lo contrario.','Para el tiempo restante hasta una fecha y hora concretas, usa la cuenta regresiva.'],
 faq=[('¿Importa el orden de las fechas?','No. Se muestra la diferencia en valor absoluto.'),('¿Cuenta los fines de semana?','Sí. Son días naturales.')],
 rel=['edad','cuenta-regresiva','dia-semana'])

T['semana-iso'] = dict(
 kicker='Fecha y hora · Calendario',
 desc='Calcula el número de semana ISO 8601 de una fecha. Por qué el 1 de enero puede caer en la semana 52 o 53.',
 h2='Calcular el número de semana de una fecha',
 intro=['Escribe una fecha y obtén su número de semana según la norma ISO 8601, la que se usa en Europa en calendarios de empresa, planificación de producción y entregas.'],
 how=['En ISO 8601 las semanas empiezan en lunes y la <strong>semana 1</strong> es la que contiene el primer jueves del año. Por eso los primeros días de enero pueden pertenecer a la última semana del año anterior, y algunos años tienen 53 semanas.'],
 ex=[('2026-01-01','semana 1 (jueves)'),('2027-01-01','semana 53 de 2026 (viernes)'),('2026-11-28','semana 48'),('2026-12-31','semana 53')],
 ex_head=('Fecha','Semana ISO'),
 tips=['En EE. UU. se cuenta distinto: la semana empieza en domingo y la semana 1 es la del 1 de enero.','En Excel, la función ISO.NUM.DE.SEMANA da el mismo resultado que esta herramienta.','Para saber el día de la semana, usa la herramienta específica.'],
 faq=[('¿Qué años tienen 53 semanas?','Los que empiezan en jueves, y los bisiestos que empiezan en miércoles. 2026 es uno de ellos.'),('¿Coincide con el calendario de Outlook?','Sí, si Outlook está configurado con la regla «primera semana de 4 días».')],
 rel=['dia-semana','convertidor-fecha','diferencia-fechas'])

T['convertidor-horas-minutos'] = dict(
 kicker='Fecha y hora · Conversión',
 desc='Convierte minutos a horas y minutos (135 min = 2 h 15 min) y a segundos. Útil para horarios, partes de trabajo y estudio.',
 h2='Convertir minutos a horas y minutos',
 intro=['Escribe una cantidad de minutos y obtén su equivalente en horas y minutos, además del total en segundos. Sirve para partes de horas, duración de vídeos o planificar el estudio.'],
 how=['Las horas son la división entera entre 60 y los minutos restantes son el resto: 135 / 60 = 2 con resto 15 → 2 h 15 min. Los segundos se obtienen multiplicando por 60.',
      'Para pasar horas decimales a minutos, multiplica por 60: 1,75 h son 105 minutos (no 1 h 75 min).'],
 ex=[('135','2 h 15 min · 8.100 s'),('90','1 h 30 min · 5.400 s'),('45','0 h 45 min · 2.700 s'),('480','8 h 0 min (una jornada)'),('1.440','24 h (un día)')],
 ex_head=('Minutos','Resultado'),
 tips=['Un error típico es pensar que 1,5 h son 1 h 50 min: son 1 h 30 min.','Para sumar tiempos, pásalo todo a minutos, súmalo y conviértelo al final.','Puedes escribir decimales: 2,5 minutos son 150 segundos.'],
 faq=[('¿Cómo paso horas a minutos?','Multiplica las horas por 60 y suma los minutos: 3 h 20 min = 200 min.'),('¿Admite horas en formato hh:mm?','Escribe el total en minutos.')],
 rel=['calculadora-tiempo-estudio','cronometro','diferencia-fechas'])

T['cronometro'] = dict(
 kicker='Fecha y hora · Temporizadores',
 desc='Cronómetro online preciso que funciona en el navegador. Mide tiempos de exposiciones, ejercicios o tareas.',
 h2='Cronómetro online',
 intro=['Pulsa Iniciar para medir el tiempo y Pausa para detenerlo. Es útil para ensayar una exposición, cronometrar un ejercicio, medir cuánto tardas en una tarea o controlar un examen de práctica.'],
 how=['El tiempo se calcula con el reloj del sistema (la diferencia entre la hora de inicio y la actual), no sumando intervalos. Por eso no se desvía aunque la pestaña quede en segundo plano.'],
 ex=[('Exposición oral','comprueba si te ajustas a los 10 minutos'),('Examen de práctica','mide cuánto tardas por pregunta'),('Tarea de estudio','registra el tiempo real dedicado')],
 ex_head=('Uso','Para qué'),
 tips=['Si recargas la página, el cronómetro se reinicia.','Para bloques de concentración con descansos, usa el temporizador Pomodoro.','Para contar hacia atrás hasta una fecha, usa la cuenta regresiva.'],
 faq=[('¿Sigue contando si cambio de pestaña?','Sí. Al volver verás el tiempo correcto.'),('¿Funciona sin conexión?','Una vez cargada la página, sí.')],
 rel=['pomodoro','cuenta-regresiva','tiempo-lectura'])

T['pomodoro'] = dict(
 kicker='Estudio · Productividad',
 desc='Temporizador Pomodoro de 25 minutos de trabajo y 5 de descanso. Cómo aplicar la técnica para estudiar mejor.',
 h2='Temporizador Pomodoro',
 intro=['Pulsa Iniciar para empezar un bloque de 25 minutos de concentración. Al terminar, descansa 5 minutos. Es la técnica Pomodoro, creada por Francesco Cirillo a finales de los años 80.'],
 how=['La técnica se basa en bloques cortos de trabajo sin interrupciones seguidos de descansos breves. Tras cuatro pomodoros se hace un descanso más largo, de 15 a 30 minutos.',
      'La cuenta atrás usa el reloj del sistema, así que se mantiene exacta aunque cambies de pestaña.'],
 ex=[('1 pomodoro','25 min de trabajo + 5 de descanso'),('4 pomodoros','unas 2 horas con descansos'),('Tarde de estudio','6–8 pomodoros con un descanso largo a mitad')],
 ex_head=('Sesión','Duración'),
 tips=['Antes de empezar, decide qué vas a hacer exactamente en ese pomodoro.','Deja el móvil lejos o en silencio: una interrupción rompe el bloque.','Si 25 minutos se te quedan cortos, prueba con la planificación por bloques del planificador de estudio.'],
 faq=[('¿Por qué se llama Pomodoro?','Porque Cirillo usaba un temporizador de cocina con forma de tomate («pomodoro» en italiano).'),('¿Qué hago en el descanso?','Algo que no sea pantalla: levantarte, beber agua o estirarte.')],
 rel=['calculadora-tiempo-estudio','cronometro','cuenta-regresiva'])

T['cuenta-regresiva'] = dict(
 kicker='Fecha y hora · Temporizadores',
 desc='Calcula cuántos días, horas, minutos y segundos faltan para una fecha y hora: exámenes, viajes, eventos o fin de año.',
 h2='Cuenta regresiva hasta una fecha',
 intro=['Escribe una fecha y hora objetivo (por ejemplo <code>2026-12-31 23:59:59</code>) y descubre cuántos días, horas, minutos y segundos faltan. Es útil para exámenes, entregas, viajes o eventos.'],
 how=['Se resta la fecha actual de tu dispositivo a la fecha objetivo y la diferencia en milisegundos se descompone en días, horas, minutos y segundos. Si la fecha ya ha pasado, se indica que el tiempo ha terminado.'],
 ex=[('2026-12-31 23:59:59','tiempo hasta fin de año'),('2027-06-01 09:00:00','tiempo hasta un examen'),('Fecha pasada','«¡Tiempo terminado!»')],
 ex_head=('Objetivo','Resultado'),
 tips=['La hora se interpreta en tu zona horaria.','Vuelve a pulsar Ejecutar para actualizar el tiempo restante.','Para contar solo días entre dos fechas, usa la diferencia de fechas.'],
 faq=[('¿Tiene en cuenta el cambio de hora?','Sí, porque trabaja con instantes reales del reloj del sistema.'),('¿Puedo poner solo la fecha?','Sí. Se tomará la medianoche de ese día.')],
 rel=['diferencia-fechas','cronometro','reloj-mundial'])

T['reloj-mundial'] = dict(
 kicker='Fecha y hora · Zonas horarias',
 desc='Consulta la fecha y hora actual de cualquier zona horaria IANA (Europe/Madrid, America/New_York, Asia/Tokyo…).',
 h2='Consultar la hora en otra zona horaria',
 intro=['Escribe una zona horaria IANA, como <code>America/Mexico_City</code>, y obtén su fecha y hora actuales en español. Es útil para reuniones internacionales, llamadas o para saber la hora de un evento online.'],
 how=['Se usa la base de datos de zonas horarias del navegador (IANA tz). Tiene en cuenta automáticamente el horario de verano de cada zona, que cambia en fechas distintas según el país.'],
 ex=[('Europe/Madrid','hora peninsular española'),('Atlantic/Canary','una hora menos que en la península'),('America/New_York','6 horas menos que Madrid la mayor parte del año'),('America/Bogota','sin horario de verano'),('Asia/Tokyo','8 horas más que Madrid en invierno')],
 ex_head=('Zona','Nota'),
 tips=['El formato es Continente/Ciudad, en inglés y con guiones bajos para los espacios: America/Buenos_Aires.','EE. UU. y Europa cambian la hora en fechas distintas, así que la diferencia varía durante unas semanas en marzo y en octubre/noviembre.','Para convertir la hora de una reunión, consulta las dos zonas a la vez.'],
 faq=[('¿Por qué zonas por ciudad y no por país?','Porque muchos países tienen varias zonas, y una ciudad identifica la regla exacta.'),('¿Si lo dejo vacío?','Muestra la hora de tu zona horaria actual.')],
 rel=['convertidor-timestamp','cuenta-regresiva','dia-semana'])

T['generador-numero'] = dict(
 kicker='Generadores · Azar',
 desc='Genera un número aleatorio entero entre un mínimo y un máximo. Ideal para sorteos, juegos y elegir al azar.',
 h2='Generar un número aleatorio en un rango',
 intro=['Escribe un mínimo y un máximo separados por un espacio (por ejemplo <code>1 100</code>) y obtén un número entero al azar entre los dos, ambos incluidos. Sirve para sorteos, juegos, elegir a quién le toca o hacer pruebas.'],
 how=['Se calcula <code>min + floor(aleatorio × (max − min + 1))</code>, de modo que todos los valores del rango tienen la misma probabilidad. Si escribes el máximo antes que el mínimo, se intercambian.'],
 ex=[('1 100','un número del 1 al 100'),('1 6','como tirar un dado'),('1 30','elegir un alumno de una lista de 30'),('0 1','cara (0) o cruz (1)')],
 ex_head=('Rango','Resultado'),
 tips=['Para un sorteo público, haz la tirada delante de los participantes o graba la pantalla.','Si necesitas varios números sin repetir, apúntalos y vuelve a generar cuando salga uno repetido.','Para contraseñas o PIN, usa los generadores de seguridad, que usan aleatoriedad criptográfica.'],
 faq=[('¿Es realmente aleatorio?','Usa el generador pseudoaleatorio del navegador, suficiente para juegos y sorteos informales.'),('¿Puedo usar negativos?','Sí: por ejemplo, -10 10.')],
 rel=['generador-pin','cadena-aleatoria','generador-uuid'])
