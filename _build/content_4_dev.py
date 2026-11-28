T = {}

T['formateador-json'] = dict(
 kicker='Desarrollo · JSON',
 desc='Formatea y embellece JSON con sangría de 2 espacios. Detecta errores de sintaxis y explica los más comunes.',
 h2='Formatear JSON para que sea legible',
 intro=['Pega un JSON compacto, por ejemplo la respuesta de una API, y obtenlo indentado con 2 espacios, con cada clave en su propia línea. Si el JSON no es válido, verás el error.'],
 how=['El texto se analiza con el intérprete JSON estándar del navegador (<code>JSON.parse</code>) y se vuelve a escribir con sangría (<code>JSON.stringify(datos, null, 2)</code>). Si algo no cumple la especificación, el intérprete falla y se muestra el motivo.'],
 ex=[('{"nombre":"Ana","edad":21}','{\n  "nombre": "Ana",\n  "edad": 21\n}'.replace('\n','<br>')),('[1,2,3]','[ 1, 2, 3 ] en varias líneas'),("{'a':1}",'Error: JSON exige comillas dobles'),('{"a":1,}','Error: coma final no permitida')],
 tips=['Errores típicos: comillas simples, comas al final, claves sin comillas y comentarios. Ninguno está permitido en JSON.','Para enviar el JSON por red o guardarlo ocupando menos, usa el minificador JSON.','Si solo quieres saber si es válido, el validador JSON te da una respuesta directa.'],
 faq=[('¿Cambia el orden de las claves?','No. Se conserva el orden original.'),('¿Es seguro pegar datos de mi API?','El formateo se hace en tu navegador, pero evita pegar tokens o datos personales en cualquier herramienta online.')],
 rel=['validador-json','minificador-json','json-a-texto'],
 guides=[('json-valido-y-legible','Guía: JSON válido y legible')])

T['minificador-json'] = dict(
 kicker='Desarrollo · JSON',
 desc='Minifica JSON eliminando espacios y saltos de línea sin cambiar los datos. Cuánto se ahorra y cuándo conviene.',
 h2='Minificar JSON',
 intro=['Convierte un JSON con sangría en una sola línea compacta. Sirve para guardar configuraciones, enviar datos a una API o incrustar JSON en un atributo HTML.'],
 how=['Se analiza el JSON y se vuelve a escribir sin espacios ni saltos de línea fuera de las cadenas. Los espacios dentro de los textos («Hola mundo») se mantienen.',
      'En un JSON con mucha sangría el tamaño suele bajar entre un 15 % y un 40 %. Con compresión gzip en el servidor la diferencia final es menor.'],
 ex=[('{\n  "a": 1,\n  "b": [1, 2]\n}'.replace('\n','<br>'),'{"a":1,"b":[1,2]}'),('{"texto": "hola mundo"}','{"texto":"hola mundo"}')],
 tips=['Minificar no protege los datos: se pueden volver a formatear en un segundo.','Si el JSON tiene errores, la herramienta te avisa en lugar de minificar.','Conserva siempre una versión formateada en tu proyecto para poder editarla.'],
 faq=[('¿Pierdo información al minificar?','No. Solo se eliminan espacios que no forman parte de los datos.'),('¿Sirve para JSON con comentarios?','No: los comentarios no son JSON válido. Quítalos antes.')],
 rel=['formateador-json','validador-json','minificador-css'])

T['validador-json'] = dict(
 kicker='Desarrollo · JSON',
 desc='Comprueba si un JSON es válido y muestra el error de sintaxis. Lista de los fallos más frecuentes y cómo corregirlos.',
 h2='Validar un JSON',
 intro=['Pega un JSON y sabrás al instante si es válido. Si no lo es, verás el mensaje de error del intérprete, que normalmente indica la posición del fallo.'],
 how=['Se usa el analizador estándar <code>JSON.parse</code>, el mismo que usan los navegadores y Node.js, así que si aquí es válido también lo será en tu aplicación JavaScript.'],
 ex=[('{"ok":true}','✓ JSON válido'),('{ok:true}','Error: las claves necesitan comillas dobles'),('{"a":1,}','Error: coma final'),('{"a":"línea\nnueva"}'.replace('\n','\\n'),'✓ válido (salto escapado como \\n)'),('{"a":undefined}','Error: undefined no existe en JSON')],
 tips=['JSON solo admite: objetos, arreglos, cadenas con comillas dobles, números, true, false y null.','Los números no pueden tener ceros a la izquierda (007) ni ser NaN o Infinity.','Si el error está en una posición concreta, busca el carácter anterior: suele ser una coma o una comilla.'],
 faq=[('¿Valida contra un esquema (JSON Schema)?','No. Comprueba la sintaxis, no la estructura de los datos.'),('¿JSON y objeto JavaScript son lo mismo?','No. JSON es más estricto: no admite comentarios, comillas simples ni funciones.')],
 rel=['formateador-json','json-a-texto','validador-xml'],
 guides=[('json-valido-y-legible','Guía: JSON válido y legible')])

