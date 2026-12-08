# Ampliación del contenido de seguridad, imagen, color y PDF. Comportamiento comprobado en la propia herramienta.
A = {}

A['generador-password'] = dict(
 u=['Crear una contraseña nueva y distinta para cada cuenta.',
    'Generar claves para routers wifi, bases de datos o servicios de prueba.',
    'Sustituir contraseñas débiles o repetidas después de una filtración.'],
 p=('Generar una contraseña de 16 caracteres.',
    ['Escribe 16 y pulsa Ejecutar.',
     'La herramienta elige cada carácter con el generador aleatorio criptográfico del navegador, entre mayúsculas, minúsculas, números y símbolos.',
     'Resultado: algo como xs*8Q4X3FPKzTJ#y. Guárdala directamente en tu gestor de contraseñas.']),
 l=['La herramienta omite caracteres que se confunden fácilmente (como la O y el 0, o la l y el 1). Esto reduce un poco las combinaciones, pero evita errores al copiarla a mano.',
    'Algunos servicios no aceptan ciertos símbolos o limitan la longitud. Si te rechaza la contraseña, genera otra o ajusta la longitud (entre 8 y 64).'],
 f=[('¿Qué longitud es segura?', 'Para cuentas importantes, 16 caracteres aleatorios o más. Lo que más protege es la longitud y no repetir contraseñas entre servicios.'),
    ('¿Se guarda la contraseña en algún sitio?', 'No: se genera en tu navegador y no se envía a ningún servidor.')])

A['generador-passphrase'] = dict(
 u=['Crear una contraseña fácil de recordar y de escribir, como la de tu ordenador o tu gestor de contraseñas.',
    'Generar claves que tengas que dictar o teclear en una tele o una consola.',
    'Sustituir contraseñas cortas y complicadas por otras largas y memorables.'],
 p=('Generar una frase de 5 palabras.',
    ['Escribe 5 y pulsa Ejecutar.',
     'La herramienta elige 5 palabras al azar de una lista de 220 y las une con guiones.',
     'Resultado: algo como «ballena-museo-avión-papel-antena», con una entropía aproximada de 39 bits.']),
 l=['Con una lista de 220 palabras, cada palabra aporta unos 7,8 bits. Para una clave muy importante, usa 7 palabras o más (unos 54 bits) o añade números y símbolos.',
    'Las palabras deben elegirse al azar, como hace la herramienta. Una frase que inventes tú («megustaelfutbol») es mucho más fácil de adivinar.'],
 f=[('¿Qué es la entropía?', 'Una medida de lo difícil que es adivinar la contraseña: cada bit extra duplica el número de intentos necesarios.'),
    ('¿Puedo quitar los guiones?', 'Sí, pero los separadores la hacen más fácil de leer y no la debilitan.')])

A['fortaleza-password'] = dict(
 u=['Revisar si una contraseña cumple los requisitos básicos antes de usarla.',
    'Explicar en clase qué hace que una contraseña sea más o menos segura.',
    'Comparar dos ideas de contraseña.'],
 p=('Analizar «Hola1234».',
    ['Escribe la contraseña y pulsa Ejecutar.',
     'La herramienta comprueba cinco criterios: 12 caracteres o más, mayúsculas, minúsculas, números y símbolos.',
     'Resultado: 3 de 5, «Media». Le falta longitud y algún símbolo, y además es un patrón muy común.']),
 l=['Es una comprobación de criterios básicos, no un análisis completo: una contraseña como «Contraseña2024!» cumple los cinco criterios y sin embargo es muy fácil de adivinar porque sigue un patrón típico.',
    'No compruebes aquí las contraseñas que ya usas de verdad. Aunque el análisis se hace en tu navegador, es una buena costumbre no escribir tus claves reales en ninguna web.'],
 f=[('¿Cómo sé si mi contraseña se ha filtrado?', 'Servicios como «Have I Been Pwned» o el propio gestor de contraseñas de tu navegador avisan si aparece en filtraciones conocidas.'),
    ('¿Qué es mejor, larga o complicada?', 'Larga: una frase de 5 o 6 palabras aleatorias suele ser más segura que 8 caracteres complicados.')])

