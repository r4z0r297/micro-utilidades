# Ampliación del contenido de redes, web, fechas y tiempo. Ejemplos comprobados con la propia herramienta.
A = {}

A['calculadora-ipv4'] = dict(
 u=['Resolver los ejercicios de direccionamiento IP de FP (SMR, ASIR, DAM) y comprobar el resultado.',
    'Saber qué rango de direcciones puedes asignar a los equipos de una red.',
    'Configurar un router o un servidor DHCP sin salirte de la red.'],
 p=('Analizar la dirección 192.168.1.25 con prefijo /26.',
    ['Escribe la IP y el prefijo 26, y calcula.',
     'Un /26 deja 6 bits para hosts: bloques de 64 direcciones (0–63, 64–127…). La .25 cae en el primero.',
     'Resultado: red 192.168.1.0, máscara 255.255.255.192, broadcast 192.168.1.63, hosts de la .1 a la .62 (62 utilizables).']),
 l=['Trabaja con IPv4. Para IPv6 el cálculo es distinto y las redes suelen ser /64.',
    'Los prefijos /31 y /32 son casos especiales (enlaces punto a punto y hosts individuales) en los que no se reservan red y broadcast igual que en el resto.'],
 f=[('¿Por qué se restan 2 hosts?', 'Porque la primera dirección identifica la red y la última es la de broadcast. Ninguna de las dos se asigna a un equipo.'),
    ('¿Qué es una IP privada?', 'Las de los rangos 10.0.0.0/8, 172.16.0.0/12 y 192.168.0.0/16, que se usan dentro de redes locales y no se enrutan en Internet.')])

A['cidr-calculadora'] = dict(
 u=['Pasar un prefijo /n a máscara decimal para configurar un equipo o un router.',
    'Saber cuántos hosts caben en una red antes de diseñarla.',
    'Repasar la tabla de prefijos para un examen de redes.'],
 p=('¿Qué máscara y cuántos hosts tiene un /20?',
    ['Escribe 20 y calcula.',
     'Un /20 tiene 20 bits a 1: 11111111.11111111.11110000.00000000, que en decimal es 255.255.240.0.',
     'Quedan 12 bits de host: 2¹² = 4.096 direcciones, de las que 4.094 son utilizables.']),
 l=['Solo trabaja con el prefijo: para saber la red y el broadcast de una IP concreta, usa la calculadora IPv4.',
    'Las máscaras deben tener los unos seguidos. Una máscara como 255.255.0.255 no es válida.'],
 f=[('¿Cuántos hosts tiene un /24?', '256 direcciones y 254 hosts utilizables.'),
    ('¿Qué es el «tamaño de bloque»?', 'Cada cuántas direcciones empieza una nueva red con ese prefijo. Con /26, cada 64.')])

A['subnetting'] = dict(
 u=['Dividir una red en varias subredes iguales, por ejemplo una por departamento o aula.',
    'Resumir varias redes en una sola ruta (supernetting).',
    'Comprobar los ejercicios de subnetting de FP y certificaciones.'],
 p=('Dividir 192.168.1.0/24 en subredes /26.',
    ['Elige el modo «Dividir en subredes», escribe la red, el prefijo 24 y el nuevo prefijo 26.',
     'Pasar de /24 a /26 toma 2 bits prestados: 2² = 4 subredes de 64 direcciones.',
     'Resultado: 192.168.1.0/26, .64/26, .128/26 y .192/26, cada una con 62 hosts utilizables.']),
 l=['Divide en subredes del mismo tamaño. Si necesitas tamaños distintos (VLSM), empieza por la subred más grande y repite el cálculo con el espacio que queda.',
    'Para resumir redes, deben ser contiguas y estar alineadas; si no, el resumen incluirá direcciones que no son tuyas.'],
 f=[('¿Cuántas subredes salen al tomar n bits?', '2ⁿ subredes. Con 3 bits, 8.'),
    ('¿Qué modos tiene la herramienta?', 'Analizar una red, dividirla en subredes y resumir varias redes en una (supernetting).')])

