T = {}

T['contador-caracteres'] = dict(
 kicker='Texto · Análisis',
 desc='Cuenta palabras, caracteres con y sin espacios y frases de un texto. Límites de caracteres de redes sociales, SEO y trabajos.',
 h2='Contar palabras, caracteres y frases',
 intro=['Pega un texto y obtén al instante el número de palabras, caracteres con espacios, caracteres sin espacios y frases. Es útil para trabajos con límite de extensión, descripciones SEO o publicaciones con máximo de caracteres.'],
 how=['Las <strong>palabras</strong> se cuentan como bloques separados por espacios o saltos de línea. Los <strong>caracteres</strong> incluyen letras, números, signos y espacios. Los emojis cuentan como un carácter.',
      'Las <strong>frases</strong> se cuentan por los signos de cierre (punto, exclamación o interrogación) seguidos de un espacio o del final del texto. Abreviaturas como «Sr.» o «etc.» pueden sumar una frase de más.'],
 ex=[('«Hola mundo.»','2 palabras · 11 caracteres · 10 sin espacios · 1 frase'),('Un párrafo de 120 palabras','unos 700–750 caracteres en español'),('Título SEO','recomendable: 50–60 caracteres'),('Meta description','recomendable: 120–155 caracteres')],
 ex_head=('Texto','Resultado'),
 tips=['Límites habituales: X (Twitter) 280 caracteres, una meta description unos 155 y un SMS 160 (70 si lleva emojis o acentos especiales).','Si un trabajo pide «máximo 2.000 palabras», no suele contar la bibliografía. Pega solo el cuerpo del texto.','Los guiones unen palabras: «sur-este» cuenta como una sola.'],
 faq=[('¿Cuenta igual que Word?','Casi siempre coincide en palabras. Puede haber pequeñas diferencias con guiones, números o símbolos sueltos.'),('¿Se envía mi texto a algún servidor?','No. El conteo se hace en tu navegador.')],
 rel=['contador-lineas','tiempo-lectura','contador-palabras-clave'])

T['contador-lineas'] = dict(
 kicker='Texto · Análisis',
 desc='Cuenta las líneas, palabras y caracteres de un texto o de un listado. Útil para listas, código, CSV y logs.',
 h2='Contar las líneas de un texto',
 intro=['Pega una lista, un fragmento de código, un CSV o un log y sabrás cuántas líneas tiene, además de las palabras y caracteres totales.'],
 how=['Cada salto de línea inicia una línea nueva, incluidas las líneas vacías. Si el texto termina con un salto de línea, esa última línea vacía también cuenta.',
      'Las palabras se cuentan como bloques de caracteres sin espacios, y los caracteres incluyen espacios y saltos de línea.'],
 ex=[('Una lista de 25 correos (uno por línea)','25 líneas'),('Un CSV con cabecera y 100 filas','101 líneas'),('Un poema de 3 estrofas de 4 versos con línea en blanco entre estrofas','14 líneas'),('Texto vacío','0 líneas')],
 ex_head=('Contenido','Líneas'),
 tips=['Para saber cuántos elementos únicos tiene una lista, pásala antes por «Eliminar duplicados».','En un CSV, resta 1 a las líneas para obtener el número de registros sin la cabecera.','Si te sale una línea de más, revisa si hay un salto de línea al final.'],
 faq=[('¿Cuenta las líneas en blanco?','Sí. Si quieres quitarlas, usa antes el limpiador de texto.'),('¿Hay límite de tamaño?','No hay un límite fijo, pero textos de varios megas pueden ir más lentos según el dispositivo.')],
 rel=['contador-caracteres','eliminar-duplicados','ordenador-lineas'])

