T = {}

# ---------- Seguridad ----------
T['generador-password'] = dict(
 kicker='Seguridad · Contraseñas',
 desc='Genera contraseñas aleatorias de 8 a 64 caracteres con el generador criptográfico del navegador. Qué longitud elegir y por qué.',
 h2='Generar una contraseña segura',
 intro=['Indica la longitud (entre 8 y 64 caracteres) y obtén una contraseña aleatoria con mayúsculas, minúsculas, números y símbolos. Se genera en tu dispositivo y no se envía a ningún sitio.'],
 how=['Se usa <code>crypto.getRandomValues</code>, el generador aleatorio criptográfico del navegador, sobre un alfabeto de 70 caracteres. Se excluyen los que se confunden fácilmente (0, O, 1, l, I).',
      'Cada carácter aporta unos 6,1 bits de entropía: una contraseña de 16 caracteres tiene unos 98 bits, muy por encima de lo que se puede romper por fuerza bruta.'],
 ex=[('8','≈ 49 bits · mínimo aceptable solo con 2FA'),('12','≈ 74 bits · buena para cuentas normales'),('16','≈ 98 bits · recomendada'),('24','≈ 147 bits · para claves maestras o de servicio')],
 ex_head=('Longitud','Seguridad aproximada'),
 tips=['Usa una contraseña distinta en cada servicio y guárdalas en un gestor de contraseñas.','Activa la verificación en dos pasos (2FA) en las cuentas importantes: protege incluso si la contraseña se filtra.','Si una web no acepta algún símbolo, genera otra contraseña o súbele la longitud.'],
 faq=[('¿AppQuickUtils guarda las contraseñas?','No. Se generan en tu navegador y desaparecen al cerrar la página.'),('¿Es mejor una contraseña larga o una con símbolos?','La longitud pesa más. 16 caracteres aleatorios son mucho más seguros que 8 con símbolos.')],
 rel=['generador-passphrase','fortaleza-password','cadena-aleatoria'],
 guides=[('crear-contrasenas-mas-seguras','Guía: crear contraseñas más seguras')])

T['generador-passphrase'] = dict(
 kicker='Seguridad · Contraseñas',
 desc='Genera frases de contraseña con palabras en español elegidas al azar de forma criptográfica. Fáciles de recordar y difíciles de adivinar.',
 h2='Generar una frase de contraseña (passphrase)',
 intro=['Una passphrase combina varias palabras al azar, como <code>tigre-lámpara-nube-río-pizarra</code>. Es tan segura como una contraseña larga y mucho más fácil de recordar. Indica cuántas palabras quieres (de 3 a 10; por defecto, 5).'],
 how=['Cada palabra se elige con <code>crypto.getRandomValues</code> de una lista de 220 palabras comunes en español. Cada palabra aporta unos 7,8 bits de entropía: 5 palabras dan unos 39 bits y 7 palabras, unos 54 bits.',
      'La seguridad depende de que las palabras se elijan <strong>al azar</strong>. Una frase que inventas tú («mi-perro-se-llama-toby») es mucho más fácil de adivinar.'],
 ex=[('4 palabras','≈ 31 bits · solo con 2FA'),('5 palabras','≈ 39 bits · uso normal con 2FA'),('7 palabras','≈ 54 bits · recomendada'),('10 palabras','≈ 78 bits · clave maestra')],
 ex_head=('Palabras','Seguridad aproximada'),
 tips=['Para la contraseña maestra de un gestor, usa 8 palabras o más.','Puedes añadir un número o una mayúscula si la web lo exige, pero no hace falta para que sea segura.','No cambies palabras por otras «que te gusten más»: eso reduce el azar.'],
 faq=[('¿Por qué es más fácil de recordar?','Porque el cerebro recuerda mejor imágenes y palabras que secuencias de caracteres sin sentido.'),('¿Es mejor que una contraseña aleatoria?','Con la misma entropía son igual de seguras. La passphrase es más cómoda de escribir y recordar.')],
 rel=['generador-password','fortaleza-password','generador-pin'],
 guides=[('crear-contrasenas-mas-seguras','Guía: crear contraseñas más seguras')])

T['fortaleza-password'] = dict(
 kicker='Seguridad · Contraseñas',
 desc='Evalúa la fortaleza de una contraseña según longitud, mayúsculas, minúsculas, números y símbolos. Se analiza en local.',
 h2='Comprobar la fortaleza de una contraseña',
 intro=['Escribe una contraseña y obtén una puntuación del 0 al 5 con una valoración: débil, media o fuerte. El análisis se hace en tu navegador; la contraseña no sale de tu dispositivo.'],
 how=['Se suma un punto por cada criterio: 12 o más caracteres, alguna mayúscula, alguna minúscula, algún número y algún símbolo. De 4 a 5 puntos es fuerte, 3 es media y 2 o menos es débil.',
      'Es una comprobación básica: no detecta palabras de diccionario ni contraseñas filtradas. «Password2024!» cumple todos los criterios y aun así es una de las más usadas.'],
 ex=[('123456','1/5 · débil'),('verano2024','2/5 · débil'),('Verano2024','3/5 · media'),('Verano2024!x','5/5 · fuerte, pero predecible'),('k7#Qm2!vRx9p','5/5 · fuerte y aleatoria')],
 ex_head=('Contraseña','Resultado'),
 tips=['No escribas aquí tu contraseña real de banco o correo: comprueba una parecida.','La forma más segura de tener una contraseña fuerte es generarla al azar con un gestor o con el generador de contraseñas.','Evita nombres, fechas, equipos de fútbol y patrones de teclado como «qwerty».'],
 faq=[('¿Se envía la contraseña?','No. El análisis es local y no se guarda nada.'),('¿Una puntuación 5/5 garantiza que es segura?','No. Indica que cumple criterios básicos; la longitud y la aleatoriedad importan más.')],
 rel=['generador-password','generador-passphrase','hash-sha256'],
 guides=[('crear-contrasenas-mas-seguras','Guía: crear contraseñas más seguras')])