A['ipv4-binario'] = dict(
 u=['Ver una IP y su máscara en binario para entender qué bits son de red y cuáles de host.',
    'Comprobar las conversiones de los ejercicios de redes.',
    'Explicar en clase cómo funciona la operación AND entre IP y máscara.'],
 p=('Convertir 192.168.1.25 con prefijo /24.',
    ['Escribe la IP y el prefijo, y calcula.',
     'Cada octeto se pasa a 8 bits: 192 = 11000000, 168 = 10101000, 1 = 00000001, 25 = 00011001.',
     'La máscara /24 queda 11111111.11111111.11111111.00000000: los 24 primeros bits son de red.']),
 l=['Cada octeto se muestra siempre con 8 bits, con ceros a la izquierda, para que se vea bien la alineación.',
    'Solo funciona con IPv4 escritas en decimal con puntos.'],
 f=[('¿Cómo se obtiene la red con el binario?', 'Haciendo un AND bit a bit entre la IP y la máscara: donde la máscara tiene 0, el resultado es 0.'),
    ('¿Por qué 8 bits por octeto?', 'Porque cada número de una IPv4 va de 0 a 255, que es lo que cabe en 8 bits.')])

A['binario-ipv4'] = dict(
 u=['Pasar a decimal una dirección escrita en binario en un ejercicio.',
    'Comprobar el resultado de una operación AND hecha a mano.',
    'Leer direcciones que aparecen en binario en apuntes o capturas de tráfico.'],
 p=('Convertir 11000000.10101000.00000001.00011001.',
    ['Escribe los cuatro octetos separados por puntos y calcula.',
     'Cada octeto se pasa a decimal sumando los pesos (128, 64, 32, 16, 8, 4, 2, 1): 11000000 = 192, 10101000 = 168, 00000001 = 1 y 00011001 = 25.',
     'Resultado: 192.168.1.25.']),
 l=['Cada octeto debe tener como máximo 8 bits y solo ceros y unos.',
    'No indica si la dirección es pública, privada o especial: para eso, analízala con la calculadora IPv4.'],
 f=[('¿Tengo que escribir los ceros de la izquierda?', 'Es lo recomendable para no confundirte, pero 1 y 00000001 valen lo mismo.'),
    ('¿Qué valor tiene 11111111?', '255.')])

A['mac-formateador'] = dict(
 u=['Escribir una dirección MAC en el formato que pide un router, un switch o un servidor DHCP.',
    'Normalizar listas de direcciones MAC copiadas de distintos sitios.',
    'Configurar filtros MAC o reservas de IP.'],
 p=('Formatear la MAC 001a2b3c4d5e.',
    ['Escríbela con o sin separadores y calcula.',
     'La herramienta la valida y la pasa a mayúsculas.',
     'Te la devuelve en cuatro formatos: 00:1A:2B:3C:4D:5E, 00-1A-2B-3C-4D-5E, 001A.2B3C.4D5E (estilo Cisco) y sin separadores.']),
 l=['Una MAC tiene 12 dígitos hexadecimales (0–9 y A–F). Si falta o sobra alguno, no es válida.',
    'Muchos móviles y portátiles usan direcciones MAC aleatorias por privacidad en cada red wifi, así que la MAC que ves en el router puede cambiar.'],
 f=[('¿Qué indican los primeros 6 dígitos?', 'Suelen identificar al fabricante de la tarjeta de red (el OUI).'),
    ('¿Dónde veo la MAC de mi ordenador?', 'En Windows, con el comando ipconfig /all; en Linux y Mac, con ip link o ifconfig.')])