T['contador-palabras-clave'] = dict(
 kicker='Texto · SEO',
 desc='Analiza la densidad de palabras de un texto: las 20 palabras más repetidas con su frecuencia y porcentaje.',
 h2='Analizar la densidad de palabras de un texto',
 intro=['Descubre qué palabras se repiten más en un artículo, una redacción o una ficha de producto. La herramienta muestra las 20 más frecuentes con su número de apariciones y el porcentaje sobre el total.'],
 how=['El texto se pasa a minúsculas y se separa en palabras de 3 o más letras o cifras. Así se descartan la mayoría de artículos y preposiciones cortas («el», «de», «y»).',
      '<code>densidad = apariciones / total de palabras × 100</code>. Si «herramienta» aparece 12 veces en un texto de 600 palabras, su densidad es del 2 %.'],
 ex=[('Artículo de 600 palabras','herramienta: 12 (2,0 %)'),('Redacción escolar','detecta repeticiones como «entonces» o «muy»'),('Ficha de producto','comprueba que aparece la palabra principal')],
 ex_head=('Texto','Uso'),
 tips=['No busques un porcentaje «ideal»: Google penaliza el texto forzado. Úsalo para detectar repeticiones excesivas.','Palabras como «para», «como» o «más» aparecerán arriba. Es normal: son de uso muy frecuente en español.','Si una palabra clave casi no aparece, quizá el texto no trate el tema con claridad.'],
 faq=[('¿Distingue mayúsculas?','No. «Web» y «web» cuentan como la misma palabra.'),('¿Tiene en cuenta los acentos?','Sí: «diseño» y «diseno» serían palabras distintas.')],
 rel=['contador-caracteres','buscar-palabras','meta-tags'])

T['tiempo-lectura'] = dict(
 kicker='Texto · Análisis',
 desc='Estima cuánto se tarda en leer un texto a 200 palabras por minuto. Útil para blogs, presentaciones y exámenes orales.',
 h2='Calcular el tiempo de lectura de un texto',
 intro=['Pega un artículo, un discurso o unos apuntes y obtén una estimación del tiempo de lectura. Es la cifra de «5 min de lectura» que muestran muchos blogs.'],
 how=['Se cuentan las palabras y se dividen entre 200 palabras por minuto, una velocidad media de lectura silenciosa en español con un texto informativo.',
      'Para leer <strong>en voz alta</strong> (una exposición o un discurso) la velocidad baja a unas 130–150 palabras por minuto. Multiplica el resultado por 1,4 aproximadamente.'],
 ex=[('500 palabras','2,5 minutos'),('1.200 palabras','6 minutos'),('3.000 palabras','15 minutos'),('Exposición oral de 5 min','unas 650–750 palabras')],
 ex_head=('Texto','Tiempo'),
 tips=['Los textos técnicos o con fórmulas se leen más despacio. Considera el resultado como un mínimo.','Para preparar una exposición, ensaya con cronómetro: el tiempo real incluye pausas.','Combínalo con el contador de caracteres si además tienes un límite de extensión.'],
 faq=[('¿Por qué 200 palabras por minuto?','Es una media prudente. Un lector rápido puede superar las 300, pero 200 es un valor realista para la mayoría.'),('¿Cuenta las imágenes?','No. Solo analiza el texto.')],
 rel=['contador-caracteres','cronometro','calculadora-tiempo-estudio'])

T['convertidor-mayusculas'] = dict(
 kicker='Texto · Formato',
 desc='Convierte un texto a MAYÚSCULAS, minúsculas, Tipo Título y Tipo oración de una vez. Útil para corregir textos escritos con Bloq Mayús.',
 h2='Cambiar un texto a mayúsculas o minúsculas',
 intro=['Pega un texto y obtén a la vez cuatro versiones: todo en mayúsculas, todo en minúsculas, cada palabra con mayúscula inicial y formato de oración. Copia la que necesites.'],
 how=['<strong>MAYÚSCULAS</strong> y <strong>minúsculas</strong> transforman cada letra, incluidas las acentuadas y la ñ. <strong>Tipo Título</strong> pone en mayúscula la primera letra de cada palabra. <strong>Tipo oración</strong> deja en mayúscula solo la primera letra tras un punto, una exclamación o una interrogación.',
      'Es la forma más rápida de arreglar un párrafo escrito sin querer con Bloq Mayús activado.'],
 ex=[('hola MUNDO','HOLA MUNDO · hola mundo · Hola Mundo · Hola mundo'),('eSTO ES UN ERROR. otra frase.','Tipo oración: Esto es un error. Otra frase.'),('gestión de redes','Tipo Título: Gestión De Redes')],
 tips=['En español, las normas de la RAE no ponen mayúscula en todas las palabras de un título: solo en la primera y en los nombres propios. Revisa el «Tipo Título» antes de usarlo.','El «Tipo oración» pasa a minúscula los nombres propios: corrígelos a mano.','Las siglas (DNI, ONU) quedan en minúscula en las versiones minúscula y oración.'],
 faq=[('¿Funciona con tildes y ñ?','Sí. La conversión respeta los caracteres del español.'),('¿Cambia la puntuación?','No. Solo cambia letras; los signos y espacios se mantienen.')],
 rel=['limpiador-texto','slug-generator','inversor-texto'])