T['generador-pin'] = dict(
 kicker='Seguridad · Códigos',
 desc='Genera códigos PIN numéricos aleatorios de 4 a 20 cifras. PIN que debes evitar y cuántas combinaciones tiene cada longitud.',
 h2='Generar un PIN aleatorio',
 intro=['Indica la longitud (de 4 a 20 cifras) y obtén un PIN aleatorio para una tarjeta SIM, un candado, una alarma o el bloqueo del móvil.'],
 how=['Cada cifra se elige al azar entre 0 y 9. Un PIN de n cifras tiene 10ⁿ combinaciones: 10.000 con 4 cifras y 1.000.000 con 6.'],
 ex=[('4 cifras','10.000 combinaciones'),('6 cifras','1.000.000 combinaciones'),('8 cifras','100.000.000 combinaciones')],
 ex_head=('Longitud','Combinaciones'),
 tips=['Evita 1234, 0000, 1111, años de nacimiento y fechas: son los primeros que se prueban.','Para el móvil, usa al menos 6 cifras.','No reutilices el PIN de la tarjeta bancaria en otros dispositivos.'],
 faq=[('¿Un PIN es tan seguro como una contraseña?','Solo cuando el dispositivo bloquea tras varios intentos fallidos. Sin ese límite, un PIN corto se adivina rápido.'),('¿Se guarda el PIN generado?','No. Se genera en tu navegador.')],
 rel=['generador-password','cadena-aleatoria','generador-numero'])

T['cadena-aleatoria'] = dict(
 kicker='Seguridad · Tokens',
 desc='Genera cadenas aleatorias alfanuméricas de 4 a 256 caracteres para tokens, claves de API de prueba y códigos de invitación.',
 h2='Generar una cadena aleatoria',
 intro=['Indica una longitud y obtén una cadena de letras y números al azar, sin símbolos. Es útil para tokens de prueba, nombres de archivo únicos, códigos de invitación o semillas.'],
 how=['Se usa el generador criptográfico del navegador sobre un alfabeto de 57 caracteres alfanuméricos que excluye los ambiguos (0, O, 1, l, I). Cada carácter aporta unos 5,8 bits de entropía.'],
 ex=[('8','código corto, por ejemplo de invitación'),('16','≈ 93 bits · token de sesión de prueba'),('32','≈ 187 bits · clave secreta de desarrollo'),('64','≈ 373 bits')],
 ex_head=('Longitud','Uso típico'),
 tips=['Al no tener símbolos, las cadenas se pueden usar en URLs y nombres de archivo sin codificar.','Para claves de producción, genera los secretos en el propio servidor o en el gestor de secretos de tu plataforma.','Si necesitas un identificador con formato estándar, usa el generador de UUID.'],
 faq=[('¿Es realmente aleatoria?','Sí. Usa la API criptográfica del navegador, no Math.random.'),('¿Puedo incluir símbolos?','Para eso usa el generador de contraseñas.')],
 rel=['generador-uuid','generador-password','hash-sha256'])

T['hash-sha256'] = dict(
 kicker='Seguridad · Hash',
 desc='Calcula el hash SHA-256 de un texto en tu navegador. Qué es un hash, para qué sirve y por qué no se puede revertir.',
 h2='Calcular el hash SHA-256 de un texto',
 intro=['Escribe un texto y obtén su hash SHA-256: una huella de 64 caracteres hexadecimales. El mismo texto da siempre el mismo hash, y un cambio mínimo produce uno completamente distinto.'],
 how=['Se calcula con la Web Crypto API (<code>crypto.subtle.digest("SHA-256")</code>) sobre los bytes UTF-8 del texto. SHA-256 pertenece a la familia SHA-2 y produce 256 bits.',
      'Un hash es de un solo sentido: no se puede «descifrar». Para comprobar algo, se calcula el hash del candidato y se compara.'],
 ex=[('(texto vacío)','e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'),('hola','b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79'),('Hola','e633f4fc79badea1dc5db970cf397c8248bac47cc3acf9915ba60b5d76b0e88f')],
 ex_head=('Texto','SHA-256'),
 tips=['Un espacio o un salto de línea al final cambian el hash por completo. Revísalo si no te coincide.','No guardes contraseñas con SHA-256 a secas: usa algoritmos lentos con sal, como bcrypt o Argon2.','Para verificar una descarga, el hash debe calcularse sobre el archivo, no sobre su nombre.'],
 faq=[('¿Se puede revertir un hash?','No. Solo se puede probar textos hasta encontrar uno con el mismo hash, por eso las contraseñas cortas son vulnerables.'),('¿SHA-256 es seguro?','Sí, para integridad y firmas digitales sigue considerándose seguro.')],
 rel=['hash-sha512','base64-codificador','generador-password'])

T['hash-sha512'] = dict(
 kicker='Seguridad · Hash',
 desc='Calcula el hash SHA-512 de un texto en tu navegador. Diferencias con SHA-256 y cuándo usar cada uno.',
 h2='Calcular el hash SHA-512 de un texto',
 intro=['Obtén el hash SHA-512 de cualquier texto: 128 caracteres hexadecimales (512 bits). Se calcula en tu navegador con la Web Crypto API.'],
 how=['SHA-512 forma parte de SHA-2, como SHA-256, pero trabaja con palabras de 64 bits y produce una huella del doble de longitud. En procesadores de 64 bits suele ser incluso más rápido que SHA-256.'],
 ex=[('(texto vacío)','cf83e1357eefb8bdf1542850d66d8007d620e4050b5715dc83f4a921d36ce9ce… (128 caracteres)'),('abc','ddaf35a193617abacc417349ae204131… (128 caracteres)')],
 ex_head=('Texto','SHA-512 (inicio)'),
 tips=['Para la mayoría de usos (integridad, firmas, comparar datos), SHA-256 es suficiente y más corto.','SHA-512 se usa en algunos sistemas Linux para las contraseñas, siempre con sal y miles de iteraciones.','El hash distingue mayúsculas: «abc» y «ABC» dan resultados distintos.'],
 faq=[('¿SHA-512 es más seguro que SHA-256?','Tiene más margen teórico, pero los dos son seguros hoy en día.'),('¿Qué es SHA-512/256?','Una variante que usa el algoritmo de SHA-512 y recorta la salida a 256 bits.')],
 rel=['hash-sha256','generador-uuid','cadena-aleatoria'])