T['json-a-texto'] = dict(
 kicker='Desarrollo · JSON',
 desc='Convierte un JSON en texto legible clave: valor, con rutas como usuario.direccion.ciudad. Ideal para revisar respuestas de API.',
 h2='Convertir JSON en texto legible',
 intro=['En lugar de llaves y corchetes, obtén una línea por dato con su ruta completa: <code>usuario.nombre: Ana</code>. Es la forma más rápida de revisar una respuesta de API o explicar un JSON a alguien que no programa.'],
 how=['La herramienta recorre el JSON de forma recursiva. Cada objeto añade su clave a la ruta con un punto y cada elemento de un arreglo añade su índice entre corchetes.'],
 ex=[('{"usuario":{"nombre":"Ana","edad":21}}','usuario.nombre: Ana<br>usuario.edad: 21'),('{"tags":["redes","fp"]}','tags[0]: redes<br>tags[1]: fp'),('{"activo":true,"nota":null}','activo: true<br>nota: null')],
 tips=['Las rutas que genera sirven tal cual para acceder al dato en JavaScript: <code>datos.usuario.nombre</code>.','Si el JSON es muy grande, busca la ruta que te interesa con Ctrl+F en el resultado.','Si el JSON no es válido, verás el error. Revísalo con el validador.'],
 faq=[('¿Qué pasa con arreglos vacíos u objetos vacíos?','Se muestran como [] o {} en su ruta.'),('¿Puedo volver a JSON?','No desde aquí. El objetivo es leer los datos, no transformarlos.')],
 rel=['formateador-json','json-csv','validador-json'])

T['csv-json'] = dict(
 kicker='Desarrollo · Datos',
 desc='Convierte CSV a JSON usando la primera fila como cabecera. Admite comillas y comas dentro de campos.',
 h2='Convertir CSV a JSON',
 intro=['Pega un CSV exportado de Excel, Google Sheets o una base de datos y obtén un arreglo JSON de objetos, uno por fila, con las columnas como claves.'],
 how=['La primera línea se toma como cabecera. Cada línea siguiente se convierte en un objeto. Los campos entre comillas pueden contener comas («"Madrid, España"») y las comillas dobles se escapan duplicándolas ("").'],
 ex=[('nombre,edad<br>Ana,21<br>Luis,25','[{"nombre":"Ana","edad":"21"},{"nombre":"Luis","edad":"25"}]'),('ciudad,pais<br>"Madrid, centro",España','[{"ciudad":"Madrid, centro","pais":"España"}]')],
 tips=['Todos los valores salen como texto ("21"). Si necesitas números, conviértelos en tu código.','Excel en español suele exportar CSV con punto y coma (;). Cámbialo por comas o exporta como «CSV UTF-8».','Necesitas al menos la cabecera y una fila de datos.'],
 faq=[('¿Admite tabulaciones?','Está pensado para comas. Sustituye las tabulaciones por comas antes.'),('¿Qué pasa si una fila tiene menos columnas?','Las claves que faltan quedan vacías.')],
 rel=['json-csv','formateador-json','generador-tabla'])

T['json-csv'] = dict(
 kicker='Desarrollo · Datos',
 desc='Convierte un arreglo JSON de objetos a CSV para abrirlo en Excel o Google Sheets. Une todas las claves como columnas.',
 h2='Convertir JSON a CSV',
 intro=['Pega un arreglo de objetos JSON (por ejemplo, el resultado de una API) y obtén un CSV con una columna por clave, listo para abrir en una hoja de cálculo.'],
 how=['Se reúnen todas las claves que aparecen en algún objeto para formar la cabecera. Cada objeto se convierte en una fila. Los valores con comas, comillas o saltos de línea se ponen entre comillas para que el CSV siga siendo válido.'],
 ex=[('[{"nombre":"Ana","edad":21},{"nombre":"Luis"}]','nombre,edad<br>Ana,21<br>Luis,'),('[{"ciudad":"Madrid, centro"}]','ciudad<br>"Madrid, centro"')],
 tips=['La entrada debe ser un arreglo <code>[ … ]</code> de objetos. Un objeto suelto no vale.','Los objetos anidados no se aplanan: aparecerán como texto JSON en la celda.','Para que Excel muestre bien las tildes, importa el archivo como UTF-8.'],
 faq=[('¿Qué pasa si los objetos tienen claves distintas?','Se crean columnas para todas y quedan vacías las celdas que no existan en un objeto.'),('¿Puedo descargar el resultado?','Puedes copiarlo y guardarlo en un archivo de texto con la extensión .csv.')],
 rel=['csv-json','json-a-texto','formateador-json'])