A['puertos-protocolos'] = dict(
 u=['Recordar qué servicio usa un puerto que aparece en un firewall o en un registro.',
    'Repasar los puertos más habituales para un examen de redes o de seguridad.',
    'Saber qué puerto abrir para un servicio conocido.'],
 p=('¿Qué servicio usa el puerto 443?',
    ['Escribe 443 y calcula.',
     'La herramienta busca el puerto en su tabla de puertos habituales.',
     'Resultado: HTTPS, la web cifrada. Si escribes un puerto que no está en la tabla, como el 3306, te lo indica.']),
 l=['Incluye una selección de los puertos más conocidos, no la lista completa de IANA. Para puertos menos habituales, consulta la documentación del servicio.',
    'Que un puerto se asocie a un servicio no garantiza que lo use: cualquier programa puede escuchar en cualquier puerto.'],
 f=[('¿Qué diferencia hay entre TCP y UDP?', 'TCP garantiza que los datos lleguen y en orden (web, correo); UDP es más rápido pero no lo garantiza (DNS, juegos, vídeo en directo).'),
    ('¿Qué son los puertos bien conocidos?', 'Los del 0 al 1023, reservados para servicios estándar como HTTP (80), HTTPS (443) o SSH (22).')])

A['registros-dns'] = dict(
 u=['Entender qué registro crear al conectar un dominio a GitHub Pages, a un hosting o a un servicio de correo.',
    'Repasar los tipos de registros DNS para un examen.',
    'Preparar los datos antes de editar la zona DNS en el panel de tu proveedor.'],
 p=('Preparar un registro CNAME para que www apunte a tu web en GitHub Pages.',
    ['Elige el tipo CNAME y escribe el host (www) y el valor (tu-usuario.github.io).',
     'Pulsa Calcular: la herramienta te muestra el registro y explica para qué sirve ese tipo.',
     'Copia esos datos en el panel DNS de la empresa donde compraste el dominio.']),
 l=['La herramienta explica y prepara el registro, pero no consulta el DNS real ni comprueba si un dominio ya lo tiene configurado. Para eso usa el comando nslookup o un comprobador DNS.',
    'Los cambios de DNS pueden tardar desde unos minutos hasta 24–48 horas en verse en todo el mundo.'],
 f=[('¿Qué diferencia hay entre A y CNAME?', 'Un registro A apunta a una dirección IPv4; un CNAME apunta a otro nombre de dominio.'),
    ('¿Para qué sirve un registro TXT?', 'Para verificar la propiedad de un dominio (por ejemplo, en Google Search Console) y para configuraciones de correo como SPF.')])

A['tiempo-transferencia'] = dict(
 u=['Saber cuánto tardará en descargarse o subirse un archivo con tu conexión.',
    'Resolver ejercicios de redes sobre velocidad y tamaño.',
    'Comparar cuánto ganarías cambiando de tarifa de fibra.'],
 p=('¿Cuánto se tarda en descargar 700 MB con 100 Mbps?',
    ['Escribe 700, elige MB y pon 100 Mbps.',
     'Pasa el tamaño a bits: 700 MB × 8 = 5.600 megabits.',
     'Divide entre la velocidad: 5.600 ÷ 100 = 56 segundos.']),
 l=['Es un mínimo teórico: la latencia, el protocolo, el wifi y la carga del servidor hacen que la descarga real tarde más. La herramienta lo indica en el resultado.',
    'Las operadoras dan la velocidad en megabits (Mb) y los archivos se miden en megabytes (MB). Un byte son 8 bits; confundirlos multiplica o divide el resultado por 8.'],
 f=[('¿Por qué mi descarga va más lenta que mi tarifa?', 'Por el wifi, la saturación de la red, la velocidad del servidor de origen y la sobrecarga de los protocolos.'),
    ('¿Cuántos MB/s son 100 Mbps?', 'Unos 12,5 MB/s como máximo teórico.')])

A['http-status'] = dict(
 u=['Entender el error que da una web o una API (404, 500, 403…).',
    'Revisar redirecciones al cambiar las direcciones de una web.',
    'Estudiar los códigos HTTP en desarrollo web.'],
 p=('¿Qué significa el código 301?',
    ['Escribe 301 y pulsa Ejecutar.',
     'La herramienta indica su nombre y su categoría: «Moved Permanently», del grupo 3xx de redirecciones.',
     'Explica que el recurso se ha movido de forma permanente y que es la redirección recomendada para el SEO.']),
 l=['Explica el significado estándar de cada código, pero no comprueba el código que devuelve una web real.',
    'Algunas webs usan los códigos de forma poco estándar (por ejemplo, devuelven 200 en una página de error), así que interpreta siempre el contexto.'],
 f=[('¿Qué significan las cifras iniciales?', '1xx: información; 2xx: éxito; 3xx: redirección; 4xx: error del cliente; 5xx: error del servidor.'),
    ('¿Qué diferencia hay entre 301 y 302?', 'El 301 es permanente y los buscadores trasladan la página a la nueva dirección; el 302 es temporal.')])