# ---------- Imágenes y color ----------
T['comprimir-imagen'] = dict(
 kicker='Imágenes · Optimización',
 desc='Comprime imágenes en el navegador convirtiéndolas a WebP con la calidad que elijas. Qué calidad usar para web, correo o trabajos.',
 h2='Comprimir una imagen sin instalar nada',
 intro=['Sube una foto JPG o PNG, elige una calidad del 1 al 100 (por defecto, 75) y descarga una versión WebP mucho más ligera. La imagen se procesa en tu dispositivo, sin subirla a ningún servidor.'],
 how=['La imagen se dibuja en un <code>canvas</code> y se exporta en formato WebP con la calidad indicada. WebP suele ocupar entre un 25 % y un 35 % menos que un JPG de calidad visual parecida.',
      'Si además la imagen es muy grande (por ejemplo, 4000 px de una cámara de móvil), redimensionarla a 1600–2000 px reduce el peso mucho más que bajar la calidad.'],
 ex=[('Foto de móvil de 4 MB, calidad 75','≈ 400–800 KB'),('Captura PNG de 1,2 MB, calidad 80','≈ 150–300 KB'),('Calidad 90','casi sin diferencia visual, menos ahorro'),('Calidad 40','mucho ahorro, se notan artefactos')],
 ex_head=('Caso','Resultado aproximado'),
 tips=['Para una web, una calidad de 70–80 suele ser el mejor equilibrio.','Al convertir a WebP se eliminan los metadatos EXIF (ubicación GPS, modelo de cámara).','Si necesitas seguir en JPG por compatibilidad, usa el conversor a JPG con calidad 80.'],
 faq=[('¿Mi imagen se sube a internet?','No. Todo el proceso ocurre en el navegador.'),('¿WebP funciona en todas partes?','Sí en todos los navegadores actuales. Algunos programas antiguos de escritorio no lo abren.')],
 rel=['redimensionar-imagen','imagen-a-webp','imagen-a-jpg'],
 guides=[('comprimir-imagenes-sin-perder-demasiada-calidad','Guía: comprimir imágenes sin perder demasiada calidad')])

T['redimensionar-imagen'] = dict(
 kicker='Imágenes · Edición',
 desc='Cambia el tamaño de una imagen en píxeles directamente en el navegador. Tamaños recomendados para web, redes y documentos.',
 h2='Redimensionar una imagen',
 intro=['Sube una imagen e indica el nuevo ancho y alto en píxeles. Si rellenas solo uno de los dos, se usa la medida original en el otro. La imagen se procesa en tu dispositivo.'],
 how=['La imagen se dibuja en un lienzo del tamaño elegido y se exporta. Para no deformarla, mantén la proporción: <code>nuevo alto = alto original × nuevo ancho / ancho original</code>.',
      'Ejemplo: una foto de 4000 × 3000 reducida a 1600 px de ancho debe tener 1600 × 3000 / 4000 = 1200 px de alto.'],
 ex=[('4000 × 3000 → 1600 de ancho','1600 × 1200 (manteniendo proporción)'),('Foto para web','1200–2000 px de lado mayor'),('Miniatura','300–400 px'),('Foto de perfil','400 × 400 (cuadrada)')],
 ex_head=('Caso','Tamaño'),
 tips=['Agrandar una imagen pequeña no añade detalle: se verá borrosa.','Para una imagen cuadrada a partir de una rectangular, recórtala antes para no deformarla.','Después de reducirla, comprímela para que pese todavía menos.'],
 faq=[('¿Se deforma si no respeto la proporción?','Sí. La imagen se estira para ocupar el tamaño exacto que indiques.'),('¿Cambia los ppp para imprimir?','Los ppp son metadatos. Para imprimir importan los píxeles: a 300 ppp, 10 cm necesitan unos 1181 px.')],
 rel=['recortar-imagen','comprimir-imagen','generador-favicon'])

T['recortar-imagen'] = dict(
 kicker='Imágenes · Edición',
 desc='Recorta una imagen indicando la posición X, Y y el tamaño del recorte en píxeles. Se procesa en tu navegador.',
 h2='Recortar una imagen por coordenadas',
 intro=['Sube una imagen e indica desde qué punto (X, Y) y con qué ancho y alto quieres recortarla. Sirve para quitar bordes, sacar un detalle de una captura o dejar una foto cuadrada.'],
 how=['Las coordenadas se miden en píxeles desde la <strong>esquina superior izquierda</strong>: X hacia la derecha e Y hacia abajo. Se conserva el rectángulo que empieza en (X, Y) con el ancho y el alto indicados.',
      'Para recortar un cuadrado centrado en una foto de 4000 × 3000: ancho y alto 3000, X = (4000 − 3000) / 2 = 500 e Y = 0.'],
 ex=[('X 0, Y 0, 800 × 600','la esquina superior izquierda de 800 × 600'),('Foto 4000 × 3000 → cuadrado','X 500, Y 0, 3000 × 3000'),('Quitar 50 px de borde a 1000 × 800','X 50, Y 50, 900 × 700')],
 ex_head=('Configuración','Resultado'),
 tips=['Si dejas en blanco el ancho o el alto, se usa la medida completa de la imagen.','Para conocer el tamaño original, mira las propiedades del archivo o el visor de imágenes.','Después del recorte puedes redimensionar la imagen al tamaño final.'],
 faq=[('¿Pierde calidad?','No: el recorte conserva los píxeles. El formato de exportación puede comprimir ligeramente.'),('¿Se sube la imagen?','No. Todo se hace en tu navegador.')],
 rel=['redimensionar-imagen','marca-agua-imagen','comprimir-imagen'])

