# Ampliación del contenido de las herramientas para desarrollo. Ejemplos comprobados con la propia herramienta.
A = {}

A['formateador-json'] = dict(
 u=['Leer la respuesta de una API que llega en una sola línea.',
    'Revisar un archivo de configuración (package.json, ajustes de una app) antes de editarlo.',
    'Pegar un JSON legible en un documento, un ticket o una pregunta de un foro.'],
 p=('Formatear {"nombre":"Ana","cursos":["FP","DAW"]}.',
    ['Pega el JSON en la entrada y pulsa Ejecutar.',
     'La herramienta lo analiza y lo vuelve a escribir con una sangría de 2 espacios: cada clave en su línea y la lista desplegada.',
     'Si el JSON tiene un error, en lugar del resultado verás el mensaje con la posición del fallo.']),
 l=['Formatear no cambia los datos, solo los espacios. Pero si el JSON tiene comentarios o comas finales, no es JSON válido y no se podrá formatear: quítalos antes.',
    'Con archivos muy grandes (decenas de MB) el navegador puede ir lento, porque todo se procesa en tu dispositivo.'],
 f=[('¿Cambia el orden de las claves?', 'No: se mantiene el orden en que aparecen en el texto original.'),
    ('¿Puedo usar tabuladores en lugar de espacios?', 'La herramienta usa 2 espacios, que es lo más habitual. Si tu proyecto usa tabuladores, tu editor puede convertirlos.')])

A['minificador-json'] = dict(
 u=['Reducir el tamaño de un JSON antes de guardarlo en una base de datos o enviarlo por una API.',
    'Meter un JSON en una sola línea para pegarlo en una variable de entorno o un comando.',
    'Comparar dos JSON quitando las diferencias de formato.'],
 p=('Minificar un JSON formateado de 12 líneas.',
    ['Pega el JSON en la entrada y pulsa Ejecutar.',
     'La herramienta elimina todos los espacios y saltos de línea que no forman parte de los datos.',
     'Resultado: el mismo contenido en una sola línea, con menos bytes.']),
 l=['Los espacios dentro de los textos («"Ana García"») se respetan, porque forman parte de los datos.',
    'El ahorro real en una web suele ser menor de lo que parece, porque los servidores ya comprimen las respuestas con gzip o brotli.'],
 f=[('¿Minificar hace que el JSON sea más rápido?', 'Ocupa menos, así que se transmite algo antes. La velocidad de lectura en un programa es prácticamente la misma.'),
    ('¿Puedo volver a formatearlo?', 'Sí, con el formateador de JSON: no se pierde ningún dato.')])

A['validador-json'] = dict(
 u=['Encontrar por qué una API o un programa rechaza tu JSON.',
    'Comprobar un archivo de configuración antes de desplegarlo.',
    'Revisar un JSON escrito a mano en un ejercicio de clase.'],
 p=('Validar {"a":1,} (con una coma de más al final).',
    ['Pega el texto y pulsa Ejecutar.',
     'La herramienta indica el error y la posición: espera el nombre de una propiedad en la posición 7 (línea 1, columna 8).',
     'Quita la coma final y vuelve a validar: aparecerá «JSON válido».']),
 l=['Valida la sintaxis, no el contenido: un JSON puede ser válido y aun así no tener los campos que espera tu programa. Para eso se usa un esquema (JSON Schema).',
    'El mensaje de error lo genera tu navegador, así que su redacción puede variar entre Chrome, Firefox o Safari.'],
 f=[('¿Cuáles son los errores más habituales?', 'Comas al final de una lista u objeto, comillas simples en lugar de dobles, claves sin comillas y comentarios, que JSON no admite.'),
    ('¿true y null van entre comillas?', 'No: true, false y null se escriben sin comillas. Entre comillas serían textos.')])