T['validador-xml'] = dict(
 kicker='Desarrollo · XML',
 desc='Comprueba si un documento XML está bien formado: etiquetas cerradas, anidación correcta y un único elemento raíz.',
 h2='Validar que un XML está bien formado',
 intro=['Pega un XML (un sitemap, un feed RSS, un archivo de configuración o un ejercicio de Lenguajes de Marcas) y comprueba si está bien formado.'],
 how=['Se usa el analizador XML del navegador (<code>DOMParser</code>). Un XML está <strong>bien formado</strong> si tiene un único elemento raíz, todas las etiquetas se cierran en el orden correcto, los atributos van entre comillas y los caracteres especiales están escapados.'],
 ex=[('&lt;a&gt;&lt;b&gt;1&lt;/b&gt;&lt;/a&gt;','✓ XML válido'),('&lt;a&gt;&lt;b&gt;1&lt;/a&gt;&lt;/b&gt;','✗ etiquetas mal anidadas'),('&lt;a&gt;1&lt;/a&gt;&lt;a&gt;2&lt;/a&gt;','✗ dos elementos raíz'),('&lt;a x=1/&gt;','✗ atributo sin comillas'),('&lt;t&gt;A &amp; B&lt;/t&gt;','✗ «&amp;» debe escribirse &amp;amp;')],
 tips=['«Bien formado» no es lo mismo que «válido contra un DTD o XSD». Esta herramienta comprueba lo primero.','XML distingue mayúsculas: &lt;Nota&gt; y &lt;/nota&gt; no casan.','Escapa &lt; como &amp;lt; y &amp; como &amp;amp; dentro del texto.'],
 faq=[('¿Valida HTML?','HTML no tiene por qué ser XML válido (por ejemplo, &lt;br&gt; sin cerrar). Usa esta herramienta para XML o XHTML.'),('¿Valida contra un esquema XSD?','No, solo la sintaxis.')],
 rel=['validador-json','sitemap-generator','formateador-html'])

T['formateador-html'] = dict(
 kicker='Desarrollo · HTML',
 desc='Formatea código HTML con sangría según la anidación de etiquetas. Útil para leer HTML minificado o copiado del inspector.',
 h2='Formatear e indentar HTML',
 intro=['Pega HTML en una sola línea o mal indentado y obtenlo con cada etiqueta en su línea y una sangría de dos espacios por nivel.'],
 how=['La herramienta separa las etiquetas, aumenta la sangría al abrir una etiqueta y la reduce al cerrarla. Las etiquetas vacías como <code>&lt;br&gt;</code>, <code>&lt;img&gt;</code> o <code>&lt;meta&gt;</code> no cambian el nivel.'],
 ex=[('&lt;ul&gt;&lt;li&gt;Uno&lt;/li&gt;&lt;li&gt;Dos&lt;/li&gt;&lt;/ul&gt;','&lt;ul&gt;<br>&nbsp;&nbsp;&lt;li&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;Uno<br>&nbsp;&nbsp;&lt;/li&gt;…'),('&lt;p&gt;Hola&lt;br&gt;mundo&lt;/p&gt;','el &lt;br&gt; mantiene el nivel')],
 tips=['No formatees el contenido de &lt;pre&gt; ni &lt;textarea&gt;: ahí los espacios importan.','Formatear añade espacios entre elementos en línea (&lt;span&gt;, &lt;a&gt;), lo que puede cambiar ligeramente cómo se ve.','Para el proceso contrario, usa el minificador HTML.'],
 faq=[('¿Corrige errores de HTML?','No. Solo reorganiza el código; si una etiqueta no se cierra, la sangría lo reflejará.'),('¿Formatea el CSS y el JS incrustados?','No. Para el CSS usa el formateador CSS.')],
 rel=['minificador-html','formateador-css','validador-xml'])

T['minificador-html'] = dict(
 kicker='Desarrollo · HTML',
 desc='Minifica HTML eliminando comentarios y espacios entre etiquetas para reducir el peso de una página.',
 h2='Minificar HTML',
 intro=['Reduce el tamaño de un HTML eliminando comentarios, saltos de línea y espacios innecesarios entre etiquetas. Es útil para correos HTML, plantillas o páginas estáticas.'],
 how=['Se eliminan los comentarios <code>&lt;!-- … --&gt;</code>, los espacios entre una etiqueta de cierre y la siguiente de apertura, y los espacios múltiples se reducen a uno.'],
 ex=[('&lt;ul&gt;<br>&nbsp;&nbsp;&lt;li&gt;Uno&lt;/li&gt;<br>&lt;/ul&gt;','&lt;ul&gt;&lt;li&gt;Uno&lt;/li&gt;&lt;/ul&gt;'),('&lt;!-- nota --&gt;&lt;p&gt;Hola&lt;/p&gt;','&lt;p&gt;Hola&lt;/p&gt;')],
 tips=['Revisa los bloques &lt;pre&gt; y &lt;textarea&gt; después de minificar: pueden perder espacios importantes.','Quitar espacios entre botones o enlaces en línea puede juntarlos visualmente.','Los comentarios condicionales de Outlook (&lt;!--[if mso]&gt;) también se eliminan: no minifiques así un correo para Outlook.'],
 faq=[('¿Cuánto se ahorra?','Depende de la sangría original. En plantillas muy indentadas, entre un 10 % y un 25 %.'),('¿Minifica el CSS y el JS internos?','Solo reduce espacios. Para el CSS usa el minificador CSS.')],
 rel=['formateador-html','minificador-css','minificador-json'])