T['imagen-a-webp'] = dict(
 kicker='Imágenes · Formatos',
 desc='Convierte imágenes JPG o PNG a WebP en el navegador con la calidad que elijas. Ventajas del formato WebP para la web.',
 h2='Convertir JPG o PNG a WebP',
 intro=['WebP es un formato de Google que comprime mejor que JPG y PNG y admite transparencias. Convierte tus imágenes para que una web cargue más rápido.'],
 how=['La imagen se dibuja en un canvas y se exporta como <code>image/webp</code> con la calidad elegida. A calidad visual parecida, WebP suele ocupar entre un 25 % y un 35 % menos que JPG, y mucho menos que PNG en fotografías.'],
 ex=[('Foto JPG de 900 KB','WebP de ≈ 600 KB a calidad 80'),('Logo PNG con transparencia','WebP con transparencia conservada'),('Captura PNG de 1 MB','WebP de ≈ 150–300 KB')],
 tips=['Todos los navegadores actuales muestran WebP. Si necesitas compatibilidad con programas antiguos, conserva también el original.','Para logos e iconos con pocos colores, un SVG puede ser aún mejor.','En WordPress, las versiones modernas aceptan WebP directamente.'],
 faq=[('¿Conserva la transparencia?','Sí, WebP admite canal alfa.'),('¿Puedo volver a JPG?','Sí, con el conversor a JPG, aunque cada conversión con pérdida reduce algo la calidad.')],
 rel=['comprimir-imagen','imagen-a-jpg','imagen-a-png'])

T['imagen-a-jpg'] = dict(
 kicker='Imágenes · Formatos',
 desc='Convierte imágenes PNG o WebP a JPG con fondo blanco. Útil cuando una web o un formulario solo acepta JPG.',
 h2='Convertir PNG o WebP a JPG',
 intro=['Algunos formularios, plataformas educativas o administraciones solo aceptan JPG. Convierte tu imagen en un clic sin instalar ningún programa.'],
 how=['La imagen se exporta como <code>image/jpeg</code> con la calidad elegida. JPG no admite transparencia, así que las zonas transparentes de un PNG se rellenan de <strong>blanco</strong>.'],
 ex=[('Foto en WebP descargada de una web','JPG compatible con cualquier programa'),('Logo PNG transparente','JPG con fondo blanco'),('Captura PNG de 1,5 MB','JPG de ≈ 200–400 KB')],
 tips=['Para capturas de pantalla con texto, PNG se ve más nítido. Convierte a JPG solo si te lo exigen o necesitas que pese menos.','Una calidad de 80–90 evita artefactos visibles en fotos.','Si un formulario limita el tamaño (por ejemplo, 1 MB), combina la conversión con el redimensionador.'],
 faq=[('¿Por qué sale fondo blanco?','Porque JPG no guarda transparencia: hay que rellenarla con un color.'),('¿Pierde calidad?','JPG comprime con pérdida. A calidad alta la diferencia apenas se nota.')],
 rel=['imagen-a-png','imagen-a-webp','redimensionar-imagen'])

T['imagen-a-png'] = dict(
 kicker='Imágenes · Formatos',
 desc='Convierte imágenes JPG o WebP a PNG, un formato sin pérdida. Cuándo conviene PNG y cuándo no.',
 h2='Convertir JPG o WebP a PNG',
 intro=['PNG es un formato sin pérdida, ideal para editar una imagen varias veces sin degradarla o para programas que no admiten WebP.'],
 how=['La imagen se dibuja en un canvas y se exporta como <code>image/png</code>. No se pierde más calidad, pero convertir un JPG a PNG no recupera la calidad que el JPG ya había perdido.'],
 ex=[('WebP descargado de internet','PNG que abre cualquier editor'),('Foto JPG de 500 KB','PNG de 1,5–3 MB (más pesado)'),('Imagen para editar en capas','PNG para evitar pérdidas acumuladas')],
 tips=['Las fotos en PNG pesan mucho más que en JPG o WebP. Para publicar una foto en una web no suele compensar.','PNG es la mejor opción para capturas con texto, diagramas e imágenes con transparencia.','Si la imagen era JPG, no aparecerá transparencia: el fondo seguirá siendo el original.'],
 faq=[('¿Por qué mi PNG pesa más que el JPG?','Porque PNG comprime sin pérdida, y las fotos tienen mucha información de color.'),('¿Añade transparencia?','No. Mantiene la que ya tuviera la imagen original.')],
 rel=['imagen-a-jpg','imagen-a-webp','base64-imagen'])

T['filtro-imagen'] = dict(
 kicker='Imágenes · Edición',
 desc='Aplica filtros a una imagen en el navegador: blanco y negro, sepia, contraste, brillo y más. Descarga el resultado.',
 h2='Aplicar filtros a una imagen',
 intro=['Sube una foto, elige un filtro (blanco y negro, sepia, más contraste, más brillo…) y descarga la imagen editada. Es útil para unificar el estilo de fotos de una presentación o preparar una imagen para imprimir en blanco y negro.'],
 how=['Se usan los filtros de canvas del navegador (los mismos que <code>filter</code> en CSS): <code>grayscale</code>, <code>sepia</code>, <code>contrast</code>, <code>brightness</code>… Se aplican a cada píxel al dibujar la imagen y el resultado se exporta como un archivo nuevo.'],
 ex=[('Blanco y negro','grayscale(1): elimina el color'),('Sepia','sepia(1): tono marrón envejecido'),('Contraste','contrast(1.5): un 50 % más de contraste'),('Brillo','brightness: aclara la imagen')],
 ex_head=('Filtro','Efecto'),
 tips=['Para imprimir en una impresora monocromo, pasar antes a blanco y negro da un resultado más predecible.','Subir el contraste ayuda a que se lean mejor las fotos de apuntes o pizarras.','El original no se modifica: descargas una copia.'],
 faq=[('¿Puedo combinar filtros?','Aplica un filtro, descarga la imagen y vuelve a cargarla para aplicar el siguiente.'),('¿Se sube la imagen?','No. Se procesa en el navegador.')],
 rel=['marca-agua-imagen','recortar-imagen','comprimir-imagen'])

T['marca-agua-imagen'] = dict(
 kicker='Imágenes · Edición',
 desc='Añade una marca de agua de texto a tus imágenes en el navegador. Consejos para proteger fotos y documentos.',
 h2='Añadir una marca de agua a una imagen',
 intro=['Escribe un texto (tu nombre, tu web o «COPIA») y la herramienta lo coloca de forma semitransparente en la parte inferior izquierda de la imagen.'],
 how=['El texto se dibuja sobre la imagen en blanco con un 55 % de opacidad. Su tamaño se adapta al ancho de la imagen (una vigésima parte del ancho, con un mínimo de 18 px).'],
 ex=[('«© Ana García»','firma discreta en una foto'),('«Solo para trámite X»','marca para una copia del DNI'),('«appquickutils.com»','autoría en capturas que compartes')],
 ex_head=('Texto','Uso'),
 tips=['Si envías una copia del DNI, añade para qué es y la fecha: dificulta su uso para otros fines.','Una marca en la esquina se puede recortar. Para proteger más, combínala con una versión de menor resolución.','En fondos muy claros el texto blanco se ve poco. Aplica antes algo de contraste si hace falta.'],
 faq=[('¿Se puede quitar después?','De la copia descargada no se quita con facilidad, pero no es imposible con edición avanzada.'),('¿Mi imagen se sube?','No. El proceso es local.')],
 rel=['filtro-imagen','recortar-imagen','imagenes-a-pdf'])