A['generador-pin'] = dict(
 u=['Crear un código numérico para un candado de combinación, una caja fuerte o una app.',
    'Generar códigos de prueba para formularios o aplicaciones.',
    'Elegir un número al azar sin caer en fechas de cumpleaños.'],
 p=('Generar un PIN de 6 cifras.',
    ['Escribe 6 y pulsa Ejecutar.',
     'La herramienta elige cada cifra al azar.',
     'Resultado: algo como 664913. Si sale un patrón fácil (123456, 111111), genera otro.']),
 l=['Usa el generador aleatorio normal del navegador, suficiente para candados y códigos de uso diario. Para claves de seguridad importantes, usa el generador de contraseñas, que utiliza un generador criptográfico.',
    'El PIN de tu tarjeta bancaria lo asigna o lo cambia tu banco en sus canales oficiales; nunca lo escribas en una web.'],
 f=[('¿Cuántas combinaciones tiene un PIN de 6 cifras?', 'Un millón (10⁶). Uno de 4 cifras tiene 10.000.'),
    ('¿Qué longitud admite?', 'Entre 4 y 20 cifras.')])

A['cadena-aleatoria'] = dict(
 u=['Crear identificadores o códigos de invitación para una app o un evento.',
    'Generar valores de prueba para formularios y bases de datos.',
    'Crear nombres de archivo o claves temporales que no se repitan.'],
 p=('Generar una cadena de 16 caracteres.',
    ['Escribe 16 y pulsa Ejecutar.',
     'La herramienta combina al azar letras mayúsculas, minúsculas y números (admite de 4 a 256 caracteres).',
     'Resultado: algo como KYAtTqXnHKEVEMmc.']),
 l=['Para contraseñas de cuentas usa el generador de contraseñas, que incluye símbolos y está pensado para ese fin.',
    'Usa 57 caracteres posibles (sin los que se confunden, como O/0 o l/1) y el generador aleatorio criptográfico del navegador. Con 16 caracteres hay unas 1,2 × 10²⁸ combinaciones, más que suficiente para códigos únicos.'],
 f=[('¿Diferencia entre cadena aleatoria y UUID?', 'Un UUID tiene un formato estándar de 36 caracteres que reconocen los programas; una cadena aleatoria puede tener la longitud que quieras.'),
    ('¿Pueden salir dos iguales?', 'Con 16 caracteres, la probabilidad es prácticamente nula.')])

A['hash-sha256'] = dict(
 u=['Comprobar que un texto o un dato no ha cambiado comparando su huella.',
    'Generar identificadores a partir de un contenido.',
    'Estudiar funciones hash en clase de seguridad informática.'],
 p=('Calcular el SHA-256 de «hola».',
    ['Escribe «hola» y pulsa Ejecutar.',
     'La herramienta calcula el hash con la criptografía integrada del navegador.',
     'Resultado: b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79. Con «Hola» (en mayúscula) sale un resultado totalmente distinto.']),
 l=['Calcula el hash de un texto, no de un archivo. Para verificar la descarga de un programa, usa el comando de tu sistema (Get-FileHash en Windows o sha256sum en Linux).',
    'No uses un SHA-256 simple para guardar contraseñas: hay que usar funciones lentas y con «sal», como bcrypt o Argon2.'],
 f=[('¿Se puede «descifrar» un hash?', 'No: es una función de un solo sentido. Pero los textos cortos o comunes se pueden adivinar probando millones de combinaciones.'),
    ('¿Siempre tiene la misma longitud?', 'Sí: 64 caracteres hexadecimales (256 bits), sea cual sea el texto.')])

A['hash-sha512'] = dict(
 u=['Obtener una huella más larga de un texto cuando lo exige un sistema o una especificación.',
    'Comparar resultados con otros programas que usan SHA-512.',
    'Aprender las diferencias entre funciones hash.'],
 p=('Calcular el SHA-512 de «hola».',
    ['Escribe «hola» y pulsa Ejecutar.',
     'La herramienta calcula el hash con la criptografía del navegador.',
     'Resultado: una cadena de 128 caracteres hexadecimales. Cualquier cambio, aunque sea un espacio, la cambia por completo.']),
 l=['Igual que el SHA-256, sirve para textos. Para archivos, usa las herramientas de tu sistema operativo.',
    'No sustituye a una función específica para contraseñas (bcrypt, scrypt, Argon2).'],
 f=[('¿SHA-512 es más seguro que SHA-256?', 'Tiene una huella más larga, pero SHA-256 se considera seguro para casi todos los usos actuales. Elige el que te pida el sistema con el que trabajas.'),
    ('¿Por qué espacios y saltos de línea cambian el resultado?', 'Porque el hash se calcula sobre todos los caracteres, incluidos los invisibles.')])