A['parser-url'] = dict(
 u=['Ver por separado las partes de una URL larga: dominio, ruta, parámetros y ancla.',
    'Comprobar qué parámetros de seguimiento lleva un enlace.',
    'Depurar enlaces en desarrollo web.'],
 p=('Analizar https://ejemplo.com/ruta?x=1#inicio.',
    ['Pega la URL y pulsa Ejecutar.',
     'El navegador la descompone según el estándar de URL.',
     'Resultado: protocolo https:, host ejemplo.com, ruta /ruta, consulta ?x=1 y ancla #inicio.']),
 l=['La URL debe ser completa, con el protocolo (https://). Sin él, dará error.',
    'Muestra la cadena de consulta entera; si tiene muchos parámetros, puedes separarlos por el signo &.'],
 f=[('¿Qué es el «hash» o ancla?', 'La parte tras el #: indica una sección de la página y no se envía al servidor.'),
    ('¿Qué incluye el «host»?', 'El dominio y, si lo hay, el puerto (por ejemplo, localhost:8080).')])

A['utm-builder'] = dict(
 u=['Saber qué visitas llegan desde una campaña de correo, una red social o un cartel con QR.',
    'Comparar el rendimiento de varias publicaciones o anuncios.',
    'Crear enlaces etiquetados de forma coherente para todo un equipo.'],
 p=('Crear un enlace para una publicación de Instagram de la campaña «rebajas-enero».',
    ['Escribe en líneas separadas: la URL, la fuente (instagram), el medio (social) y la campaña (rebajas-enero).',
     'Pulsa Ejecutar: la herramienta añade los parámetros utm_source, utm_medium y utm_campaign.',
     'Resultado: https://ejemplo.com/?utm_source=instagram&utm_medium=social&utm_campaign=rebajas-enero.']),
 l=['Los parámetros UTM solo sirven si tu web tiene una herramienta de analítica que los lea, como Google Analytics. Sin ella no verás nada.',
    'Escribe siempre los valores en minúsculas y con el mismo criterio: «Instagram» e «instagram» se contarían como fuentes distintas. No uses UTM en enlaces internos de tu propia web.'],
 f=[('¿Qué son utm_term y utm_content?', 'Parámetros opcionales para distinguir palabras clave o variantes de un mismo anuncio. La herramienta crea los tres principales.'),
    ('¿Afectan al SEO?', 'No, si se usan en enlaces externos de campañas.')])

A['meta-tags'] = dict(
 u=['Crear el título y la descripción de una página para buscadores y redes sociales.',
    'Preparar las etiquetas Open Graph para que un enlace se vea bien al compartirlo.',
    'Revisar qué etiquetas básicas necesita una página nueva.'],
 p=('Crear las etiquetas de una página de contacto.',
    ['Escribe en tres líneas: el título, la descripción y la URL de la página.',
     'Pulsa Ejecutar: la herramienta genera la etiqueta title, la meta description y las etiquetas og:title, og:description y og:url.',
     'Copia el código en la sección &lt;head&gt; de tu página.']),
 l=['No genera la etiqueta og:image, que es la que muestra la imagen al compartir: añádela con la dirección de una imagen de 1200 × 630 px.',
    'Google puede reescribir el título y la descripción en sus resultados si considera que otros textos de la página encajan mejor con la búsqueda.'],
 f=[('¿Qué longitud deben tener?', 'Como orientación, el título hasta unos 60 caracteres y la descripción entre 120 y 160.'),
    ('¿La meta description mejora el posicionamiento?', 'No directamente, pero una buena descripción hace que más gente haga clic en tu resultado.')])