T['limpiador-texto'] = dict(
 kicker='Texto · Formato',
 desc='Limpia texto copiado de PDF o webs: elimina espacios dobles, tabulaciones y líneas vacías sobrantes. Opción para unir líneas.',
 h2='Limpiar espacios y líneas vacías de un texto',
 intro=['Cuando copias texto de un PDF, un correo o una web suelen colarse espacios dobles, tabulaciones y líneas en blanco. Esta herramienta deja el texto limpio en un clic.'],
 how=['Sustituye cualquier grupo de espacios o tabulaciones por un único espacio, elimina las líneas vacías repetidas y quita los espacios del principio y del final.',
      'Si además quieres <strong>unir todas las líneas en un solo párrafo</strong> (muy útil con texto copiado de PDF, que corta cada línea), escribe <code>---unir</code> en la primera línea y el texto debajo.'],
 ex=[('«Hola␣␣␣␣mundo»','«Hola mundo»'),('Párrafos con 3 líneas en blanco entre ellos','párrafos separados por un único salto'),('«---unir» + texto de PDF cortado en 5 líneas','un solo párrafo continuo'),('Tabulaciones de una tabla copiada','espacios simples')],
 tips=['Para borrar líneas repetidas, usa «Eliminar duplicados».','Revisa las palabras partidas con guion al final de línea en textos de PDF: «informá- tica» debe quedar «informática».','Si vas a pegar el texto en Word, límpialo primero para evitar formatos raros.'],
 faq=[('¿Elimina los saltos de línea?','Por defecto quita solo las líneas vacías sobrantes. Con «---unir» en la primera línea une todo en un párrafo.'),('¿Cambia las palabras?','No. Solo modifica espacios y saltos de línea.')],
 rel=['eliminar-duplicados','convertidor-mayusculas','contador-caracteres'])

T['eliminar-duplicados'] = dict(
 kicker='Texto · Listas',
 desc='Elimina líneas duplicadas de una lista y conserva el orden original. Ideal para listas de correos, palabras clave o URLs.',
 h2='Eliminar líneas duplicadas de una lista',
 intro=['Pega una lista con un elemento por línea y obtén la misma lista sin repeticiones. Se mantiene el orden y se conserva la primera aparición de cada elemento.'],
 how=['Cada línea se compara de forma exacta con las anteriores. Si ya ha aparecido, se descarta. La comparación distingue mayúsculas y espacios: «Madrid» y «madrid » son líneas distintas.'],
 ex=[('manzana / pera / manzana / uva','manzana / pera / uva'),('Lista de 500 correos con 60 repetidos','440 correos únicos'),('URL / URL / URL/','URL / URL/ (la barra final cuenta)')],
 ex_head=('Lista (una por línea)','Resultado'),
 tips=['Si quieres que «Madrid» y «madrid» cuenten como iguales, pasa antes la lista a minúsculas con el conversor de mayúsculas.','Para quitar espacios sobrantes al principio o al final de cada línea, usa el ordenador de líneas, que además ordena.','Compara cuántas líneas tienes antes y después con el contador de líneas.'],
 faq=[('¿Cambia el orden?','No. La lista resultante mantiene el orden original.'),('¿Elimina líneas vacías?','Solo las repetidas: se conserva una línea vacía si la había.')],
 rel=['ordenador-lineas','contador-lineas','extractor-emails'])