A['comprimir-imagen'] = dict(
 u=['Reducir el peso de una foto para enviarla por correo o subirla a un formulario con límite.',
    'Aligerar las imágenes de una web para que cargue más rápido.',
    'Ahorrar espacio al guardar muchas fotos.'],
 p=('Comprimir una foto de 4 MB para un formulario que admite 1 MB.',
    ['Elige la imagen y pon una calidad de 70.',
     'Pulsa Ejecutar: la imagen se vuelve a codificar en formato WebP en tu navegador y se descarga.',
     'Comprueba el peso. Si aún supera 1 MB, baja la calidad a 60 o reduce las dimensiones. Si el formulario no acepta WebP, usa la herramienta de imagen a JPG, que también tiene control de calidad.']),
 l=['Con calidades por debajo de 50–60 empiezan a verse defectos, sobre todo en textos y bordes. Si la foto es muy grande, reducir las dimensiones ahorra mucho más.',
    'Al volver a codificar la imagen se pierden los metadatos EXIF (fecha, cámara y, a veces, la ubicación GPS). Suele ser una ventaja para la privacidad, pero tenlo en cuenta si los necesitas.'],
 f=[('¿En qué formato se guarda?', 'En WebP, que ocupa bastante menos que JPG o PNG con una calidad parecida. Para máxima compatibilidad, convierte a JPG.'),
    ('¿Se suben mis fotos?', 'No: se procesan en tu navegador.')])

A['redimensionar-imagen'] = dict(
 u=['Ajustar una foto al tamaño que pide una web, una plataforma o un documento.',
    'Reducir las dimensiones de imágenes enormes de la cámara del móvil.',
    'Preparar miniaturas o imágenes para redes sociales.'],
 p=('Reducir una foto de 4000 × 3000 px a 1200 px de ancho sin deformarla.',
    ['Calcula el alto proporcional: 3000 × 1200 ÷ 4000 = 900 px.',
     'Elige la imagen y escribe 1200 de ancho y 900 de alto.',
     'Pulsa Ejecutar y descarga el resultado, que se guarda en PNG y no estará deformado.']),
 l=['La herramienta usa exactamente el ancho y el alto que escribes, así que si no mantienes la proporción la imagen se deformará. Si dejas un campo vacío, se mantiene esa medida original, no se calcula automáticamente.',
    'Ampliar una imagen pequeña no añade detalle: se verá borrosa.'],
 f=[('¿Qué tamaño uso para una web?', 'Para imágenes a ancho completo, unos 1600–1920 px suelen bastar; para fotos dentro del texto, 800–1200 px.'),
    ('¿En qué formato se guarda?', 'En PNG, sin pérdida. Una foto en PNG puede pesar más que el JPG original aunque sea más pequeña: si quieres que pese poco, pásala después a JPG o WebP.')])

A['recortar-imagen'] = dict(
 u=['Quitar bordes o partes que sobran de una captura de pantalla.',
    'Sacar un fragmento concreto de una imagen para un trabajo o una presentación.',
    'Recortar varias imágenes exactamente igual usando las mismas coordenadas.'],
 p=('Recortar la zona central de 800 × 600 px de una imagen de 1200 × 1000 px.',
    ['Calcula la esquina superior izquierda: X = (1200 − 800) ÷ 2 = 200 y Y = (1000 − 600) ÷ 2 = 200.',
     'Escribe X = 200, Y = 200, Ancho = 800 y Alto = 600.',
     'Pulsa Ejecutar y descarga el recorte.']),
 l=['El recorte se hace por coordenadas en píxeles, no arrastrando un rectángulo. Para saber las coordenadas, puedes usar el visor de imágenes de tu sistema o el editor de Paint.',
    'Las coordenadas empiezan en la esquina superior izquierda (0, 0). Si la zona se sale de la imagen, el resultado tendrá partes vacías.'],
 f=[('¿Cómo sé el tamaño de mi imagen?', 'En Windows, haz clic derecho → Propiedades → Detalles. En Mac, ábrela en Vista Previa → Herramientas → Mostrar inspector.'),
    ('¿Se pierde calidad?', 'No: el recorte se guarda en PNG, un formato sin pérdida.')])