A['robots-generator'] = dict(
 u=['Crear el archivo robots.txt de una web nueva.',
    'Indicar a los buscadores dónde está el sitemap.',
    'Partir de una base correcta antes de añadir reglas propias.'],
 p=('Crear el robots.txt de una web con su sitemap.',
    ['Escribe la dirección completa del sitemap y pulsa Ejecutar.',
     'La herramienta genera un robots.txt que permite el rastreo de toda la web e indica el sitemap.',
     'Guárdalo como robots.txt en la raíz de tu dominio (tudominio.com/robots.txt).']),
 l=['Genera la configuración básica, que permite rastrear todo. Si quieres bloquear secciones, añade líneas Disallow: /carpeta/ a mano.',
    'robots.txt no oculta contenido: es una petición a los buscadores, y la página puede aparecer en resultados si otros la enlazan. Para que no se indexe, usa la etiqueta noindex.'],
 f=[('¿Qué pasa si no tengo robots.txt?', 'Los buscadores rastrean toda la web igualmente. Tenerlo es útil sobre todo para indicar el sitemap.'),
    ('¿Puedo bloquear la web entera?', 'Con «Disallow: /», pero ten cuidado: un error así puede hacer desaparecer tu web de Google.')])

A['sitemap-generator'] = dict(
 u=['Crear el sitemap de una web pequeña hecha a mano.',
    'Enviar a Google Search Console la lista de páginas que quieres que indexe.',
    'Preparar un sitemap para una sección nueva.'],
 p=('Crear un sitemap con la portada y la página de contacto.',
    ['Pega las URL completas, una por línea, y pulsa Ejecutar.',
     'La herramienta genera el XML con una etiqueta &lt;url&gt;&lt;loc&gt; por página, según el estándar de sitemaps.org.',
     'Guárdalo como sitemap.xml en la raíz de tu web y envíalo en Search Console.']),
 l=['Solo incluye las URL. No añade la fecha de última modificación (lastmod); si tu web cambia a menudo, añádela a mano.',
    'Un sitemap admite hasta 50.000 URL. Incluye solo páginas que quieras indexar y que respondan correctamente, sin redirecciones.'],
 f=[('¿Un sitemap mejora el posicionamiento?', 'No directamente, pero ayuda a Google a descubrir tus páginas, sobre todo en webs nuevas.'),
    ('¿Dónde lo envío?', 'En Google Search Console → Sitemaps, y además puedes indicarlo en tu robots.txt.')])

A['user-agent'] = dict(
 u=['Saber qué navegador y sistema operativo detecta una web.',
    'Dar esta información a soporte técnico cuando informas de un error.',
    'Probar cómo se identifica tu navegador en desarrollo web.'],
 p=('Consultar tu User-Agent.',
    ['Pulsa Ejecutar.',
     'La herramienta muestra la cadena que tu navegador envía a las webs.',
     'Busca en ella el nombre del sistema (Windows, Android, iPhone) y del navegador con su versión.']),
 l=['La cadena tiene un formato histórico confuso: casi todos los navegadores incluyen «Mozilla» y muchos «Safari» o «Chrome», aunque no lo sean.',
    'Se puede cambiar o falsear fácilmente, así que no sirve para identificar a nadie de forma fiable. Los navegadores modernos también la simplifican por privacidad.'],
 f=[('¿Se envía mi User-Agent a algún sitio?', 'La herramienta solo lo muestra; no lo guarda. Pero todas las webs que visitas lo reciben con cada petición.'),
    ('¿Por qué pone «Mozilla» si uso Chrome?', 'Por compatibilidad histórica: en los años 90 las webs comprobaban esa palabra para servir sus versiones modernas.')])