T['ordenador-lineas'] = dict(
 kicker='Texto · Listas',
 desc='Ordena alfabéticamente las líneas de un texto respetando acentos y ñ, y elimina vacías y duplicadas.',
 h2='Ordenar líneas alfabéticamente',
 intro=['Pega una lista desordenada (nombres, palabras, referencias) y obtenla ordenada de la A a la Z. De paso se eliminan las líneas vacías, los espacios sobrantes y los duplicados.'],
 how=['La ordenación usa las reglas del idioma del navegador, así que trata bien tildes y eñes: «árbol» va junto a «arco» y «ñu» después de «nube».',
      'Los números se ordenan como texto: «10» va antes que «2» porque se compara carácter a carácter.'],
 ex=[('pera / Ánfora / manzana / ñame','Ánfora / manzana / ñame / pera'),('Zaragoza / Ávila / Bilbao / Ávila','Ávila / Bilbao / Zaragoza'),('10 / 2 / 1','1 / 10 / 2')],
 ex_head=('Lista','Ordenada'),
 tips=['Para ordenar números por su valor, rellénalos con ceros a la izquierda (01, 02, 10).','Útil para ordenar una bibliografía por apellido si cada referencia empieza por él.','Si necesitas conservar los duplicados, usa otra herramienta: esta los elimina.'],
 faq=[('¿Distingue mayúsculas?','Las ordena juntas según el alfabeto, sin separar mayúsculas y minúsculas.'),('¿Puedo ordenar de la Z a la A?','Ordena de la A a la Z. Para invertir el orden, puedes ordenar y después leer la lista de abajo arriba.')],
 rel=['eliminar-duplicados','contador-lineas','limpiador-texto'])

T['comparador-textos'] = dict(
 kicker='Texto · Análisis',
 desc='Compara dos textos línea a línea y muestra qué líneas están solo en el primero, solo en el segundo y en ambos.',
 h2='Comparar dos textos o listas',
 intro=['Pega el primer texto, una línea con <code>---</code> y el segundo texto. La herramienta te dice qué líneas faltan o sobran en cada versión. Es ideal para comparar listas, versiones de un documento o ficheros de configuración.'],
 how=['Cada línea del texto A se busca en el texto B y al revés. El resultado muestra el número de coincidencias y lista las líneas exclusivas de cada lado.',
      'La comparación es exacta: un espacio de más o una mayúscula hacen que dos líneas cuenten como distintas.'],
 ex=[('A: lunes / martes / miércoles — B: lunes / miércoles / jueves','Solo en A: martes · Solo en B: jueves · Coinciden: 2'),('Dos listas de alumnos','quién falta en cada grupo'),('Dos versiones de un .env','qué variables han cambiado')],
 ex_head=('Entrada','Resultado'),
 tips=['La separación entre los dos textos debe ser una línea que contenga solo <code>---</code>.','Limpia los espacios antes de comparar si los textos vienen de fuentes distintas.','Para documentos largos con cambios dentro de las frases, un control de cambios de un procesador de texto será más preciso.'],
 faq=[('¿Compara palabra a palabra?','No, compara líneas completas. Es lo más útil para listas y configuraciones.'),('¿Importa el orden de las líneas?','No. Una línea cuenta como coincidente aunque esté en otra posición.')],
 rel=['eliminar-duplicados','ordenador-lineas','limpiador-texto'])

T['buscar-palabras'] = dict(
 kicker='Texto · Análisis',
 desc='Busca una palabra o frase dentro de un texto y cuenta cuántas veces aparece, sin distinguir mayúsculas.',
 h2='Buscar y contar una palabra en un texto',
 intro=['Escribe en la primera línea la palabra o expresión que buscas, una línea con <code>---</code> y debajo el texto. La herramienta indica cuántas veces aparece.'],
 how=['La búsqueda no distingue mayúsculas de minúsculas y trata el término como texto literal, así que los signos como el punto o el paréntesis no tienen significado especial.',
      'Busca coincidencias parciales: «red» también se encuentra dentro de «redes» o «directorio». Para buscar solo palabras completas, usa el probador de expresiones regulares con <code>\\bred\\b</code>.'],
 ex=[('«datos» en un artículo de 800 palabras','Coincidencias: 9'),('«IP» en apuntes de redes','cuenta también «IPv4» e «IPs»'),('«(nota)» en un texto','busca literalmente los paréntesis')],
 ex_head=('Búsqueda','Resultado'),
 tips=['Úsalo para comprobar si has repetido demasiado una palabra en una redacción.','Para ver todas las palabras repetidas a la vez, usa el analizador de densidad de palabras.','Si buscas variantes (red, redes), busca la raíz común.'],
 faq=[('¿Distingue tildes?','Sí: «version» no encontrará «versión».'),('¿Se puede buscar una frase entera?','Sí. Escribe la frase completa en la primera línea.')],
 rel=['contador-palabras-clave','probador-regex','contador-caracteres'])