A['imagen-a-webp'] = dict(
 u=['Reducir el peso de las imágenes de una web: WebP suele ocupar un 25–35 % menos que JPG con calidad parecida.',
    'Mejorar la velocidad de carga para el SEO.',
    'Ahorrar espacio manteniendo la transparencia de los PNG.'],
 p=('Convertir un PNG de 800 KB de una web a WebP.',
    ['Elige la imagen y pon una calidad de 80.',
     'Pulsa Ejecutar: el navegador vuelve a codificar la imagen en WebP.',
     'Compara los pesos: el WebP suele ser mucho más ligero y mantiene la transparencia.']),
 l=['Algunos programas antiguos y ciertas plataformas todavía no aceptan WebP. Para enviar fotos a alguien o subirlas a un formulario, JPG sigue siendo lo más compatible.',
    'Safari en versiones antiguas no sabe generar WebP; si el resultado no se descarga como WebP, prueba con Chrome, Edge o Firefox.'],
 f=[('¿Todos los navegadores muestran WebP?', 'Sí, todos los navegadores actuales lo muestran.'),
    ('¿Mantiene la transparencia?', 'Sí: WebP admite transparencia, a diferencia de JPG.')])

A['imagen-a-jpg'] = dict(
 u=['Convertir una imagen WebP o PNG para subirla a un sitio que solo acepta JPG.',
    'Reducir el peso de capturas de pantalla o fotos guardadas en PNG.',
    'Enviar imágenes con la máxima compatibilidad.'],
 p=('Convertir a JPG un PNG con fondo transparente.',
    ['Elige la imagen y pon una calidad de 85.',
     'Pulsa Ejecutar: como JPG no admite transparencia, la herramienta rellena el fondo de blanco.',
     'Descarga el JPG y comprueba que el fondo blanco te sirve.']),
 l=['JPG no admite transparencia: las zonas transparentes pasan a blanco. Si necesitas mantenerla, usa PNG o WebP.',
    'JPG comprime con pérdida. Es ideal para fotos, pero en capturas con texto o en logotipos pueden aparecer pequeños defectos alrededor de las letras.'],
 f=[('¿Qué diferencia hay entre JPG y JPEG?', 'Ninguna: son dos extensiones del mismo formato.'),
    ('¿Qué calidad uso?', 'Entre 80 y 90 para un buen equilibrio entre peso y calidad.')])

A['imagen-a-png'] = dict(
 u=['Convertir una imagen a un formato sin pérdida para editarla varias veces.',
    'Convertir un WebP a PNG para abrirlo en programas que no admiten WebP.',
    'Guardar gráficos, logotipos o capturas con bordes nítidos.'],
 p=('Convertir un WebP descargado de una web a PNG.',
    ['Elige la imagen.',
     'Pulsa Ejecutar: la imagen se vuelve a guardar como PNG, manteniendo la transparencia.',
     'Descarga el PNG.']),
 l=['PNG no tiene pérdida, así que el valor de «Calidad» no le afecta. Convertir una foto a PNG suele hacer que pese bastante más.',
    'Convertir a PNG no recupera la calidad perdida: si el original era un JPG con defectos, el PNG los conserva.'],
 f=[('¿Cuándo uso PNG en lugar de JPG?', 'Para logotipos, gráficos, capturas con texto e imágenes con transparencia. Para fotos, mejor JPG o WebP.'),
    ('¿Mantiene la transparencia?', 'Sí.')])

A['filtro-imagen'] = dict(
 u=['Pasar una foto a blanco y negro o a tono sepia.',
    'Ajustar rápidamente el brillo o el contraste de una imagen oscura.',
    'Invertir los colores de un documento escaneado o de un gráfico.'],
 p=('Pasar una foto a blanco y negro.',
    ['Elige la imagen.',
     'Selecciona el filtro «Blanco y negro» en el desplegable.',
     'Pulsa Ejecutar y descarga el resultado.']),
 l=['Los filtros tienen una intensidad fija (por ejemplo, el brillo sube un 30 % y el contraste un 50 %); no hay un control para graduarlos. El resultado se guarda en PNG.',
    'Algunos navegadores antiguos no admiten filtros sobre imágenes; si el resultado sale igual que el original, prueba con otro navegador.'],
 f=[('¿Qué filtros hay?', 'Blanco y negro, sepia, contraste, brillo e invertir colores.'),
    ('¿Se modifica mi archivo original?', 'No: se descarga una copia nueva.')])

A['marca-agua-imagen'] = dict(
 u=['Firmar fotos propias antes de publicarlas en redes.',
    'Marcar documentos escaneados («COPIA», «SOLO PARA TRÁMITE X») antes de enviarlos.',
    'Proteger imágenes de productos o trabajos de diseño.'],
 p=('Marcar la foto de tu DNI con el texto «Solo para la inscripción del curso».',
    ['Elige la imagen y escribe el texto de la marca de agua.',
     'Pulsa Ejecutar: el texto se dibuja en blanco semitransparente en la esquina inferior izquierda, con un tamaño proporcional a la imagen.',
     'Descarga la copia marcada y envía esa, no el original.']),
 l=['Una marca de agua de texto se puede eliminar con programas de edición. Disuade el uso indebido, pero no lo impide.',
    'Marcar los documentos de identidad con su finalidad es una práctica recomendada: si alguien reutiliza la copia, se verá que era para otro trámite.'],
 f=[('¿Se suben mis fotos o mi DNI?', 'No: todo se procesa en tu navegador. Aun así, ten cuidado al enviar documentos de identidad.'),
    ('¿Puedo usar una imagen como marca de agua?', 'Esta herramienta usa texto.')])