A['json-a-texto'] = dict(
 u=['Leer un JSON con muchos niveles sin perderse entre llaves y corchetes.',
    'Explicar a alguien sin conocimientos técnicos qué datos contiene un archivo.',
    'Revisar rápidamente los valores de una respuesta de una API.'],
 p=('Convertir {"nombre":"Ana","edad":20,"cursos":["FP","DAW"]}.',
    ['Pega el JSON y pulsa Ejecutar.',
     'La herramienta recorre los datos y escribe una línea por valor con su ruta.',
     'Resultado: «nombre: Ana», «edad: 20», «cursos[0]: FP» y «cursos[1]: DAW».']),
 l=['Es una forma de leer el contenido, no un formato para volver a convertir en JSON.',
    'Con listas muy largas el resultado tiene muchas líneas; para buscar un dato concreto, usa después la búsqueda de tu navegador (Ctrl + F).'],
 f=[('¿Qué significa «cursos[0]»?', 'Es el primer elemento de la lista «cursos». En JSON y en la mayoría de lenguajes, las listas empiezan a contar desde 0.'),
    ('¿Qué pasa si el JSON no es válido?', 'La herramienta muestra el error. Puedes localizarlo con el validador de JSON.')])

A['csv-json'] = dict(
 u=['Pasar a JSON una tabla exportada de Excel o de Google Sheets para usarla en una web o una app.',
    'Preparar datos de prueba para una API.',
    'Convertir listados de alumnos, productos o contactos a un formato que entienden los programas.'],
 p=('Convertir un CSV con una cabecera «nombre,ciudad» y una fila «"Pérez, Ana",Madrid».',
    ['Pega el CSV, con la primera línea como cabecera, y pulsa Ejecutar.',
     'La herramienta usa la cabecera como nombres de los campos y crea un objeto por fila.',
     'Resultado: [{"nombre": "Pérez, Ana", "ciudad": "Madrid"}]. La coma dentro de las comillas se respeta.']),
 l=['Los números se mantienen como texto, entre comillas. Si tu programa necesita números, conviértelos después.',
    'Excel en español suele exportar los CSV separados por punto y coma. Si tu archivo usa «;», cámbialos por comas antes de convertir.'],
 f=[('¿Necesita cabecera?', 'Sí: la primera línea se usa para los nombres de los campos.'),
    ('¿Se suben mis datos?', 'No: la conversión se hace en tu navegador.')])

A['json-csv'] = dict(
 u=['Abrir en Excel o en Google Sheets los datos que devuelve una API.',
    'Exportar una lista de objetos para revisarla en una hoja de cálculo.',
    'Compartir datos con alguien que no trabaja con JSON.'],
 p=('Convertir [{"n":"Ana","d":{"c":"Madrid"}},{"n":"Luis, J"}].',
    ['Pega una lista de objetos y pulsa Ejecutar.',
     'Las columnas salen de las claves del primer objeto: «n» y «d».',
     'Los textos con comas van entre comillas («"Luis, J"»), el objeto anidado se escribe como JSON dentro de la celda y el campo que falta queda vacío.']),
 l=['Las columnas se toman del primer objeto: si otros objetos tienen claves distintas, esas claves no aparecerán. Pon primero el objeto más completo.',
    'Los objetos anidados no se «aplanan» en varias columnas: quedan como texto JSON en una sola celda.'],
 f=[('¿Cómo lo abro en Excel?', 'Guarda el resultado como archivo .csv y ábrelo, o usa Datos → Desde texto/CSV para elegir la coma como separador.'),
    ('¿Qué formato de entrada necesita?', 'Una lista (entre corchetes) de objetos (entre llaves).')])

A['validador-xml'] = dict(
 u=['Comprobar que un sitemap, un feed RSS o un archivo de configuración XML está bien escrito.',
    'Encontrar etiquetas sin cerrar en un XML editado a mano.',
    'Revisar ejercicios de lenguajes de marcas de FP.'],
 p=('Validar <alumno><nombre>Ana</alumno>.',
    ['Pega el XML y pulsa Ejecutar.',
     'El navegador intenta leerlo como XML y detecta que la etiqueta <nombre> no se ha cerrado.',
     'La herramienta responde «XML no válido». Corrígelo como <alumno><nombre>Ana</nombre></alumno> y valida de nuevo.']),
 l=['Comprueba que el XML está «bien formado» (etiquetas cerradas y bien anidadas, un único elemento raíz), pero no lo valida contra un esquema XSD o DTD.',
    'No indica la línea exacta del error. Si el archivo es largo, revísalo por partes.'],
 f=[('¿Qué diferencia hay entre bien formado y válido?', 'Bien formado significa que cumple la sintaxis de XML. Válido significa, además, que cumple las reglas de un esquema concreto.'),
    ('¿Las etiquetas distinguen mayúsculas?', 'Sí: <Nombre> y <nombre> son etiquetas distintas en XML.')])