T['base64-imagen'] = dict(
 kicker='Imágenes · Desarrollo',
 desc='Convierte una imagen a Base64 y obtén la data URI lista para usar en HTML o CSS. Cuándo compensa incrustar imágenes.',
 h2='Convertir una imagen a Base64',
 intro=['Sube una imagen y obtén su <strong>data URI</strong> (<code>data:image/png;base64,…</code>), que puedes pegar directamente en un <code>&lt;img src&gt;</code>, en un <code>background</code> de CSS o en un JSON.'],
 how=['El archivo se lee con <code>FileReader</code> y se codifica en Base64 con su tipo MIME delante. El resultado ocupa aproximadamente un 33 % más que el archivo original.'],
 ex=[('Icono PNG de 2 KB','data URI de ≈ 2,7 KB'),('Uso en HTML','&lt;img src="data:image/png;base64,iVBOR…"&gt;'),('Uso en CSS','background: url("data:image/svg+xml;base64,…")')],
 ex_head=('Caso','Resultado'),
 tips=['Compensa para iconos pequeños (menos de 5–10 KB). Para fotos es mejor un archivo normal, que el navegador puede guardar en caché.','En correos HTML muchas aplicaciones bloquean las imágenes en Base64.','Para SVG, a veces es más corto incrustarlo como texto codificado en URL que en Base64.'],
 faq=[('¿Se sube la imagen?','No. La conversión se hace en tu navegador.'),('¿Cómo vuelvo a tener la imagen?','Pega la data URI en la barra de direcciones y guarda la imagen que aparece.')],
 rel=['base64-codificador','generador-favicon','comprimir-imagen'])

T['color-picker'] = dict(
 kicker='Diseño · Color',
 desc='Convierte un color HEX a RGB y HSL, o genera un color aleatorio. Explicación de cada formato y cuándo usarlo en CSS.',
 h2='Convertir colores entre HEX, RGB y HSL',
 intro=['Escribe un color en hexadecimal (por ejemplo <code>#10b981</code>) y obtén sus valores RGB y HSL listos para CSS. Si dejas el campo vacío, se genera un color aleatorio.'],
 how=['Un color <strong>HEX</strong> son tres pares hexadecimales: rojo, verde y azul, de 00 a FF (0–255). <code>#10b981</code> → R = 16, G = 185, B = 129.',
      '<strong>HSL</strong> describe el mismo color con tono (0–360°), saturación y luminosidad en porcentaje. Es más intuitivo para crear variaciones: subiendo la L obtienes una versión más clara del mismo color.'],
 ex=[('#10b981','rgb(16, 185, 129) · hsl(160, 84%, 39%)'),('#ffffff','rgb(255, 255, 255) · hsl(0, 0%, 100%)'),('#ff0000','rgb(255, 0, 0) · hsl(0, 100%, 50%)'),('#1e293b','rgb(30, 41, 59) · hsl(217, 33%, 17%)'),('#fff (abreviado)','equivale a #ffffff')],
 ex_head=('HEX','RGB · HSL'),
 tips=['El formato abreviado #abc equivale a #aabbcc.','Para comprobar si un texto se lee bien sobre un color, usa el comprobador de contraste.','En CSS moderno puedes añadir transparencia: rgb(16 185 129 / 50%).'],
 faq=[('¿Qué formato uso en CSS?','Los tres funcionan igual. HEX es el más común y HSL el más cómodo para ajustar tonos.'),('¿Admite nombres como «red»?','No. Usa el código HEX.')],
 rel=['paleta-colores','color-contrast','gradiente-css'])

T['paleta-colores'] = dict(
 kicker='Diseño · Color',
 desc='Genera paletas de 6 colores armónicos a partir de un color base o al azar. Códigos HEX listos para CSS y diseño.',
 h2='Generar una paleta de colores',
 intro=['Escribe un color base en HEX o deja el campo vacío para empezar con uno al azar. Obtendrás seis colores relacionados que funcionan bien juntos, con sus códigos listos para copiar.'],
 how=['A partir del tono del color base (en HSL) se generan variaciones: dos tonos análogos (±30°), el complementario (+180°) y una versión clara y otra oscura del color base. Son seis colores en total. Es el mismo método que usan muchas herramientas de diseño.'],
 ex=[('#10b981 (verde)','verde, verde azulado, verde lima, rosa complementario, verde oscuro'),('#3b82f6 (azul)','azul, índigo, cian, naranja complementario, azul claro'),('(vacío)','paleta a partir de un color aleatorio')],
 ex_head=('Color base','Paleta'),
 tips=['Regla 60-30-10: usa un color dominante (60 %), uno secundario (30 %) y uno de acento (10 %).','Comprueba el contraste del texto con el comprobador antes de decidir los colores definitivos.','Si un color de la paleta no te convence, vuelve a generar con otro color base parecido.'],
 faq=[('¿Puedo usar estos colores en un logo?','Sí. Los colores no tienen derechos, pero comprueba que no se parezcan demasiado a una marca conocida.'),('¿Cómo los paso a RGB?','Con el conversor de colores.')],
 rel=['color-picker','gradiente-css','color-contrast'])