A['base64-imagen'] = dict(
 u=['Incrustar una imagen pequeña directamente en un HTML, un CSS o un correo.',
    'Enviar una imagen dentro de un JSON o de una API que solo admite texto.',
    'Hacer pruebas de desarrollo sin tener que alojar el archivo.'],
 p=('Convertir un icono PNG pequeño en Base64 para usarlo en CSS.',
    ['Elige la imagen y pulsa Ejecutar.',
     'La herramienta genera una cadena que empieza por data:image/png;base64,…',
     'Úsala como background-image: url(data:image/png;base64,…) en tu CSS.']),
 l=['La cadena Base64 ocupa alrededor de un 33 % más que el archivo. Úsala solo con imágenes pequeñas, como iconos.',
    'Las imágenes incrustadas no se guardan en la caché del navegador por separado: si se repiten en muchas páginas, es mejor un archivo normal.'],
 f=[('¿Qué es una «data URL»?', 'Una dirección que contiene el propio archivo codificado, en lugar de apuntar a un archivo externo.'),
    ('¿Funciona en los correos electrónicos?', 'Algunos gestores de correo bloquean las imágenes en Base64. Para boletines, es mejor alojar las imágenes.')])

A['color-picker'] = dict(
 u=['Pasar un color de la guía de marca de HEX a RGB o HSL para usarlo en CSS.',
    'Entender cómo se compone un color (cuánto rojo, verde y azul tiene).',
    'Preparar variantes más claras u oscuras de un color a partir de su HSL.'],
 p=('Convertir #10b981 (un verde esmeralda).',
    ['Escribe #10b981 y pulsa Ejecutar.',
     'La herramienta lee los pares hexadecimales: 10 = 16, b9 = 185 y 81 = 129.',
     'Resultado: rgb(16, 185, 129) y hsl(160, 84%, 39%).']),
 l=['La conversión es exacta entre formatos, pero un mismo color puede verse distinto en cada pantalla según su calibración.',
    'Para impresión se usa CMYK, que no se calcula aquí: la conversión a CMYK depende del perfil de color de la imprenta.'],
 f=[('¿Para qué sirve HSL?', 'Para crear variantes fácilmente: cambiando solo la luminosidad (el último valor) obtienes el mismo color más claro u oscuro.'),
    ('¿Qué es un HEX de 3 cifras como #fff?', 'Una forma corta de #ffffff: cada cifra se duplica.')])

A['paleta-colores'] = dict(
 u=['Encontrar colores que combinen con el color principal de tu marca o de tu web.',
    'Elegir colores de acento para botones, enlaces o gráficos.',
    'Practicar la teoría del color en diseño.'],
 p=('Crear una paleta a partir de #10b981.',
    ['Escribe el color base y pulsa Ejecutar.',
     'La herramienta gira el tono en la rueda de color: dos análogos (±30°) y el complementario (180°), y calcula una versión clara y otra oscura.',
     'Resultado: #10b72c y #109bb7 (análogos), #b71048 (complementario), #6ef2c6 (claro) y #06422e (oscuro).']),
 l=['Es un punto de partida matemático. Antes de usar los colores, comprueba que el texto se lee bien sobre ellos con la herramienta de contraste.',
    'Los colores complementarios crean mucho contraste: úsalos en pequeñas cantidades, para destacar.'],
 f=[('¿Qué son los colores análogos?', 'Los que están cerca en la rueda de color. Combinan de forma tranquila y armoniosa.'),
    ('¿Puedo dejar el color base vacío?', 'Sí: la herramienta parte de un color de ejemplo.')])