A['formateador-html'] = dict(
 u=['Leer el código HTML de una plantilla o de un correo que llega todo en una línea.',
    'Revisar la estructura de etiquetas de un ejercicio de lenguaje de marcas.',
    'Localizar dónde se abre y se cierra cada bloque antes de editarlo.'],
 p=('Formatear <div><p>Hola</p><ul><li>a</li></ul></div>.',
    ['Pega el HTML y pulsa Ejecutar.',
     'La herramienta pone cada etiqueta en su línea y añade sangría según el nivel.',
     'Resultado: el <div> exterior, dentro el <p> y la lista <ul> con su <li>, cada uno con su texto indentado.']),
 l=['Coloca también el texto en su propia línea. En elementos «en línea» (como <span> o <a> dentro de un párrafo) esto puede añadir espacios visibles al mostrar la página: úsalo para leer el código, no para publicarlo sin revisar.',
    'No corrige errores del HTML, como etiquetas sin cerrar. Para validarlo, usa el validador del W3C.'],
 f=[('¿El formato cambia cómo se ve la página?', 'Normalmente no, pero los espacios añadidos entre elementos en línea pueden notarse. Revisa el resultado.'),
    ('¿Sirve para HTML con PHP o plantillas?', 'Puede desordenar las partes que no son HTML. Es mejor usar un formateador específico de tu editor.')])

A['minificador-html'] = dict(
 u=['Reducir el tamaño de una página o de una plantilla de correo.',
    'Quitar comentarios y espacios antes de pegar un fragmento en un campo con límite.',
    'Preparar HTML para incrustarlo en una cadena de texto de un programa.'],
 p=('Minificar «<div> (salto de línea) <!-- c --> Hola (salto de línea) </div>».',
    ['Pega el HTML y pulsa Ejecutar.',
     'La herramienta elimina los comentarios y reduce los espacios y saltos de línea repetidos.',
     'Resultado: <div> Hola </div>.']),
 l=['Deja un espacio donde había varios, porque en HTML un espacio entre palabras puede ser necesario. No es una minificación agresiva como la de las herramientas de compilación.',
    'Ten cuidado con los bloques <pre> o <textarea>, donde los espacios y saltos de línea sí importan.'],
 f=[('¿Elimina comentarios condicionales?', 'Elimina los comentarios HTML; si tu plantilla de correo usa comentarios condicionales para Outlook, revisa el resultado.'),
    ('¿Cuánto se ahorra?', 'Depende del código: en plantillas con mucha sangría y comentarios, un 10–30 %.')])

A['formateador-css'] = dict(
 u=['Leer el CSS de una web o de una librería que viene minificado.',
    'Ordenar visualmente las reglas antes de modificarlas.',
    'Revisar ejercicios de diseño web.'],
 p=('Formatear body{color:red;padding:10px}.',
    ['Pega el CSS y pulsa Ejecutar.',
     'La herramienta coloca cada propiedad en su línea con sangría.',
     'Resultado: el selector «body {», debajo «color: red;» y «padding: 10px;», y la llave de cierre en su línea.']),
 l=['No valida el CSS: una propiedad mal escrita se formatea igual. Revisa los errores con las herramientas de desarrollo del navegador.',
    'Con sintaxis de preprocesadores (Sass, Less) el resultado puede no ser correcto.'],
 f=[('¿Cambia el orden de las propiedades?', 'No: solo cambia los espacios y los saltos de línea.'),
    ('¿Puedo volver a minificarlo?', 'Sí, con el minificador de CSS.')])