T['formateador-css'] = dict(
 kicker='Desarrollo · CSS',
 desc='Formatea CSS minificado: una propiedad por línea, sangría y espacios tras los dos puntos. Ideal para leer hojas de estilo comprimidas.',
 h2='Formatear CSS',
 intro=['Pega CSS minificado o desordenado y obtenlo con un selector por bloque, una propiedad por línea y sangría de dos espacios. Así es mucho más fácil leerlo y editarlo.'],
 how=['Cada <code>{</code> abre un bloque con más sangría, cada <code>;</code> termina una propiedad y cada <code>}</code> cierra el bloque. También se añade un espacio después de los dos puntos de cada propiedad.'],
 ex=[('a{color:red;margin:0}','a {<br>&nbsp;&nbsp;color: red;<br>&nbsp;&nbsp;margin: 0;<br>}'),('@media(max-width:600px){p{font-size:14px}}','bloque @media con la regla anidada indentada')],
 tips=['No cambia el orden de las reglas ni el significado del CSS.','Si el CSS tiene llaves desequilibradas, la sangría saldrá descuadrada: es una buena forma de encontrar el error.','Para publicar, vuelve a comprimirlo con el minificador CSS.'],
 faq=[('¿Funciona con SCSS o LESS?','Con sintaxis sencilla sí. Las funciones y los mixins pueden no quedar perfectos.'),('¿Ordena las propiedades?','No. Respeta el orden original.')],
 rel=['minificador-css','gradiente-css','formateador-html'])

T['minificador-css'] = dict(
 kicker='Desarrollo · CSS',
 desc='Minifica CSS eliminando comentarios, espacios y saltos de línea. Reduce el peso de tus hojas de estilo.',
 h2='Minificar CSS',
 intro=['Comprime una hoja de estilos eliminando comentarios, saltos de línea y espacios alrededor de llaves, dos puntos, puntos y comas y comas.'],
 how=['Se eliminan los comentarios <code>/* … */</code>, los espacios en blanco se reducen a uno y se quitan los espacios junto a <code>{ } : ; , &gt;</code>. El resultado queda en una sola línea.'],
 ex=[('a {<br>&nbsp;&nbsp;color: red; /* rojo */<br>}','a{color:red;}'),('h1 , h2 { margin : 0 }','h1,h2{margin:0}')],
 tips=['Guarda siempre el CSS original sin minificar para seguir editándolo.','En una web, comprueba que el servidor también usa compresión gzip o brotli: el ahorro se suma.','Si usas un framework (Vite, Webpack), la minificación ya se hace al compilar.'],
 faq=[('¿Puede romper mi CSS?','En casos normales no. Revisa los valores con espacios significativos, como las cadenas en content: "".'),('¿Elimina reglas que no se usan?','No. Solo comprime el texto.')],
 rel=['formateador-css','minificador-html','gradiente-css'])

T['formateador-sql'] = dict(
 kicker='Desarrollo · SQL',
 desc='Formatea consultas SQL poniendo FROM, WHERE, GROUP BY y ORDER BY en líneas separadas. Útil para Bases de Datos y depuración.',
 h2='Formatear una consulta SQL',
 intro=['Pega una consulta SQL escrita en una línea y obtenla organizada: cada cláusula principal en su línea y las condiciones AND / OR indentadas.'],
 how=['Se inserta un salto de línea antes de FROM, WHERE, GROUP BY, ORDER BY, HAVING, LIMIT, VALUES y SET, y las condiciones AND / OR se indentan debajo del WHERE. No se modifica nada más de la consulta.'],
 ex=[('SELECT * FROM alumnos WHERE nota &gt;= 5 AND curso = 1 ORDER BY apellido','SELECT *<br>FROM alumnos<br>WHERE nota &gt;= 5<br>&nbsp;&nbsp;AND curso = 1<br>ORDER BY apellido'),('UPDATE t SET a = 1 WHERE id = 3','UPDATE t<br>SET a = 1<br>WHERE id = 3')],
 tips=['Las palabras clave se detectan en mayúsculas o minúsculas.','Para consultas con subconsultas o JOIN complejos, revisa la sangría a mano.','Formatear no ejecuta ni valida la consulta.'],
 faq=[('¿Sirve para MySQL, PostgreSQL y SQLite?','Sí, porque las cláusulas básicas son comunes a todos.'),('¿Detecta errores de sintaxis?','No. Solo reorganiza el texto.')],
 rel=['formateador-json','formateador-css','generador-tabla'])