T['gradiente-css'] = dict(
 kicker='Diseño · CSS',
 desc='Genera el código CSS de un degradado lineal con tus dos colores o con colores aleatorios. Sintaxis de linear-gradient explicada.',
 h2='Crear un degradado CSS',
 intro=['Escribe dos colores HEX separados por un espacio (por ejemplo <code>#10b981 #06b6d4</code>) y obtén la línea de CSS del degradado, lista para pegar. Sin colores, se generan dos al azar.'],
 how=['Se genera <code>background: linear-gradient(135deg, color1, color2);</code>. El ángulo 135deg va de la esquina superior izquierda a la inferior derecha. 90deg sería de izquierda a derecha y 180deg de arriba abajo.'],
 ex=[('#10b981 #06b6d4','background: linear-gradient(135deg, #10b981, #06b6d4);'),('#f97316 #ec4899','degradado naranja a rosa'),('(vacío)','dos colores aleatorios')],
 tips=['Para un degradado de tres colores, añade un tercero a mano: linear-gradient(135deg, #a, #b, #c).','Con colores de tono parecido el degradado queda más elegante que con complementarios.','Si pones texto encima, comprueba el contraste con el color más claro del degradado.'],
 faq=[('¿Funciona en todos los navegadores?','Sí, linear-gradient lo admiten todos los navegadores actuales sin prefijos.'),('¿Y un degradado circular?','Cambia linear-gradient por radial-gradient(circle, …).')],
 rel=['paleta-colores','color-picker','formateador-css'])

T['color-contrast'] = dict(
 kicker='Diseño · Accesibilidad',
 desc='Calcula el ratio de contraste entre dos colores según WCAG 2.1 y comprueba si cumple los niveles AA y AAA.',
 h2='Comprobar el contraste entre dos colores',
 intro=['Escribe el color del texto y el del fondo separados por una coma (por ejemplo <code>#ffffff, #10b981</code>) y obtén el ratio de contraste. Así sabrás si tu texto es legible y cumple las pautas de accesibilidad.'],
 how=['Se calcula la <strong>luminancia relativa</strong> de cada color según la fórmula de WCAG 2.1 y después <code>ratio = (L₁ + 0,05) / (L₂ + 0,05)</code>, con L₁ como la más clara. El resultado va de 1:1 (mismo color) a 21:1 (negro sobre blanco).',
      'Mínimos de WCAG: <strong>AA</strong> pide 4,5:1 para texto normal y 3:1 para texto grande (18 pt o 14 pt en negrita). <strong>AAA</strong> pide 7:1 y 4,5:1.'],
 ex=[('#000000, #ffffff','21:1 · AAA'),('#ffffff, #10b981','2,54:1 · no cumple para texto normal'),('#1e293b, #f8fafc','13,98:1 · AAA'),('#767676, #ffffff','4,54:1 · AA justo'),('#999999, #ffffff','2,85:1 · no cumple')],
 ex_head=('Colores','Ratio'),
 tips=['El gris #767676 es el más claro que cumple AA sobre blanco.','Los botones con texto blanco sobre verdes o naranjas suelen fallar: oscurece el fondo.','Que cumpla el ratio no garantiza legibilidad si la fuente es muy fina o pequeña.'],
 faq=[('¿Es obligatorio cumplir WCAG?','Para las webs del sector público en España sí (nivel AA). Para el resto es una buena práctica cada vez más exigida.'),('¿Qué cuenta como texto grande?','18 pt (unos 24 px) en normal o 14 pt (unos 18,7 px) en negrita.')],
 rel=['color-picker','paleta-colores','viewport-checker'])

T['generador-favicon'] = dict(
 kicker='Diseño · Web',
 desc='Genera un favicon SVG con una letra o un emoji, listo para pegar en tu web. Cómo enlazarlo en el HTML.',
 h2='Crear un favicon SVG con una letra',
 intro=['Escribe una letra, una inicial o un emoji y obtén el código SVG de un favicon cuadrado con esquinas redondeadas. Es una forma rápida de tener icono en una web nueva.'],
 how=['Se genera un SVG de 64 × 64 con un fondo verde y el carácter centrado. Guarda el código en un archivo <code>favicon.svg</code> y enlázalo en el <code>&lt;head&gt;</code>:',
      '<code>&lt;link rel="icon" href="/favicon.svg" type="image/svg+xml"&gt;</code>'],
 ex=[('A','icono con la letra A'),('🚀','icono con el emoji'),('JG','iniciales (mejor 1–2 caracteres)')],
 ex_head=('Texto','Resultado'),
 tips=['Los SVG se ven nítidos a cualquier tamaño y pesan muy poco.','Puedes cambiar el color de fondo editando el atributo fill del rect en el código.','Para Safari antiguo e iOS añade también un apple-touch-icon en PNG de 180 × 180.'],
 faq=[('¿Todos los navegadores admiten favicon SVG?','Chrome, Edge y Firefox sí. Safari lo admite desde versiones recientes; añade un PNG como respaldo.'),('¿Dónde guardo el archivo?','En la raíz de tu web o en una carpeta de recursos, y enlázalo desde cada página.')],
 rel=['meta-tags','base64-imagen','paleta-colores'])

T['generador-placeholder'] = dict(
 kicker='Diseño · Prototipos',
 desc='Genera URLs de imágenes de muestra (placeholder) con el texto que quieras para maquetas y prototipos web.',
 h2='Crear imágenes de muestra para maquetas',
 intro=['Escribe un texto y obtén la URL de una imagen de 600 × 400 con ese texto, servida por placehold.co. Pégala en un <code>&lt;img&gt;</code> mientras diseñas y sustitúyela por la imagen real después.'],
 how=['La herramienta construye una URL del servicio externo <strong>placehold.co</strong> con tu texto codificado. Puedes cambiar el tamaño editando la URL: <code>https://placehold.co/800x450?text=Hero</code>.'],
 ex=[('Hero','https://placehold.co/600x400?text=Hero'),('Producto 1','https://placehold.co/600x400?text=Producto%201'),('Cambiar tamaño','sustituye 600x400 por 1200x630')],
 ex_head=('Texto','URL'),
 tips=['La imagen la sirve un servicio de terceros: no la uses en una web publicada.','Usa las proporciones reales de tus imágenes (16:9, 1:1…) para que la maqueta sea fiel.','Para texto de relleno, combínalo con el generador Lorem Ipsum.'],
 faq=[('¿Necesito registrarme en placehold.co?','No. El servicio es gratuito y no requiere cuenta.'),('¿Puedo descargar la imagen?','Sí: abre la URL y guarda la imagen.')],
 rel=['lorem-ipsum','generador-favicon','redimensionar-imagen'])