A['viewport-checker'] = dict(
 u=['Saber el tamaño real del área visible del navegador para diseñar o probar una web.',
    'Comprobar en qué punto de ruptura (breakpoint) del CSS estás.',
    'Ver la densidad de píxeles de tu pantalla.'],
 p=('Comprobar el viewport de tu móvil.',
    ['Abre la herramienta en el móvil y pulsa Ejecutar.',
     'Verás el ancho y el alto en píxeles CSS y la relación de píxeles (pixel ratio).',
     'Un móvil típico muestra un ancho de 360–430 px con un pixel ratio de 2 o 3, aunque su pantalla física tenga muchos más píxeles.']),
 l=['El valor cambia si giras el móvil, cambias el zoom o redimensionas la ventana: pulsa de nuevo para actualizarlo.',
    'Las barras del navegador en el móvil aparecen y desaparecen al hacer scroll, así que el alto puede variar.'],
 f=[('¿Qué es el pixel ratio?', 'Cuántos píxeles físicos usa la pantalla por cada píxel CSS. Con un ratio de 3, un elemento de 100 px CSS ocupa 300 píxeles reales.'),
    ('¿Qué breakpoints son habituales?', 'Muchos diseños cambian en torno a 640, 768, 1024 y 1280 px de ancho.')])

A['convertidor-fecha'] = dict(
 u=['Pasar fechas en formato ISO (2026-12-08) de una base de datos o una API al formato español.',
    'Saber el día de la semana y el nombre del mes de una fecha.',
    'Preparar fechas para documentos y formularios.'],
 p=('Convertir 2026-12-08.',
    ['Escribe la fecha en formato año-mes-día y pulsa Ejecutar.',
     'La herramienta la interpreta y la escribe al estilo español.',
     'Resultado: 08/12/2026, martes, mes de diciembre, año 2026.']),
 l=['La entrada debe estar en formato ISO (AAAA-MM-DD). Una fecha como 08/12/2026 puede interpretarse como 12 de agosto en sistemas estadounidenses.',
    'Trabaja con fechas, sin horas ni zonas horarias.'],
 f=[('¿Por qué se usa el formato ISO?', 'Porque no es ambiguo y, además, ordena bien alfabéticamente: 2026-01-15 va antes que 2026-02-01.'),
    ('¿Es la norma internacional?', 'Sí: es la norma ISO 8601.')])

A['dia-semana'] = dict(
 u=['Saber qué día cae un festivo, un cumpleaños o un examen.',
    'Planificar viajes o eventos en fechas futuras.',
    'Averiguar en qué día de la semana naciste.'],
 p=('¿Qué día de la semana es el 25 de diciembre de 2026?',
    ['Elige la fecha en el calendario y calcula.',
     'La herramienta usa el calendario gregoriano.',
     'Resultado: viernes, 25 de diciembre de 2026.']),
 l=['Para fechas anteriores a 1582 el calendario gregoriano no estaba en uso, así que el día calculado puede no coincidir con los documentos históricos.',
    'El resultado usa el idioma de tu navegador.'],
 f=[('¿Cómo sé si un año es bisiesto?', 'Si es divisible entre 4, salvo los divisibles entre 100 que no lo son entre 400. 2028 es bisiesto; 2100 no.'),
    ('¿Puedo consultar fechas futuras?', 'Sí, cualquier fecha.')])

A['diferencia-fechas'] = dict(
 u=['Contar los días que faltan para un examen, un viaje o una entrega.',
    'Calcular plazos de trámites o la duración de un contrato.',
    'Saber cuántos días han pasado desde una fecha.'],
 p=('¿Cuántos días hay entre el 8 de diciembre de 2026 y el 20 de junio de 2027?',
    ['Elige las dos fechas y calcula.',
     'La herramienta resta las fechas y pasa el resultado a días.',
     'Resultado: 194 días.']),
 l=['Cuenta días naturales, incluidos fines de semana y festivos. Los plazos administrativos en días hábiles no cuentan sábados, domingos ni festivos, y deben calcularse aparte.',
    'El resultado es la diferencia entre las fechas: no incluye a la vez el día inicial y el final. Si necesitas contar los dos, suma 1.'],
 f=[('¿Tiene en cuenta los años bisiestos?', 'Sí: usa el calendario real.'),
    ('¿Cuántas semanas son 194 días?', '27 semanas y 5 días (194 ÷ 7).')])