A['gradiente-css'] = dict(
 u=['Crear el fondo degradado de una cabecera, un botón o una tarjeta.',
    'Obtener el código CSS sin recordar la sintaxis.',
    'Probar combinaciones de dos colores de marca.'],
 p=('Crear un degradado de #10b981 a #06b6d4.',
    ['Escribe los dos colores separados por un espacio y pulsa Ejecutar.',
     'La herramienta genera la propiedad con un ángulo de 135° (diagonal).',
     'Resultado: background: linear-gradient(135deg, #10b981, #06b6d4);. Cópiala en tu CSS.']),
 l=['Genera un degradado lineal de dos colores. Para más colores, añade más valores separados por comas dentro del paréntesis.',
    'Si pones texto encima, comprueba el contraste en las dos zonas del degradado, la más clara y la más oscura.'],
 f=[('¿Cómo cambio la dirección?', 'Cambia el ángulo: 90deg va de izquierda a derecha y 180deg de arriba abajo.'),
    ('¿Funciona en todos los navegadores?', 'Sí: linear-gradient funciona en todos los navegadores actuales.')])

A['color-contrast'] = dict(
 u=['Comprobar que un texto se lee bien sobre un fondo, según las pautas de accesibilidad WCAG.',
    'Elegir colores de botones y enlaces accesibles.',
    'Revisar el diseño de una web antes de publicarla.'],
 p=('¿Se puede usar texto gris #777777 sobre fondo blanco?',
    ['Escribe «#777777, #ffffff» y pulsa Ejecutar.',
     'La herramienta calcula la luminancia de los dos colores y su relación.',
     'Resultado: 4,48:1. No llega al 4,5:1 que exige el nivel AA para texto normal. Oscurécelo un poco, por ejemplo a #767676.']),
 l=['Solo comprueba dos colores planos. Con imágenes o degradados de fondo, mide el contraste en la zona más desfavorable.',
    'El contraste es un requisito mínimo: el tamaño de letra, el grosor y el espaciado también influyen en la legibilidad.'],
 f=[('¿Qué ratios pide WCAG?', 'Nivel AA: 4,5:1 para texto normal y 3:1 para texto grande. Nivel AAA: 7:1 y 4,5:1.'),
    ('¿Qué se considera texto grande?', 'Unos 24 px en peso normal o 18,7 px en negrita.')])

A['generador-favicon'] = dict(
 u=['Crear un icono provisional para una web nueva o un proyecto de clase.',
    'Tener un favicon ligero en formato SVG que se ve nítido a cualquier tamaño.',
    'Diferenciar pestañas de proyectos de prueba.'],
 p=('Crear un favicon con la letra «A».',
    ['Escribe la letra o el símbolo y pulsa Ejecutar.',
     'La herramienta genera el código de un SVG: un cuadrado redondeado verde con la letra centrada.',
     'Guarda el código como favicon.svg y enlázalo en tu web con &lt;link rel="icon" href="/favicon.svg" type="image/svg+xml"&gt;.']),
 l=['Algunos sistemas antiguos y ciertos usos (como el icono de pantalla de inicio en iPhone) necesitan además una versión PNG.',
    'El color y la forma son fijos. Si sabes algo de SVG, puedes cambiar el color en el atributo fill.'],
 f=[('¿Qué es un favicon?', 'El pequeño icono que aparece en la pestaña del navegador y en los marcadores.'),
    ('¿Puedo usar un emoji?', 'Sí, aunque cada sistema lo dibuja con su propio estilo.')])

A['generador-placeholder'] = dict(
 u=['Rellenar los huecos de imagen de una maqueta o un prototipo.',
    'Probar cómo queda un diseño con imágenes de distintos tamaños.',
    'Crear imágenes de ejemplo para una presentación.'],
 p=('Crear una imagen de muestra con el texto «Banner».',
    ['Escribe el texto y pulsa Ejecutar.',
     'La herramienta genera una dirección del servicio placehold.co con una imagen de 600 × 400 px y tu texto.',
     'Usa esa dirección en el atributo src de una imagen de tu maqueta. Puedes cambiar el tamaño en la propia dirección.']),
 l=['La imagen la sirve un servicio externo, placehold.co. Si lo usas en una web, cada visitante se conectará a ese servicio. Úsalo solo en maquetas y prototipos, nunca en una web publicada.',
    'Si el servicio externo deja de funcionar, la imagen no se verá.'],
 f=[('¿Cómo cambio el tamaño?', 'Cambia el 600x400 de la dirección por el tamaño que quieras.'),
    ('¿Hay alternativa sin servicios externos?', 'Sí: un rectángulo con color de fondo en CSS o una imagen SVG propia.')])