T['editor-markdown'] = dict(
 kicker='Desarrollo · Markdown',
 desc='Convierte Markdown a HTML: títulos, negrita, cursiva, listas, enlaces, código y citas. Chuleta de sintaxis incluida.',
 h2='Convertir Markdown a HTML',
 intro=['Escribe en Markdown y obtén el HTML equivalente, listo para pegar en una web, un CMS o un correo. También sirve para aprender la sintaxis viendo qué genera cada símbolo.'],
 how=['La herramienta reconoce la sintaxis básica: <code>#</code> a <code>######</code> para títulos, <code>**negrita**</code>, <code>*cursiva*</code>, <code>`código`</code>, listas con <code>-</code> o <code>1.</code>, citas con <code>&gt;</code>, enlaces <code>[texto](url)</code> y bloques de código entre <code>```</code>.'],
 ex=[('# Título','&lt;h1&gt;Título&lt;/h1&gt;'),('**importante**','&lt;strong&gt;importante&lt;/strong&gt;'),('- uno<br>- dos','&lt;ul&gt;&lt;li&gt;uno&lt;/li&gt;&lt;li&gt;dos&lt;/li&gt;&lt;/ul&gt;'),('[AppQuickUtils](https://appquickutils.com)','&lt;a href="https://appquickutils.com"&gt;AppQuickUtils&lt;/a&gt;'),('&gt; cita','&lt;blockquote&gt;cita&lt;/blockquote&gt;')],
 ex_head=('Markdown','HTML'),
 tips=['Deja una línea en blanco entre párrafos: si no, se unen.','Las tablas y las notas al pie de GitHub no están incluidas en esta versión básica.','El HTML que escribas dentro del Markdown se escapa, para que el resultado sea seguro.'],
 faq=[('¿Dónde se usa Markdown?','En README de GitHub, Notion, Obsidian, Discord, foros y muchos generadores de webs estáticas.'),('¿Qué diferencia hay entre * y _?','Ninguna para cursiva y negrita: *texto* y _texto_ dan lo mismo.')],
 rel=['formateador-html','generador-tabla','texto-a-pdf'])

T['generador-tabla'] = dict(
 kicker='Desarrollo · Markdown',
 desc='Genera la estructura de una tabla Markdown con el número de filas y columnas que necesites, lista para rellenar.',
 h2='Generar una tabla en Markdown',
 intro=['Indica filas y columnas (por ejemplo <code>5 3</code>) y obtén el esqueleto de una tabla con barras verticales, listo para rellenar en un README, Notion o un documento Markdown.'],
 how=['Cada fila es una línea con celdas separadas por <code>|</code>. Las celdas vienen numeradas (1.1, 1.2…) para que sepas dónde va cada dato. Se admiten hasta 30 filas y 15 columnas.',
      'Para que GitHub la muestre como tabla, añade bajo la primera fila una línea separadora del tipo <code>|---|---|---|</code>.'],
 ex=[('2 3','| 1.1 | 1.2 | 1.3 |<br>| 2.1 | 2.2 | 2.3 |'),('5 2','5 filas de 2 columnas')],
 ex_head=('Filas y columnas','Resultado'),
 tips=['Alinea una columna a la derecha con <code>---:</code> en la línea separadora, o al centro con <code>:---:</code>.','Las barras no tienen que estar alineadas: Markdown funciona igual.','Para convertir datos que ya tienes en CSV, pásalos primero a JSON o pega el CSV en una hoja de cálculo.'],
 faq=[('¿Puedo meter saltos de línea dentro de una celda?','En Markdown estándar no. Usa &lt;br&gt; si tu plataforma lo admite.'),('¿Funciona en Word?','Word no interpreta Markdown directamente. Convierte antes el documento con un editor compatible.')],
 rel=['editor-markdown','csv-json','lorem-ipsum'])

T['base64-codificador'] = dict(
 kicker='Desarrollo · Codificación',
 desc='Codifica texto a Base64 con soporte para tildes y emojis (UTF-8). Qué es Base64, para qué sirve y por qué no es cifrado.',
 h2='Codificar texto en Base64',
 intro=['Convierte cualquier texto a Base64. Se usa para enviar datos binarios por canales de solo texto, en cabeceras HTTP Basic, en data URIs y en muchos ficheros de configuración.'],
 how=['El texto se pasa a bytes UTF-8 y cada grupo de 3 bytes (24 bits) se divide en 4 bloques de 6 bits. Cada bloque se representa con uno de 64 caracteres: A–Z, a–z, 0–9, + y /. Si faltan bytes al final, se completa con <code>=</code>.',
      'Por eso el resultado ocupa aproximadamente un 33 % más que el original.'],
 ex=[('Hola','SG9sYQ=='),('AppQuickUtils','QXBwUXVpY2tVdGlscw=='),('ñ','w7E='),('usuario:clave','dXN1YXJpbzpjbGF2ZQ== (cabecera HTTP Basic)')],
 tips=['Base64 <strong>no es cifrado</strong>: cualquiera puede decodificarlo. No lo uses para ocultar contraseñas.','Para convertir una imagen a Base64 usa la herramienta específica de imagen a Base64.','En URLs se usa una variante («base64url») que sustituye + y / por - y _.'],
 faq=[('¿Por qué termina en = o ==?','Es el relleno para completar el último grupo de 4 caracteres.'),('¿Funciona con emojis?','Sí, porque el texto se codifica en UTF-8 antes de convertirlo.')],
 rel=['base64-decodificador','base64-imagen','codificador-url'])