A['semana-iso'] = dict(
 u=['Saber el número de semana de una fecha para planificaciones, entregas o turnos de trabajo.',
    'Interpretar calendarios y plazos de empresa que usan semanas numeradas.',
    'Organizar la planificación de un curso por semanas.'],
 p=('¿Qué número de semana es el 1 de enero de 2027?',
    ['Escribe la fecha en formato AAAA-MM-DD y pulsa Ejecutar.',
     'La norma ISO 8601 dice que la semana 1 es la que contiene el primer jueves del año, y que las semanas empiezan en lunes.',
     'Resultado: semana 53. El 1 de enero de 2027 cae en viernes, así que todavía pertenece a la última semana de 2026.']),
 l=['Los primeros días de enero pueden pertenecer a la última semana del año anterior, y los últimos días de diciembre a la semana 1 del año siguiente.',
    'Otros sistemas (como algunos calendarios de Estados Unidos) empiezan las semanas en domingo y numeran de otra forma.'],
 f=[('¿Cuántas semanas tiene un año?', '52 o 53 semanas ISO. 2026 tiene 53.'),
    ('¿Por qué el jueves?', 'Porque así la semana 1 tiene siempre al menos cuatro días del año nuevo.')])

A['convertidor-horas-minutos'] = dict(
 u=['Pasar a horas y minutos la duración de una película, un vídeo o un trayecto.',
    'Calcular horas de trabajo o de estudio para un registro.',
    'Convertir tiempos para ejercicios de matemáticas.'],
 p=('Convertir 135 minutos.',
    ['Escribe 135 y pulsa Ejecutar.',
     'Divide entre 60: 135 ÷ 60 = 2 horas y sobran 15 minutos.',
     'Resultado: 2 h 15 min, que son 8.100 segundos.']),
 l=['No confundas el formato decimal con el de horas y minutos: 2,25 horas son 2 h 15 min, no 2 h 25 min.',
    'La herramienta convierte minutos; si tienes segundos, divídelos antes entre 60.'],
 f=[('¿Cómo paso 2 h 15 min a minutos?', 'Multiplica las horas por 60 y suma los minutos: 2 × 60 + 15 = 135.'),
    ('¿Cuántos minutos tiene un día?', '1.440.')])

A['cronometro'] = dict(
 u=['Medir cuánto tardas en hacer un ejercicio, una lectura o una tarea.',
    'Cronometrar exposiciones orales o ensayos de presentaciones.',
    'Medir tiempos en experimentos sencillos de clase.'],
 p=('Cronometrar una exposición oral.',
    ['Pulsa Iniciar al empezar a hablar.',
     'Pulsa Pausar si tienes que parar y vuelve a Iniciar para continuar.',
     'Al terminar, anota el tiempo y pulsa Reiniciar para la siguiente prueba.']),
 l=['El tiempo depende de que la pestaña siga abierta. Si cierras o recargas la página, se pierde.',
    'Los navegadores pueden ralentizar las pestañas en segundo plano. Para mediciones que requieran mucha precisión, usa un cronómetro físico o una app específica.'],
 f=[('¿Funciona sin conexión?', 'Una vez cargada la página, sí.'),
    ('¿Puedo guardar vueltas parciales?', 'No: el cronómetro mide un tiempo continuo con pausa y reinicio.')])

A['pomodoro'] = dict(
 u=['Estudiar o trabajar por bloques de concentración con descansos.',
    'Evitar la fatiga en sesiones largas frente al ordenador.',
    'Medir cuántos bloques de trabajo dedicas a una tarea.'],
 p=('Hacer una sesión de estudio con la técnica Pomodoro.',
    ['Pulsa Iniciar: empieza un bloque de 25 minutos. Trabaja sin interrupciones hasta que termine.',
     'Al terminar, toca un descanso de 5 minutos: levántate y aparta la vista de la pantalla.',
     'Cada cuatro bloques, haz un descanso más largo, de 15 a 30 minutos.']),
 l=['Mantén la pestaña abierta: si la cierras o recargas, el temporizador se reinicia. En móviles, al bloquear la pantalla el navegador puede pausarlo.',
    'La técnica funciona mejor si apartas el móvil y decides antes de empezar qué tarea harás en cada bloque.'],
 f=[('¿Quién inventó la técnica Pomodoro?', 'Francesco Cirillo, a finales de los años 80. Su nombre viene de un temporizador de cocina con forma de tomate.'),
    ('¿Puedo usar bloques más largos?', 'Esta herramienta usa los tiempos clásicos de 25 y 5 minutos. Para bloques de 45–50 minutos, usa la cuenta regresiva o la calculadora de tiempo de estudio.')])