A['generador-qr-plus'] = dict(
 u=['Crear un QR que lleve a tu web, a un formulario o a una carta de restaurante.',
    'Compartir una dirección larga para escanearla desde el móvil.',
    'Poner un QR en un cartel, un trabajo o una presentación.'],
 p=('Crear un QR para la web de un proyecto.',
    ['Escribe la dirección completa, con https://, y pulsa Ejecutar.',
     'La herramienta genera el código QR en tu navegador, sin servicios externos.',
     'Descárgalo y escanéalo con tu móvil antes de imprimirlo para comprobar que funciona.']),
 l=['Cuanto más largo es el texto, más denso es el QR y más difícil de leer cuando se imprime pequeño. Acorta las direcciones largas si puedes.',
    'Es un QR estático: si la dirección cambia, tendrás que generar uno nuevo. Los QR «dinámicos» que se pueden editar dependen de servicios de terceros.'],
 f=[('¿Caduca el código QR?', 'No: un QR estático funciona siempre mientras exista la dirección a la que apunta.'),
    ('¿A qué tamaño lo imprimo?', 'Al menos 2 × 2 cm para leerlo de cerca; más grande si se va a escanear a distancia.')])

A['unir-pdf'] = dict(
 u=['Juntar en un solo archivo los documentos que pide una matrícula, una beca o una oferta de trabajo.',
    'Unir los capítulos de un trabajo o los temas de unos apuntes.',
    'Combinar varias facturas en un único PDF.'],
 p=('Unir DNI.pdf, titulo.pdf y certificado.pdf en un solo archivo.',
    ['Selecciona los tres PDF a la vez (mantén pulsado Ctrl o Cmd al hacer clic).',
     'Pulsa Ejecutar: la herramienta copia todas las páginas de cada archivo, uno detrás de otro.',
     'Descarga pdf-unido.pdf y comprueba el orden de las páginas.']),
 l=['Los archivos se unen en el orden en que los selecciona tu sistema, que no siempre es el que esperas. Si el orden importa, nombra los archivos 1-…, 2-…, 3-… antes de elegirlos.',
    'Los PDF protegidos con contraseña no se pueden unir sin desbloquearlos antes. Hacen falta al menos dos archivos.'],
 f=[('¿Se suben mis documentos?', 'No: se unen en tu navegador. Es importante cuando son documentos personales.'),
    ('¿Se pierden los enlaces o formularios?', 'Las páginas se copian tal cual, pero algunos formularios rellenables o marcadores pueden no conservarse.')])

A['dividir-pdf'] = dict(
 u=['Separar las páginas de un escaneo hecho todo junto.',
    'Enviar solo una página de un documento largo.',
    'Separar facturas o certificados que vienen en un único PDF.'],
 p=('Separar un PDF de 4 páginas.',
    ['Elige el PDF y pulsa Ejecutar.',
     'La herramienta crea un archivo por cada página: pagina-1.pdf, pagina-2.pdf, pagina-3.pdf y pagina-4.pdf.',
     'Si el navegador pregunta si permites descargar varios archivos, acéptalo.']),
 l=['Divide siempre en páginas sueltas. Si un documento tiene muchas páginas, se descargarán muchos archivos.',
    'Para quedarte con un rango de páginas (por ejemplo, de la 3 a la 7), divide el PDF y vuelve a unir solo las que necesitas con la herramienta de unir PDF.'],
 f=[('¿Pierde calidad?', 'No: las páginas se copian sin volver a comprimirlas.'),
    ('¿Funciona con PDF protegidos?', 'No con los que tienen contraseña de apertura.')])

A['comprimir-pdf'] = dict(
 u=['Intentar reducir un PDF que supera el límite de un formulario o de un correo.',
    'Optimizar la estructura de PDF generados por algunos programas.',
    'Comprobar rápidamente si un PDF tiene margen de optimización.'],
 p=('Optimizar un PDF de 3 MB exportado desde un programa de oficina.',
    ['Elige el PDF y pulsa Ejecutar.',
     'La herramienta vuelve a guardar el archivo agrupando sus objetos internos de forma más compacta.',
     'Descarga pdf-optimizado.pdf y compara el tamaño con el original.']),
 l=['Esta herramienta optimiza la estructura del PDF, pero no recomprime las imágenes. En PDF formados sobre todo por fotos o escaneos, la reducción puede ser pequeña o nula.',
    'Si el escaneo pesa mucho, suele funcionar mejor volver a escanear a 150–200 ppp, o convertir las páginas en imágenes, comprimirlas y volver a montarlas con la herramienta de imágenes a PDF.'],
 f=[('¿Por qué mi PDF casi no se reduce?', 'Porque el peso suele estar en las imágenes, y esta herramienta no las recomprime.'),
    ('¿Se pierde calidad?', 'No: la optimización de la estructura no altera el contenido.')])