T['base64-decodificador'] = dict(
 kicker='Desarrollo · Codificación',
 desc='Decodifica cadenas Base64 a texto legible (UTF-8). Errores típicos al decodificar y cómo detectar Base64.',
 h2='Decodificar Base64 a texto',
 intro=['Pega una cadena Base64 y obtén el texto original. Es útil para leer tokens, cabeceras, valores de configuración o datos que te llegan codificados.'],
 how=['Cada 4 caracteres Base64 se convierten en 3 bytes y después se interpretan como texto UTF-8. Los espacios del principio y del final se ignoran.'],
 ex=[('SG9sYQ==','Hola'),('w7E=','ñ'),('dXN1YXJpbzpjbGF2ZQ==','usuario:clave'),('SG9sYQ','error o resultado incompleto (falta el relleno)')],
 tips=['Si la cadena contiene - o _, es base64url: sustitúyelos por + y / antes de decodificar.','Un JWT tiene tres partes separadas por puntos. Decodifica la primera o la segunda por separado, no el token entero.','Si el resultado son caracteres raros, probablemente el contenido original era binario (una imagen o un archivo), no texto.'],
 faq=[('¿Puedo decodificar una imagen?','Obtendrías bytes ilegibles. Pega la data URI directamente en la barra del navegador para verla.'),('¿Es seguro pegar tokens aquí?','La decodificación es local, pero trata los tokens como secretos y evita compartirlos.')],
 rel=['base64-codificador','decodificador-url','hash-sha256'])

T['codificador-url'] = dict(
 kicker='Desarrollo · Web',
 desc='Codifica texto para URL (percent-encoding): espacios, tildes y símbolos. Cuándo hace falta y ejemplos de parámetros.',
 h2='Codificar texto para una URL',
 intro=['Convierte texto para usarlo con seguridad como parámetro de una URL. Los espacios, las tildes y los símbolos como &amp;, ? o = se sustituyen por su código %XX.'],
 how=['Se usa <code>encodeURIComponent</code>: cada carácter que no sea letra, número o uno de <code>- _ . ! ~ * \' ( )</code> se convierte a bytes UTF-8 y cada byte se escribe como % seguido de dos cifras hexadecimales.'],
 ex=[('hola mundo','hola%20mundo'),('café','caf%C3%A9'),('a&amp;b=c','a%26b%3Dc'),('¿qué?','%C2%BFqu%C3%A9%3F')],
 tips=['Codifica solo el <strong>valor</strong> del parámetro, no la URL entera, o romperás las barras y el ://.','En formularios HTML los espacios a veces se codifican como + en lugar de %20. Los dos se aceptan en la parte de consulta.','Para leer una URL codificada, usa el decodificador URL.'],
 faq=[('¿Por qué la é se convierte en dos códigos?','Porque en UTF-8 ocupa dos bytes (C3 A9) y cada byte se codifica por separado.'),('¿Es lo mismo que Base64?','No. Base64 transforma todo el contenido; la codificación URL solo los caracteres problemáticos.')],
 rel=['decodificador-url','parser-url','utm-builder'])

T['decodificador-url'] = dict(
 kicker='Desarrollo · Web',
 desc='Decodifica URLs con %20, %C3%A9 y otros códigos para leerlas de forma legible. Errores habituales y ejemplos.',
 h2='Decodificar una URL',
 intro=['Convierte una URL o un parámetro lleno de códigos %XX en texto legible. Es útil para entender enlaces de seguimiento, búsquedas o redirecciones.'],
 how=['Se usa <code>decodeURIComponent</code>: cada secuencia %XX se convierte en su byte y los bytes se interpretan como UTF-8.'],
 ex=[('hola%20mundo','hola mundo'),('caf%C3%A9','café'),('https%3A%2F%2Fejemplo.com','https://ejemplo.com'),('100%','Error: % sin código válido')],
 tips=['El signo + no se convierte en espacio con esta función. Si tu texto viene de un formulario, sustituye antes los + por espacios.','Si una URL está codificada dos veces (%2520), decodifícala dos veces.','Para ver cada parte de la URL por separado, usa el analizador de URL.'],
 faq=[('¿Por qué da error?','Hay un % que no va seguido de dos cifras hexadecimales válidas, o una secuencia UTF-8 incompleta.'),('¿Es seguro abrir la URL decodificada?','Decodificarla no la abre. Revisa el dominio antes de visitarla.')],
 rel=['codificador-url','parser-url','base64-decodificador'])

T['ascii-texto'] = dict(
 kicker='Desarrollo · Codificación',
 desc='Muestra el código ASCII / Unicode de cada carácter de un texto. Tabla de códigos habituales y diferencia entre ASCII y Unicode.',
 h2='Ver el código ASCII o Unicode de cada carácter',
 intro=['Escribe un texto y obtén cada carácter con su código numérico. Es útil en ejercicios de programación, para detectar caracteres invisibles o para entender la codificación de texto.'],
 how=['Cada carácter se convierte en su <strong>punto de código Unicode</strong> (<code>codePointAt</code>). Para los primeros 128 caracteres (letras inglesas, números y signos básicos) coincide con el código ASCII.'],
 ex=[('A','65'),('a','97'),('0','48'),('espacio','32'),('ñ','241 (fuera del ASCII de 7 bits)'),('€','8364'),('😀','128512')],
 ex_head=('Carácter','Código'),
 tips=['La diferencia entre mayúscula y minúscula es siempre 32 en ASCII: A = 65, a = 97.','Si un texto copiado da problemas, busca códigos raros como 160 (espacio de no separación) o 8203 (espacio de ancho cero).','Para pasar los códigos a binario, usa el conversor de decimal a binario.'],
 faq=[('¿Qué diferencia hay entre ASCII y Unicode?','ASCII define 128 caracteres. Unicode incluye todos los alfabetos y emojis, y sus primeros 128 caracteres son los de ASCII.'),('¿La ñ es ASCII?','No. En Unicode es el 241; en el ASCII extendido depende de la página de códigos.')],
 rel=['decimal-binario','base64-codificador','inversor-texto'])