A['cuenta-regresiva'] = dict(
 u=['Ver cuánto falta para un examen, unas vacaciones o una fecha límite.',
    'Proyectar una cuenta atrás en clase o en un evento.',
    'Motivarte con un plazo visible.'],
 p=('¿Cuánto falta para fin de año?',
    ['Escribe la fecha y hora objetivo, por ejemplo 2026-12-31 23:59:59, y pulsa Ejecutar.',
     'La herramienta resta la hora actual de tu dispositivo.',
     'Muestra el tiempo restante en días, horas, minutos y segundos.']),
 l=['Usa la hora de tu dispositivo y su zona horaria: si el reloj está mal, la cuenta también.',
    'Escribe la fecha en formato año-mes-día; otros formatos pueden interpretarse mal.'],
 f=[('¿Qué pasa cuando llega a cero?', 'Muestra que el tiempo ha terminado.'),
    ('¿Puedo poner solo la fecha?', 'Sí, pero es mejor indicar también la hora para saber exactamente cuándo termina.')])

A['reloj-mundial'] = dict(
 u=['Saber qué hora es en otro país antes de llamar o de una reunión en línea.',
    'Coordinar horarios con amigos o compañeros en el extranjero.',
    'Comprobar la hora de un evento retransmitido desde otro continente.'],
 p=('¿Qué hora es ahora en Nueva York?',
    ['Escribe la zona horaria America/New_York y pulsa Ejecutar.',
     'La herramienta usa la base de datos de zonas horarias de tu navegador, que incluye el horario de verano de cada país.',
     'Resultado: la fecha y la hora actuales en Nueva York, normalmente 6 horas menos que en la España peninsular.']),
 l=['Las zonas se escriben con su nombre oficial IANA (Continente/Ciudad), como Europe/Madrid, America/Mexico_City o Asia/Tokyo. Un nombre mal escrito da error.',
    'La diferencia horaria cambia unas semanas al año, porque cada país cambia al horario de verano en fechas distintas.'],
 f=[('¿Qué zona horaria tiene Canarias?', 'Atlantic/Canary, una hora menos que la península.'),
    ('¿Qué es UTC?', 'El tiempo universal coordinado, la referencia mundial. La España peninsular está en UTC+1 en invierno y UTC+2 en verano.')])

A['generador-numero'] = dict(
 u=['Hacer sorteos sencillos entre participantes numerados.',
    'Elegir al azar a quién le toca salir a la pizarra o en qué orden se expone.',
    'Generar números para juegos o ejercicios de probabilidad.'],
 p=('Sortear un premio entre 100 participantes numerados.',
    ['Escribe el rango «1 100» y pulsa Ejecutar.',
     'La herramienta elige un número entero al azar entre 1 y 100, ambos incluidos.',
     'Resultado: el número ganador, por ejemplo el 29.']),
 l=['Usa el generador aleatorio estándar del navegador, adecuado para sorteos informales y juegos, pero no para fines criptográficos.',
    'Para sorteos con valor legal o comercial, usa un sistema que deje constancia del proceso (por ejemplo, ante notario o con una plataforma de sorteos verificable).'],
 f=[('¿Se incluyen los extremos?', 'Sí: entre 1 y 100 puede salir tanto el 1 como el 100.'),
    ('¿Puede salir el mismo número dos veces?', 'Sí, en ejecuciones distintas: cada número es independiente del anterior.')])