A['minificador-css'] = dict(
 u=['Reducir el tamaño de una hoja de estilos antes de publicarla.',
    'Incrustar CSS en una página o en un correo ocupando menos.',
    'Eliminar comentarios internos antes de compartir un archivo.'],
 p=('Minificar «body { color: red; /* c */ padding: 10px; }» escrito en varias líneas.',
    ['Pega el CSS y pulsa Ejecutar.',
     'La herramienta elimina los comentarios, los saltos de línea y los espacios innecesarios.',
     'Resultado: body{color:red;padding:10px;}.']),
 l=['Si tu proyecto usa un sistema de compilación (Vite, webpack…), ya minifica el CSS automáticamente; esta herramienta es útil para archivos sueltos.',
    'Guarda siempre la versión original legible: editar CSS minificado es muy incómodo.'],
 f=[('¿El CSS minificado funciona igual?', 'Sí: el navegador lo interpreta exactamente igual.'),
    ('¿Se pierden los comentarios de licencia?', 'La herramienta elimina todos los comentarios. Si una librería exige mantener su aviso de licencia, añádelo de nuevo al principio.')])

A['formateador-sql'] = dict(
 u=['Leer una consulta larga copiada de un programa o de un registro.',
    'Preparar consultas legibles para la documentación o para los ejercicios de bases de datos.',
    'Revisar las condiciones de un WHERE antes de ejecutar una consulta.'],
 p=('Formatear «select id, nombre from alumnos where edad > 18 and curso = 2 order by nombre».',
    ['Pega la consulta y pulsa Ejecutar.',
     'La herramienta pone en una línea nueva las cláusulas principales (FROM, WHERE, ORDER BY…) y sangra las condiciones AND y OR.',
     'Resultado: cinco líneas, una por cláusula, con «and curso = 2» indentado bajo el WHERE.']),
 l=['Es un formateo básico: no pone las palabras clave en mayúsculas ni formatea subconsultas complejas o JOIN anidados.',
    'No comprueba que la consulta sea correcta. Ejecútala en tu gestor de base de datos para ver los errores.'],
 f=[('¿Funciona con MySQL, PostgreSQL y SQL Server?', 'Sí: las cláusulas básicas son las mismas en todos.'),
    ('¿Envía mi consulta a algún sitio?', 'No: el formato se aplica en tu navegador y no se ejecuta en ninguna base de datos.')])

A['editor-markdown'] = dict(
 u=['Convertir apuntes o documentación escrita en Markdown a HTML para una web.',
    'Comprobar cómo quedará un README antes de subirlo a GitHub.',
    'Aprender la sintaxis básica de Markdown viendo el resultado.'],
 p=('Convertir un título, una frase con negrita y un enlace, y una lista.',
    ['Escribe «# Título», en otra línea «**negrita** y [enlace](https://a.es)» y después «- uno».',
     'Pulsa Ejecutar.',
     'Resultado: <h1>Título</h1>, un párrafo con <strong> y <a href>, y una lista <ul><li>.']),
 l=['Admite la sintaxis básica (títulos, negritas, cursivas, enlaces y listas). Tablas, notas al pie o bloques de código avanzados de otras variantes de Markdown pueden no convertirse.',
    'Si vas a publicar HTML generado a partir de texto de otras personas, límpialo antes para evitar código malicioso.'],
 f=[('¿Qué es Markdown?', 'Un formato de texto sencillo para dar formato con símbolos: # para títulos, ** para negrita o - para listas.'),
    ('¿Dónde se usa?', 'En GitHub, en muchos foros, en apps de notas como Obsidian y en documentación técnica.')])

A['generador-tabla'] = dict(
 u=['Crear el esqueleto de una tabla en Markdown para un README o unos apuntes.',
    'Preparar rápidamente una cuadrícula de celdas para rellenar.',
    'Practicar la sintaxis de tablas de Markdown.'],
 p=('Crear una tabla de 3 filas y 2 columnas.',
    ['Escribe «3 2» y pulsa Ejecutar.',
     'La herramienta genera las filas con las celdas numeradas: | 1.1 | 1.2 |, | 2.1 | 2.2 |, | 3.1 | 3.2 |.',
     'Para que GitHub la muestre como tabla con cabecera, añade debajo de la primera fila una línea | --- | --- |, y sustituye los números por tu contenido.']),
 l=['El resultado no incluye la línea separadora de la cabecera (| --- |), que es obligatoria en Markdown para que se vea como tabla. Añádela a mano.',
    'Admite hasta 30 filas y 15 columnas.'],
 f=[('¿Cómo alineo una columna a la derecha?', 'En la línea separadora, escribe ---: en lugar de ---. Para centrar, :---:.'),
    ('¿Puedo poner negritas dentro de una celda?', 'Sí, con la sintaxis normal de Markdown: **texto**.')])