T['extractor-emails'] = dict(
 kicker='Texto · Datos',
 desc='Extrae todas las direcciones de correo de un texto y elimina los duplicados. Útil para limpiar listados y exportaciones.',
 h2='Extraer direcciones de correo de un texto',
 intro=['Pega un texto mezclado (una exportación, un hilo de correo o una tabla copiada) y obtén solo las direcciones de email, una por línea y sin repeticiones.'],
 how=['Busca patrones del tipo <code>usuario@dominio.ext</code>: caracteres válidos antes de la arroba, un dominio y una extensión de al menos dos letras. Después elimina los duplicados exactos.'],
 ex=[('«Escribe a ana@ejemplo.com o a soporte@empresa.es»','ana@ejemplo.com / soporte@empresa.es'),('Una lista con el mismo correo tres veces','aparece una sola vez'),('«correo: luis(at)web.com»','no se detecta (no tiene arroba)')],
 tips=['Respeta la normativa de protección de datos: no uses correos extraídos para enviar comunicaciones sin consentimiento.','El extractor no comprueba si el correo existe, solo que tenga un formato válido.','Si la misma dirección aparece con mayúsculas distintas, puede salir dos veces. Pásala a minúsculas antes.'],
 faq=[('¿Se envían los correos a algún sitio?','No. La extracción se hace en tu navegador.'),('¿Detecta correos ocultos con [at]?','No. Solo detecta direcciones con el formato estándar.')],
 rel=['eliminar-duplicados','probador-regex','limpiador-texto'])

T['inversor-texto'] = dict(
 kicker='Texto · Formato',
 desc='Invierte un texto carácter a carácter. Útil para comprobar palíndromos, juegos de palabras y ejercicios de programación.',
 h2='Invertir un texto',
 intro=['Escribe un texto y obtenlo escrito al revés, desde la última letra hasta la primera. Sirve para comprobar palíndromos, hacer juegos o verificar ejercicios de programación de manipulación de cadenas.'],
 how=['El texto se divide en caracteres Unicode y se recorre en orden inverso, de modo que las tildes y la ñ no se rompen.',
      'Un <strong>palíndromo</strong> es una frase que se lee igual al revés si se ignoran espacios, tildes y mayúsculas, como «Dábale arroz a la zorra el abad».'],
 ex=[('hola','aloh'),('AppQuickUtils','slitUkciuQppA'),('reconocer','reconocer (palíndromo)'),('Anita lava la tina','anit al aval atinA')],
 tips=['Para comprobar un palíndromo, pasa antes el texto a minúsculas y quita los espacios.','Algunos emojis compuestos (familias, banderas) pueden separarse al invertir.','En programación, invertir una cadena es un ejercicio clásico: compara tu resultado con este.'],
 faq=[('¿Invierte palabras o letras?','Letras. «Hola mundo» se convierte en «odnum aloH».'),('¿Respeta los saltos de línea?','Sí, pero también se invierte el orden de las líneas.')],
 rel=['convertidor-mayusculas','ascii-texto','contador-caracteres'])

T['slug-generator'] = dict(
 kicker='Texto · Web',
 desc='Convierte un título en un slug para URLs: sin tildes, en minúsculas y con guiones. Ejemplos y buenas prácticas SEO.',
 h2='Crear un slug para una URL',
 intro=['Un <em>slug</em> es la parte legible de una URL, como <code>como-calcular-el-iva</code>. Escribe un título y la herramienta genera un slug limpio y listo para usar en WordPress, en un blog o en tu propio código.'],
 how=['El proceso es: quitar tildes y diacríticos (á → a, ñ → n), pasar a minúsculas, sustituir cualquier carácter que no sea letra o número por un guion y eliminar los guiones del principio y del final.'],
 ex=[('¿Cómo calcular el IVA en 2026?','como-calcular-el-iva-en-2026'),('Guía de Redes: Subnetting IPv4','guia-de-redes-subnetting-ipv4'),('Año nuevo, vida nueva','ano-nuevo-vida-nueva'),('  C# vs. Java  ','c-vs-java')],
 ex_head=('Título','Slug'),
 tips=['La ñ se convierte en n, lo que puede cambiar el sentido («año» → «ano»). Revisa el slug o reformúlalo («nuevo-curso»).','Un buen slug es corto y descriptivo: quita palabras vacías si queda demasiado largo.','No cambies el slug de una página ya publicada sin crear una redirección, o perderás posicionamiento.'],
 faq=[('¿Por qué guiones y no guiones bajos?','Google interpreta el guion como separador de palabras; el guion bajo, no siempre.'),('¿Pueden ir mayúsculas en una URL?','Pueden, pero es mejor evitarlas: algunas webs distinguen mayúsculas en la ruta y se crean URLs duplicadas.')],
 rel=['meta-tags','codificador-url','convertidor-mayusculas'])