T['convertidor-timestamp'] = dict(
 kicker='Desarrollo · Fechas',
 desc='Convierte timestamps Unix (segundos o milisegundos) a fecha ISO y fechas a timestamp. Qué es el epoch y ejemplos.',
 h2='Convertir un timestamp Unix a fecha (y al revés)',
 intro=['Pega un timestamp Unix (como <code>1757980800</code>) y obtén la fecha en formato ISO, o escribe una fecha AAAA-MM-DD para obtener su timestamp en segundos y milisegundos.'],
 how=['Un timestamp Unix es el número de segundos desde el 1 de enero de 1970 a las 00:00 UTC (el <em>epoch</em>). JavaScript trabaja en milisegundos, así que la herramienta detecta el formato: hasta 10 cifras se interpretan como segundos y más de 10 como milisegundos.'],
 ex=[('0','1970-01-01T00:00:00.000Z'),('1757980800','2025-09-16T00:00:00.000Z'),('1757980800000','la misma fecha, en milisegundos'),('2026-01-01','1767222000 s (medianoche en hora peninsular española)'),('2147483647','2038-01-19T03:14:07Z (límite de 32 bits)')],
 tips=['La salida ISO termina en Z, que significa hora UTC. En España hay que sumar 1 hora en invierno y 2 en verano.','Al convertir una fecha sin hora se usa la medianoche de tu zona horaria.','Las bases de datos MySQL usan segundos; JavaScript y Java, milisegundos.'],
 faq=[('¿Qué es el problema del año 2038?','Los sistemas que guardan el timestamp en un entero de 32 bits con signo se desbordan el 19 de enero de 2038.'),('¿Tiene en cuenta los segundos intercalares?','No. El tiempo Unix los ignora por definición.')],
 rel=['convertidor-fecha','diferencia-fechas','reloj-mundial'])

T['generador-cron'] = dict(
 kicker='Desarrollo · Sistemas',
 desc='Escribe una expresión cron de 5 campos y obtén su explicación en español. Chuleta con los ejemplos más usados.',
 h2='Entender y crear expresiones cron',
 intro=['Escribe una expresión cron (por ejemplo <code>0 9 * * 1-5</code>) y la herramienta te explica en español cuándo se ejecuta. Es útil para crontab en Linux, tareas programadas de servidores y CI/CD.'],
 how=['Una expresión cron tiene 5 campos separados por espacios: <strong>minuto</strong> (0–59), <strong>hora</strong> (0–23), <strong>día del mes</strong> (1–31), <strong>mes</strong> (1–12) y <strong>día de la semana</strong> (0–6, con 0 = domingo).',
      'En cada campo, <code>*</code> significa «cualquiera», <code>1-5</code> un rango, <code>1,15</code> una lista y <code>*/10</code> «cada 10».'],
 ex=[('* * * * *','cada minuto'),('0 * * * *','cada hora, en el minuto 0'),('0 9 * * 1-5','a las 09:00 de lunes a viernes'),('*/15 * * * *','cada 15 minutos'),('30 2 1 * *','a las 02:30 el día 1 de cada mes'),('0 0 * * 0','cada domingo a medianoche')],
 ex_head=('Expresión','Significado'),
 tips=['El cron de Linux usa la zona horaria del servidor, que no tiene por qué ser la tuya.','Si indicas día del mes y día de la semana a la vez, cron ejecuta la tarea cuando se cumple cualquiera de los dos.','Algunas plataformas (Quartz, AWS) usan 6 o 7 campos con segundos o año. Esta herramienta usa el formato clásico de 5.'],
 faq=[('¿Cómo pruebo la línea en Linux?','Edita con <code>crontab -e</code>, añade la línea seguida del comando y revisa el registro del sistema.'),('¿Domingo es 0 o 7?','En la mayoría de implementaciones los dos valen.')],
 rel=['convertidor-timestamp','reloj-mundial','probador-regex'])