A['base64-codificador'] = dict(
 u=['Incluir un texto o unos datos en un formato que solo usa caracteres seguros (letras, números, + y /).',
    'Preparar credenciales para una cabecera de autenticación básica HTTP en pruebas.',
    'Practicar codificaciones en clase de informática.'],
 p=('Codificar «Hola, mundo» en Base64.',
    ['Escribe el texto y pulsa Ejecutar.',
     'La herramienta convierte el texto a bytes en UTF-8 y los agrupa de 3 en 3 para representarlos con 4 caracteres.',
     'Resultado: SG9sYSwgbXVuZG8=. El «=» final es relleno.']),
 l=['Base64 no es cifrado: cualquiera puede decodificarlo al instante. Nunca lo uses para «proteger» contraseñas o datos personales.',
    'El texto codificado ocupa aproximadamente un 33 % más que el original.'],
 f=[('¿Admite tildes y eñes?', 'Sí: el texto se codifica en UTF-8 antes de pasarlo a Base64.'),
    ('¿Qué significan los «=» del final?', 'Son relleno para que la longitud sea múltiplo de 4. Puede haber uno, dos o ninguno.')])

A['base64-decodificador'] = dict(
 u=['Leer el contenido de un dato en Base64 de una API, un correo o un archivo de configuración.',
    'Comprobar qué contiene un token o una cadena sospechosa antes de usarla.',
    'Verificar el resultado de un ejercicio de codificación.'],
 p=('Decodificar SG9sYSwgbXVuZG8=.',
    ['Pega la cadena y pulsa Ejecutar.',
     'La herramienta convierte cada grupo de 4 caracteres en 3 bytes y los interpreta como texto UTF-8.',
     'Resultado: «Hola, mundo».']),
 l=['Si la cadena representa un archivo binario (una imagen, un PDF), el resultado como texto saldrá ilegible. Para imágenes usa la herramienta de imagen a Base64.',
    'La variante «Base64URL», que usa - y _ en lugar de + y /, puede dar error: cambia esos caracteres antes de decodificar.'],
 f=[('¿Por qué me da error?', 'Suele deberse a espacios o saltos de línea en mitad de la cadena, a caracteres que no son de Base64 o a una cadena cortada.'),
    ('¿Puedo leer un token JWT?', 'Sus partes están en Base64URL: cambia - por + y _ por / y decodifica cada parte por separado. La firma no se puede «leer».')])

A['codificador-url'] = dict(
 u=['Poner un texto con espacios, tildes o símbolos como parámetro de una URL.',
    'Construir enlaces de búsqueda o de compartir en redes con un texto predefinido.',
    'Depurar problemas de enlaces que se rompen por caracteres especiales.'],
 p=('Codificar «café con leche & tostada».',
    ['Escribe el texto y pulsa Ejecutar.',
     'La herramienta sustituye cada carácter no permitido por su código: el espacio por %20, la «é» por %C3%A9 y el «&» por %26.',
     'Resultado: caf%C3%A9%20con%20leche%20%26%20tostada.']),
 l=['Codifica el texto como un componente de la URL, así que también convierte «/», «?» y «=». No pegues una URL completa si solo quieres codificar uno de sus parámetros.',
    'En los formularios web, los espacios a veces se codifican como «+» en lugar de %20; los dos se entienden en los parámetros de consulta.'],
 f=[('¿Por qué hay que codificar el «&»?', 'Porque en una URL separa unos parámetros de otros. Sin codificar, el texto se cortaría ahí.'),
    ('¿Las tildes ocupan más?', 'Sí: cada letra con tilde ocupa 2 bytes en UTF-8 y se convierte en dos códigos, como %C3%A9.')])