T['generador-qr-plus'] = dict(
 kicker='Generadores · Códigos QR',
 desc='Genera códigos QR para enlaces, texto, WiFi o contactos y descárgalos como imagen. Se crean en tu navegador, sin caducidad.',
 h2='Generar un código QR',
 intro=['Escribe una URL o un texto y obtén un código QR listo para descargar e imprimir en carteles, tarjetas, trabajos o menús. Se genera en tu navegador con una librería local, sin servicios externos y sin caducidad.'],
 how=['El texto se codifica en un QR estándar con corrección de errores, que permite leerlo aunque una parte esté dañada o sucia. Cuanto más largo es el texto, más módulos (cuadraditos) tiene el código.',
      'Formatos especiales que reconocen los móviles: <code>WIFI:T:WPA;S:MiRed;P:clave;;</code> para conectarse a una WiFi, <code>mailto:correo@ejemplo.com</code> y <code>tel:+34600000000</code>.'],
 ex=[('https://appquickutils.com','QR que abre la web'),('WIFI:T:WPA;S:CasaAna;P:mi-clave;;','QR para conectarse a la WiFi'),('tel:+34600123456','QR que inicia una llamada'),('Texto de 300 caracteres','QR más denso: imprímelo más grande')],
 ex_head=('Contenido','Resultado'),
 tips=['Prueba el QR con dos móviles distintos antes de imprimirlo.','Para imprimir, deja un margen blanco alrededor y no lo hagas de menos de 2 × 2 cm.','Usa URLs cortas: el código será más simple y se leerá mejor.'],
 faq=[('¿Caduca el código QR?','No. El contenido va dentro del propio código; no depende de ningún servidor.'),('¿Puedo saber cuántas veces se escanea?','No con un QR estático. Para eso necesitas un enlace con estadísticas, como una URL con UTM.')],
 rel=['utm-builder','generador-favicon','codificador-url'])

# ---------- PDF ----------
T['unir-pdf'] = dict(
 kicker='PDF · Documentos',
 desc='Une varios PDF en un solo archivo en el orden elegido. Se procesa en tu navegador con pdf-lib, sin subir los documentos.',
 h2='Unir varios PDF en uno',
 intro=['Selecciona dos o más PDF y descarga un único documento con todas sus páginas. Es ideal para entregar un trabajo con portada, anexos y rúbrica en un solo archivo.'],
 how=['Se usa la librería <strong>pdf-lib</strong> en tu navegador: se crea un PDF nuevo y se copian en él todas las páginas de cada archivo, en el orden en que los seleccionas. Los documentos no se suben a ningún servidor.'],
 ex=[('portada.pdf + trabajo.pdf + anexo.pdf','un PDF con las páginas en ese orden'),('3 facturas de una página','un PDF de 3 páginas'),('PDF protegido con contraseña','no se puede unir hasta quitar la protección')],
 ex_head=('Archivos','Resultado'),
 tips=['El orden final es el de la selección. Renombra los archivos con números (01-portada.pdf, 02-…) para controlarlo.','Los enlaces y marcadores internos pueden no conservarse.','Si el archivo final pesa demasiado para una plataforma, prueba el compresor PDF.'],
 faq=[('¿Hay límite de archivos?','No hay límite fijo, pero PDF muy grandes pueden ir lentos en el móvil.'),('¿Son privados mis documentos?','Sí. Se procesan en tu dispositivo.')],
 rel=['dividir-pdf','comprimir-pdf','imagenes-a-pdf'],
 guides=[('pdf-para-entregar-un-trabajo','Guía: PDF para entregar un trabajo')])

T['dividir-pdf'] = dict(
 kicker='PDF · Documentos',
 desc='Separa un PDF en archivos de una página cada uno, directamente en tu navegador. Útil para extraer páginas concretas.',
 h2='Dividir un PDF en páginas sueltas',
 intro=['Sube un PDF y la herramienta lo separa en archivos de una sola página (pagina-1.pdf, pagina-2.pdf…). Así puedes enviar solo la página que necesitas.'],
 how=['Con <strong>pdf-lib</strong> se crea un documento nuevo por cada página del original y se descarga por separado. El navegador puede pedirte permiso para descargar varios archivos a la vez.'],
 ex=[('PDF de 5 páginas','5 archivos de una página'),('Contrato de 12 páginas','extrae solo la página firmada'),('Apuntes escaneados','un archivo por tema')],
 ex_head=('Entrada','Resultado'),
 tips=['Si el navegador bloquea las descargas múltiples, permítelas en el aviso de la barra de direcciones.','Para volver a juntar algunas páginas, usa «Unir PDF» con las que quieras.','Los PDF protegidos con contraseña no se pueden dividir.'],
 faq=[('¿Pierde calidad?','No. Las páginas se copian tal cual.'),('¿Se suben mis archivos?','No. Todo se hace en tu navegador.')],
 rel=['unir-pdf','pdf-a-imagen','pdf-info'])

T['comprimir-pdf'] = dict(
 kicker='PDF · Documentos',
 desc='Optimiza la estructura de un PDF para reducir su tamaño sin perder calidad. Qué se puede esperar y alternativas.',
 h2='Reducir el tamaño de un PDF',
 intro=['Sube un PDF y descarga una versión con la estructura interna optimizada. Es una compresión sin pérdida: el texto y las imágenes no cambian.'],
 how=['El documento se vuelve a guardar con <strong>flujos de objetos</strong> (object streams), que agrupan y comprimen la estructura interna. El ahorro suele ser pequeño o moderado, mayor en PDF generados por programas poco eficientes.',
      'Si el PDF pesa mucho por las <strong>imágenes</strong> (por ejemplo, fotos escaneadas), esta optimización ahorrará poco. En ese caso, reduce las imágenes antes de crear el PDF.'],
 ex=[('PDF exportado de un programa antiguo','ahorro moderado'),('PDF de texto de Word','ahorro pequeño'),('Escaneo de 20 MB con fotos','ahorro mínimo: comprime las imágenes antes')],
 ex_head=('Tipo de PDF','Resultado esperado'),
 tips=['Para un PDF de fotos, comprime las imágenes con el compresor de imágenes y crea el PDF con «Imágenes a PDF».','Al exportar desde Word, elige «Tamaño mínimo (publicación en línea)».','Comprueba siempre el resultado antes de entregarlo.'],
 faq=[('¿Por qué casi no ha bajado el tamaño?','Porque el peso está en las imágenes, y esta herramienta no las recomprime para no perder calidad.'),('¿Se suben mis archivos?','No. El proceso es local.')],
 rel=['unir-pdf','imagenes-a-pdf','comprimir-imagen'],
 guides=[('pdf-para-entregar-un-trabajo','Guía: PDF para entregar un trabajo')])