T['generador-uuid'] = dict(
 kicker='Desarrollo · Identificadores',
 desc='Genera UUID v4 aleatorios con el generador criptográfico del navegador. Formato, probabilidad de colisión y usos.',
 h2='Generar un UUID v4',
 intro=['Pulsa Ejecutar y obtén un identificador único universal (UUID) versión 4, como <code>3f2b8c1e-9a4d-4e7b-b1c2-5d6e7f8a9b0c</code>. Se usa como clave primaria, identificador de sesión o nombre de archivo único.'],
 how=['Se genera con <code>crypto.randomUUID()</code>, que usa el generador de números aleatorios criptográfico del navegador. Un UUID v4 tiene 122 bits aleatorios; el resto indican la versión (el 4 del tercer grupo) y la variante.'],
 ex=[('Formato','8-4-4-4-12 caracteres hexadecimales'),('Longitud','36 caracteres con guiones'),('Versión','el tercer grupo siempre empieza por 4'),('Combinaciones','2¹²² ≈ 5,3 × 10³⁶')],
 ex_head=('Característica','Valor'),
 tips=['La probabilidad de que dos UUID v4 coincidan es despreciable: tendrías que generar miles de millones por segundo durante décadas.','Como clave primaria en bases de datos grandes, los UUID v4 desordenan los índices. Valora UUID v7 si tu base de datos lo admite.','No uses un UUID como contraseña o token secreto sin más medidas: es único, pero no está pensado como credencial.'],
 faq=[('¿Qué diferencia hay entre UUID y GUID?','Ninguna práctica. GUID es el nombre que usa Microsoft.'),('¿Se puede repetir?','En teoría sí, pero en la práctica la probabilidad es despreciable.')],
 rel=['cadena-aleatoria','generador-password','hash-sha256'])

T['probador-regex'] = dict(
 kicker='Desarrollo · Expresiones regulares',
 desc='Prueba expresiones regulares JavaScript contra un texto y ve todas las coincidencias. Chuleta de sintaxis y ejemplos.',
 h2='Probar una expresión regular',
 intro=['Escribe el patrón, una línea con <code>---</code>, el texto de prueba y, opcionalmente, otra línea <code>---</code> con los flags (por defecto <code>g</code>). Verás todas las coincidencias encontradas.'],
 how=['Se usa el motor de expresiones regulares de JavaScript (<code>new RegExp(patrón, flags)</code>), el mismo que en el navegador y en Node.js.',
      'Flags útiles: <code>g</code> todas las coincidencias, <code>i</code> sin distinguir mayúsculas, <code>m</code> multilínea (^ y $ por línea) y <code>u</code> Unicode.'],
 ex=[('\\d+ sobre «Tengo 3 gatos y 12 peces»','3 / 12'),('\\b[A-Z]\\w+ sobre «Ana y Luis van a Madrid»','Ana / Luis / Madrid'),('[\\w.]+@\\w+\\.\\w+ sobre un texto con correos','cada dirección encontrada'),('^\\s*$ con flags gm','las líneas vacías')],
 ex_head=('Patrón y texto','Coincidencias'),
 tips=['Recuerda escapar los caracteres especiales: <code>. * + ? ( ) [ ] { } ^ $ | \\</code>. Para buscar un punto literal escribe <code>\\.</code>.','Sin el flag g solo verás la primera coincidencia.','Si el patrón no es válido, verás el mensaje de error del motor.'],
 faq=[('¿Es igual que las regex de Python o Java?','La sintaxis básica coincide; cambian detalles avanzados como los lookbehind o los grupos con nombre.'),('¿Qué significa \\b?','Límite de palabra: la posición entre una letra o número y un carácter que no lo es.')],
 rel=['generador-regex-basico','buscar-palabras','extractor-emails'],
 guides=[('regex-desde-cero','Guía: regex desde cero')])

T['generador-regex-basico'] = dict(
 kicker='Desarrollo · Expresiones regulares',
 desc='Obtén expresiones regulares listas para validar email, teléfono, DNI, código postal, URL, fecha, IPv4 y más.',
 h2='Expresiones regulares listas para usar',
 intro=['Escribe el tipo de dato que quieres validar (email, telefono, dni, cp, url, fecha, ipv4, hex, numero o palabra) y obtén un patrón listo para copiar en tu formulario o tu código.'],
 how=['Cada patrón empieza por <code>^</code> y termina por <code>$</code> para validar el valor completo y no solo una parte. Son patrones prácticos: cubren los casos habituales, pero no todas las variantes posibles de cada estándar.'],
 ex=[('email','^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$'),('dni','^[0-9]{8}[A-Za-z]$'),('cp','^(0[1-9]|[1-4][0-9]|5[0-2])[0-9]{3}$'),('fecha','^\\d{4}-\\d{2}-\\d{2}$'),('ipv4','cada octeto de 0 a 255')],
 ex_head=('Tipo','Patrón'),
 tips=['El patrón de DNI comprueba el formato, no que la letra de control sea correcta. Para eso hay que calcular el resto entre 23.','Valida siempre también en el servidor: un patrón en el navegador se puede saltar.','Prueba el patrón con casos válidos e inválidos en el probador regex antes de usarlo.'],
 faq=[('¿Sirve en HTML?','Sí: pega el patrón (sin ^ y $, que se añaden solos) en el atributo pattern de un input.'),('¿Valida que el email exista?','No. Solo comprueba que tenga formato de email.')],
 rel=['probador-regex','extractor-emails','validador-json'],
 guides=[('regex-desde-cero','Guía: regex desde cero')])