A['imagenes-a-pdf'] = dict(
 u=['Convertir fotos de documentos hechas con el móvil en un único PDF para enviarlo.',
    'Entregar ejercicios hechos a mano y fotografiados.',
    'Crear un PDF con capturas de pantalla.'],
 p=('Convertir tres fotos de unos apuntes en un PDF.',
    ['Selecciona las tres imágenes a la vez.',
     'Pulsa Ejecutar: la herramienta descarga la biblioteca jsPDF y coloca cada imagen en una página A4, ajustada para que quepa entera.',
     'Descarga el PDF y revisa el orden.']),
 l=['Las imágenes se añaden en el orden en que las selecciona tu sistema. Si importa, nombra los archivos 1, 2, 3… antes de elegirlos.',
    'Las fotos de móvil pesan mucho: si el PDF debe ocupar poco, comprime o reduce las imágenes antes.'],
 f=[('¿Puedo poner varias imágenes por página?', 'No: la herramienta coloca una imagen por página.'),
    ('¿Se suben mis fotos?', 'No: el PDF se crea en tu navegador.')])

A['pdf-a-imagen'] = dict(
 u=['Sacar una página de un PDF como imagen para una presentación o una red social.',
    'Ver un PDF en un dispositivo o una app que no lo abre.',
    'Crear miniaturas de documentos.'],
 p=('Convertir las páginas de un PDF en imágenes.',
    ['Elige el PDF y pulsa Ejecutar.',
     'La herramienta descarga el motor de lectura de PDF (pdf.js) y dibuja cada página en tu navegador.',
     'Aparece un botón por página: pulsa el de cada página que necesites para descargarla en PNG.']),
 l=['Para dibujar las páginas, la herramienta descarga la biblioteca pdf.js desde cdnjs. Solo se descarga el programa; tu PDF no sale de tu dispositivo.',
    'Los documentos con muchas páginas pueden tardar y consumir bastante memoria en móviles.'],
 f=[('¿Las imágenes tienen buena calidad?', 'Suficiente para verlas en pantalla. Para imprimir a gran tamaño, es mejor el PDF original.'),
    ('¿Se puede editar el texto de la imagen?', 'No: el texto pasa a ser parte de la imagen.')])

A['pdf-info'] = dict(
 u=['Saber cuántas páginas tiene un PDF antes de imprimirlo.',
    'Comprobar si un archivo cumple el límite de tamaño de un formulario.',
    'Revisar rápidamente un documento sin abrirlo entero.'],
 p=('Comprobar si un PDF cabe en un formulario que admite 5 MB.',
    ['Elige el PDF y pulsa Ejecutar.',
     'La herramienta abre el documento en tu navegador y cuenta sus páginas.',
     'Resultado: el número de páginas y el tamaño en MB. Si supera el límite, prueba con la herramienta de comprimir PDF.']),
 l=['El tamaño se muestra en MB calculados con divisiones de 1.024. Algunos formularios usan múltiplos de 1.000, así que puede haber pequeñas diferencias en el límite.',
    'No muestra metadatos como el autor o la fecha de creación.'],
 f=[('¿Funciona con PDF protegidos?', 'Los que tienen contraseña de apertura pueden dar error.'),
    ('¿Se sube el archivo?', 'No: se analiza en tu navegador.')])

A['texto-a-pdf'] = dict(
 u=['Convertir unas notas o un texto en un PDF para enviarlo o imprimirlo.',
    'Crear un documento rápido sin abrir un procesador de textos.',
    'Guardar en PDF un texto copiado de una web o un correo.'],
 p=('Convertir unas instrucciones en un PDF.',
    ['Escribe o pega el texto en el cuadro.',
     'Pulsa Ejecutar: la herramienta descarga la biblioteca jsPDF y crea el documento en tu navegador.',
     'Descarga el PDF y revísalo.']),
 l=['Crea un PDF de texto sencillo en una sola página A4, sin negritas, imágenes ni tablas. Si el texto ocupa más de una página, lo que no cabe queda cortado: divide los textos largos o usa un procesador de textos.',
    'La biblioteca jsPDF se descarga desde jsDelivr la primera vez; tu texto no se envía a ningún servidor.'],
 f=[('¿Se ajustan las líneas largas?', 'Sí: el texto se reparte en líneas para que quepa en la página.'),
    ('¿Puedo cargar un archivo .txt?', 'Abre el archivo, copia su contenido y pégalo en el cuadro: la herramienta convierte el texto escrito en el cuadro.')])