A['decodificador-url'] = dict(
 u=['Leer una URL llena de códigos %, como las de los resultados de búsqueda o las de seguimiento.',
    'Ver qué parámetros lleva un enlace antes de abrirlo.',
    'Depurar parámetros que llegan codificados a un servidor o un formulario.'],
 p=('Decodificar caf%C3%A9%20con%20leche.',
    ['Pega el texto y pulsa Ejecutar.',
     'La herramienta sustituye cada código por su carácter: %20 por un espacio y %C3%A9 por «é».',
     'Resultado: «café con leche».']),
 l=['Si el texto tiene un % que no forma parte de un código válido (por ejemplo, «50 %» sin codificar), la herramienta dará error.',
    'El signo «+» no se convierte en espacio: en algunos formularios se usa así, y tendrás que cambiarlo a mano.'],
 f=[('¿Es seguro abrir el enlace después?', 'Decodificar solo muestra el texto; no comprueba si la web de destino es segura. Fíjate en el dominio antes de abrirlo.'),
    ('¿Qué es el «doble codificado»?', 'Cuando un texto se ha codificado dos veces y aparece %2520 en lugar de %20. Decodifícalo dos veces.')])

A['ascii-texto'] = dict(
 u=['Saber el código numérico de un carácter para programar o depurar.',
    'Detectar caracteres invisibles o raros que rompen un archivo (espacios especiales, comillas tipográficas).',
    'Estudiar la codificación de caracteres en clase de informática.'],
 p=('Ver los códigos de «Añ€».',
    ['Escribe el texto y pulsa Ejecutar.',
     'La herramienta muestra cada carácter con su número de Unicode en decimal.',
     'Resultado: A = 65, ñ = 241, € = 8364. Solo la «A» está en el ASCII original, que llega hasta el 127.']),
 l=['Muestra el código Unicode (el punto de código), no los bytes que ocupa cada carácter en UTF-8: la «ñ» es el 241, pero en UTF-8 ocupa 2 bytes.',
    'Algunos emojis están formados por varios puntos de código y aparecerán como varias líneas.'],
 f=[('¿Qué diferencia hay entre ASCII y Unicode?', 'ASCII es un estándar de 128 caracteres (letras inglesas, números y símbolos básicos). Unicode incluye todos los alfabetos, símbolos y emojis, y sus primeros 128 códigos coinciden con ASCII.'),
    ('¿Cómo veo el código en hexadecimal?', 'Convierte el número: 241 en decimal es F1 en hexadecimal, que se escribe U+00F1.')])

A['convertidor-timestamp'] = dict(
 u=['Interpretar las fechas guardadas como número en bases de datos, registros o APIs.',
    'Convertir una fecha a timestamp para hacer pruebas en un programa.',
    'Comprobar cuándo se generó un archivo, un token o un evento.'],
 p=('Convertir el timestamp 1757980800.',
    ['Escribe el número y calcula.',
     'Como tiene 10 cifras, la herramienta lo interpreta en segundos y lo multiplica por 1.000.',
     'Resultado: 2025-09-16T00:00:00.000Z, es decir, la medianoche del 16 de septiembre de 2025 en hora UTC (las 2:00 en la España peninsular, en horario de verano).']),
 l=['El resultado ISO está en UTC (la «Z» final). Para la hora de España suma 1 hora en invierno y 2 en verano.',
    'Los timestamps de 13 cifras están en milisegundos (habitual en JavaScript); los de 10, en segundos (habitual en Unix y PHP). La herramienta distingue ambos por su longitud.'],
 f=[('¿Qué es un timestamp Unix?', 'Los segundos transcurridos desde el 1 de enero de 1970 a las 00:00 UTC.'),
    ('¿Qué es el problema del año 2038?', 'Los sistemas que guardan el timestamp en un entero de 32 bits con signo se desbordarán el 19 de enero de 2038. Los sistemas modernos usan 64 bits.')])

A['generador-cron'] = dict(
 u=['Entender qué hace una tarea programada de un servidor antes de modificarla.',
    'Comprobar la expresión de una copia de seguridad o de un envío automático.',
    'Aprender la sintaxis de cron en sistemas operativos o en administración de sistemas.'],
 p=('¿Qué significa */15 9-17 * * 1-5?',
    ['Escribe la expresión y pulsa Ejecutar.',
     'La herramienta explica cada campo: minuto, hora, día del mes, mes y día de la semana.',
     'Resultado: se ejecuta cada 15 minutos entre las 9 y las 17 h, de lunes a viernes.']),
 l=['Las tareas se ejecutan en la zona horaria del servidor, que muchas veces es UTC. Una tarea a las 9:00 en un servidor en UTC se ejecuta a las 10:00 o 11:00 en España.',
    'Algunos servicios (como GitHub Actions o ciertos programadores en la nube) usan variantes con un campo extra para los segundos o el año. La herramienta explica el formato clásico de 5 campos.'],
 f=[('¿Qué significa el asterisco?', 'Cualquier valor: un * en el campo del mes significa «todos los meses».'),
    ('¿El 0 es domingo o lunes?', 'En cron, el 0 (y también el 7 en muchos sistemas) es domingo.')])