T['imagenes-a-pdf'] = dict(
 kicker='PDF · Documentos',
 desc='Convierte varias imágenes (fotos, escaneos, capturas) en un único PDF, una imagen por página. Ideal para entregar ejercicios.',
 h2='Convertir imágenes en un PDF',
 intro=['Selecciona varias fotos o capturas y obtén un PDF con una imagen por página. Es perfecto para entregar ejercicios hechos a mano, juntar tickets o enviar un documento escaneado con el móvil.'],
 how=['Se usa <strong>jsPDF</strong> en tu navegador: se crea una página por imagen y cada imagen se ajusta al tamaño de la página manteniendo su proporción.'],
 ex=[('5 fotos de ejercicios','PDF de 5 páginas'),('Capturas de pantalla','PDF para adjuntar a un correo'),('Ticket y factura','un solo archivo para un reembolso')],
 ex_head=('Imágenes','Resultado'),
 tips=['Haz las fotos con buena luz, en vertical y encuadrando solo la hoja. Mejora mucho la legibilidad.','Si el PDF pesa demasiado, reduce antes las imágenes a unos 1600–2000 px de lado.','Las páginas siguen el orden de selección de los archivos.'],
 faq=[('¿Qué formatos admite?','JPG, PNG y WebP, entre otros que el navegador sepa abrir.'),('¿Se suben mis fotos?','No. El PDF se genera en tu dispositivo.')],
 rel=['unir-pdf','comprimir-imagen','pdf-a-imagen'],
 guides=[('pdf-para-entregar-un-trabajo','Guía: PDF para entregar un trabajo')])

T['pdf-a-imagen'] = dict(
 kicker='PDF · Documentos',
 desc='Convierte páginas de un PDF en imágenes PNG con PDF.js, en tu navegador. Útil para presentaciones, redes o miniaturas.',
 h2='Convertir un PDF en imágenes',
 intro=['Sube un PDF y obtén sus páginas como imágenes. Sirve para insertar una página en una presentación, compartirla en una red social o crear una miniatura.'],
 how=['Se usa <strong>PDF.js</strong>, el motor de Mozilla con el que Firefox muestra los PDF. Cada página se dibuja en un canvas a buena resolución y se exporta como imagen.'],
 ex=[('PDF de 3 páginas','3 imágenes'),('Diapositiva exportada a PDF','imagen para insertar en un documento'),('Certificado en PDF','imagen para compartir')],
 ex_head=('Entrada','Resultado'),
 tips=['Para que el texto se vea nítido, no reduzcas demasiado la imagen después.','Si solo necesitas una página, divide antes el PDF.','Los PDF protegidos con contraseña no se pueden convertir.'],
 faq=[('¿En qué formato salen?','En PNG, que conserva bien el texto.'),('¿Necesito conexión?','La primera vez se descarga el motor PDF.js desde una CDN. Tus archivos no se suben.')],
 rel=['dividir-pdf','pdf-info','imagen-a-jpg'])

T['pdf-info'] = dict(
 kicker='PDF · Documentos',
 desc='Consulta cuántas páginas tiene un PDF y cuánto pesa sin abrirlo en un programa. Se analiza en tu navegador.',
 h2='Ver el número de páginas y el tamaño de un PDF',
 intro=['Sube un PDF y obtén al instante su número de páginas y su tamaño en MB. Es útil para comprobar si cumple el límite de una plataforma antes de entregarlo.'],
 how=['El archivo se abre con <strong>pdf-lib</strong> para contar sus páginas, y el tamaño se lee del propio archivo. No se sube nada.'],
 ex=[('Trabajo final','24 páginas · 3,20 MB'),('Plataforma con límite de 5 MB','comprueba antes de subirlo'),('PDF dañado','aviso de error al abrirlo')],
 ex_head=('Caso','Resultado'),
 tips=['Si supera el límite, prueba el compresor PDF o reduce las imágenes del documento.','Un PDF con muchas páginas y poco peso suele ser solo texto; uno con pocas páginas y mucho peso, imágenes.','Si da error, el archivo puede estar dañado o protegido.'],
 faq=[('¿Muestra el autor o los metadatos?','Muestra páginas y tamaño, que es lo que más se necesita al entregar documentos.'),('¿Es privado?','Sí. El análisis es local.')],
 rel=['comprimir-pdf','dividir-pdf','unir-pdf'])

T['texto-a-pdf'] = dict(
 kicker='PDF · Documentos',
 desc='Convierte texto en un PDF A4 con ajuste de línea automático y saltos de página. Rápido y sin instalar nada.',
 h2='Convertir texto en un PDF',
 intro=['Escribe o pega un texto (o carga un archivo .txt) y descarga un PDF en tamaño A4. Es útil para entregar unas notas, convertir un .txt o generar un documento sencillo desde el móvil.'],
 how=['Se usa <strong>jsPDF</strong>: el texto se divide en líneas que caben en el ancho útil de la página (180 mm) y se añaden páginas nuevas cuando hace falta.'],
 ex=[('Notas de clase en .txt','PDF A4 listo para imprimir'),('Texto de 3 páginas','PDF con saltos de página automáticos'),('Lista de la compra','PDF para enviar por mensaje')],
 ex_head=('Entrada','Resultado'),
 tips=['El PDF usa una fuente estándar sin negritas ni títulos. Para documentos con formato, expórtalos desde un procesador de texto.','Algunos emojis o caracteres poco comunes pueden no mostrarse con la fuente estándar.','Revisa el PDF antes de entregarlo.'],
 faq=[('¿Conserva los saltos de línea?','Sí. Cada salto de línea del texto se mantiene.'),('¿Puedo añadir imágenes?','No con esta herramienta. Usa «Imágenes a PDF» y después únelos.')],
 rel=['unir-pdf','editor-markdown','imagenes-a-pdf'])