T['lorem-ipsum'] = dict(
 kicker='Texto · Diseño',
 desc='Genera párrafos de texto de relleno Lorem Ipsum para maquetas, plantillas y prototipos. Origen del texto y consejos.',
 h2='Generar texto de relleno Lorem Ipsum',
 intro=['Indica cuántos párrafos necesitas y obtén texto de relleno para maquetas, plantillas de Word, prototipos web o pruebas de tipografía.'],
 how=['La herramienta combina frases del texto clásico Lorem Ipsum para formar párrafos de longitud variable, de modo que la maqueta no parezca repetida.',
      'El Lorem Ipsum procede de un texto de Cicerón del año 45 a. C. (<em>De finibus bonorum et malorum</em>), deformado para que no se lea. Así el diseño se juzga por su forma y no por su contenido.'],
 ex=[('1','un párrafo de 4 a 6 frases'),('3','tres párrafos (valor por defecto)'),('10','diez párrafos, el máximo')],
 ex_head=('Párrafos','Resultado'),
 tips=['Sustituye el texto de relleno antes de publicar: Google considera de poco valor las páginas con Lorem Ipsum.','Para probar cómo queda un texto real en español (más largo por las tildes y las palabras), usa un párrafo de verdad cuando la maqueta esté avanzada.','Combínalo con el generador de imágenes de muestra para completar un prototipo.'],
 faq=[('¿Tiene algún significado?','Está basado en latín real, pero las palabras están cortadas y cambiadas, así que no tiene sentido completo.'),('¿Puedo usarlo libremente?','Sí. Es un texto de dominio público usado en imprenta desde el siglo XVI.')],
 rel=['generador-placeholder','generador-tabla','contador-caracteres'])

T['audio-a-texto'] = dict(
 kicker='Texto · Voz',
 desc='Transcribe tu voz a texto con el reconocimiento de voz del navegador. Requisitos, idiomas, privacidad y consejos para una buena transcripción.',
 h2='Pasar audio de voz a texto en el navegador',
 intro=['Dicta con el micrófono y el texto aparece en pantalla. Es útil para tomar notas rápidas, dictar un correo o transcribir una idea sin teclear.'],
 how=['Usa la <strong>Web Speech API</strong> del navegador. En Chrome y Edge el audio se envía al servicio de reconocimiento del propio navegador (Google o Microsoft), que devuelve el texto. AppQuickUtils no recibe ni guarda tu audio.',
      'El navegador pedirá permiso para usar el micrófono la primera vez. Puedes revocarlo cuando quieras desde el candado de la barra de direcciones.'],
 ex=[('Dictado en español de 1 minuto','unas 130–150 palabras transcritas'),('«punto y aparte»','depende del navegador: algunos lo escriben literalmente'),('Navegador sin soporte (Firefox)','aviso de que no está disponible')],
 ex_head=('Situación','Qué ocurre'),
 tips=['Funciona mejor en Chrome o Edge de escritorio y Android. Safari y Firefox tienen un soporte limitado.','Habla a un ritmo normal, cerca del micrófono y sin ruido de fondo.','Revisa siempre los nombres propios, las siglas y la puntuación: es donde más fallos hay.'],
 faq=[('¿Puedo subir un archivo de audio?','No. Esta herramienta transcribe lo que capta el micrófono en directo.'),('¿Es privado?','El audio lo procesa el servicio de voz de tu navegador. No lo uses para información confidencial.')],
 rel=['contador-caracteres','limpiador-texto','texto-a-pdf'],
 guides=[('audio-a-texto-en-el-navegador','Guía: audio a texto en el navegador')])