A['generador-uuid'] = dict(
 u=['Crear identificadores únicos para registros de una base de datos o elementos de una app.',
    'Generar datos de prueba con identificadores realistas.',
    'Nombrar archivos o recursos sin riesgo de que se repitan.'],
 p=('Generar un UUID para un nuevo registro.',
    ['Pulsa Ejecutar sin escribir nada.',
     'La herramienta pide al navegador un UUID versión 4, generado con un generador aleatorio criptográficamente seguro.',
     'Resultado: una cadena de 36 caracteres como 3f2b8c1e-9a4d-4e7b-8c21-5d6f7a8b9c0d. El 4 que abre el tercer grupo indica la versión.']),
 l=['Un UUID v4 es aleatorio: no contiene la fecha ni ningún dato. Si necesitas que los identificadores se puedan ordenar por fecha de creación, usa UUID v7 u otro sistema.',
    'Aunque la probabilidad de repetir uno es despreciable, no lo uses como contraseña ni como secreto: es un identificador, no una clave.'],
 f=[('¿Puede salir el mismo UUID dos veces?', 'En la práctica no: hay unos 5,3 × 10³⁶ UUID v4 posibles.'),
    ('¿Es lo mismo UUID que GUID?', 'Sí: GUID es el nombre que usa Microsoft para el mismo estándar.')])

A['probador-regex'] = dict(
 u=['Comprobar una expresión regular antes de ponerla en un programa o un formulario.',
    'Extraer coincidencias (correos, números, fechas) de un texto.',
    'Aprender expresiones regulares probando cambios y viendo el efecto.'],
 p=('Encontrar los números de 4 cifras en «Pedido 2024, factura 1350 y código 7».',
    ['Escribe el patrón \\b\\d{4}\\b, una línea con ---, el texto, otra línea con --- y las opciones (g).',
     'Pulsa Ejecutar.',
     'Resultado: 2024 y 1350. El 7 no aparece porque solo tiene una cifra.']),
 l=['Usa el motor de expresiones regulares de JavaScript. Algunas funciones de otros lenguajes (como ciertas búsquedas hacia atrás antiguas o las expresiones de PCRE) pueden comportarse distinto.',
    'Si el patrón tiene un error de sintaxis, verás el mensaje de error del navegador.'],
 f=[('¿Qué hace la opción «g»?', 'Busca todas las coincidencias, no solo la primera. Añade «i» para no distinguir mayúsculas: «gi».'),
    ('¿Qué significa \\b?', 'Un límite de palabra: obliga a que la coincidencia empiece o termine entre una letra o número y algo que no lo es.')])

A['generador-regex-basico'] = dict(
 u=['Validar en un formulario un teléfono, un correo o un número sin escribir la expresión desde cero.',
    'Copiar un patrón listo para JavaScript o para el atributo pattern de HTML.',
    'Ver ejemplos de expresiones regulares comentadas para aprender.'],
 p=('Obtener una expresión para validar teléfonos españoles.',
    ['Escribe «telefono» y pulsa Ejecutar.',
     'La herramienta devuelve el patrón para un teléfono de 9 cifras que empieza por 6, 7, 8 o 9, con el prefijo +34 opcional y espacios opcionales.',
     'Te da tres versiones: el patrón, cómo usarlo en JavaScript y cómo ponerlo en el atributo pattern de HTML (sin ^ ni $).']),
 l=['Los patrones cubren los casos habituales, no todos: el de correo, por ejemplo, rechaza algunas direcciones raras pero válidas. Para formularios es suficiente.',
    'Validar en el navegador no basta: si los datos llegan a un servidor, valídalos también allí.'],
 f=[('¿Qué tipos ofrece?', 'Correo electrónico, teléfono, número y palabra.'),
    ('¿Por qué el pattern de HTML no lleva ^ ni $?', 'Porque el atributo pattern ya obliga a que coincida el valor completo.')])
