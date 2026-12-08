# Ampliación del contenido de las herramientas de texto.
A = {}

A['contador-caracteres'] = dict(
 u=['Ajustar un texto al límite de una red social: 280 caracteres en X o 2.200 en una descripción de Instagram.',
    'Comprobar la extensión de un trabajo, una redacción o una respuesta con límite de palabras.',
    'Escribir títulos y meta descripciones con el largo recomendado para buscadores.'],
 p=('¿Cumple esta frase el límite de 50 caracteres? «Las herramientas online ahorran tiempo cada día.»',
    ['Pega la frase en la herramienta.',
     'Mira el recuento con espacios: 48 caracteres. Sin espacios son 42.',
     'Cumple el límite: los límites de redes y formularios suelen contar los espacios.']),
 l=['Los emojis y algunos símbolos pueden contar como dos caracteres en ciertas plataformas, porque internamente ocupan dos unidades de código. El recuento puede no coincidir exactamente con el de la red social.',
    'El número de palabras es aproximado en textos con guiones, cifras o abreviaturas: cada herramienta decide de forma distinta si «e-mail» es una palabra o dos.'],
 f=[('¿Cuántos caracteres tiene un SMS?', '160 caracteres con el alfabeto básico. Si incluyes emojis u otros caracteres especiales, el límite baja a 70.'),
    ('¿Cuántas palabras caben en una página?', 'Unas 250–300 en un documento a doble espacio, y unas 500 a espacio sencillo con letra de 12 puntos.')])

A['contador-lineas'] = dict(
 u=['Contar los elementos de una lista copiada de una hoja de cálculo o de un documento.',
    'Saber cuántas líneas tiene un archivo de código, un CSV o un registro.',
    'Comprobar que dos listas tienen el mismo número de elementos antes de compararlas.'],
 p=('Tienes una lista de alumnos copiada de una hoja de cálculo y quieres saber cuántos son.',
    ['Pega la lista en la herramienta, un nombre por línea.',
     'La herramienta muestra el número de líneas, de palabras y de caracteres.',
     'Si hay líneas en blanco, también cuentan como líneas: bórralas antes o réstalas para saber el número real de alumnos.']),
 l=['Una línea larga que se ve partida en pantalla sigue siendo una sola línea: el ajuste visual no crea saltos de línea reales.',
    'Los archivos de Windows y de Linux marcan el final de línea de forma distinta (CRLF y LF), pero el recuento es el mismo.'],
 f=[('¿Cuenta las líneas vacías?', 'Sí: cuenta todas las líneas, también las vacías. Si quieres quitarlas antes, usa el limpiador de texto.'),
    ('¿Sirve para contar filas de un CSV?', 'Sí, pero recuerda que la primera línea suele ser la cabecera y que un campo entre comillas puede contener saltos de línea.')])

A['contador-palabras-clave'] = dict(
 u=['Detectar palabras que repites demasiado en una redacción o un artículo.',
    'Revisar de qué trata realmente un texto según sus términos más frecuentes.',
    'Comprobar que un texto web menciona los términos principales de su tema.'],
 p=('Revisar un párrafo de 120 palabras donde «herramienta» aparece 6 veces.',
    ['Pega el texto y mira la lista de palabras ordenada por frecuencia.',
     'Calcula la densidad: 6 ÷ 120 × 100 = 5 %.',
     'Un 5 % es mucho para una palabra de contenido: cambia algunas por sinónimos («utilidad», «aplicación») o reformula frases.']),
 l=['Google no usa una «densidad ideal» de palabras clave. Repetir un término a propósito empeora el texto y puede considerarse spam. Úsala para mejorar la redacción, no para rellenar.',
    'La herramienta ignora las palabras de menos de tres letras y muestra las 20 más frecuentes. Aun así, palabras como «los» o «que» pueden aparecer arriba: fíjate en los sustantivos y verbos.'],
 f=[('¿Qué densidad de palabra clave es buena?', 'No hay una cifra correcta. Escribe con naturalidad y asegúrate de que el tema principal aparece en el título y en el primer párrafo.'),
    ('¿Distingue mayúsculas y tildes?', 'Agrupa mayúsculas y minúsculas, pero «está» y «esta» son palabras distintas.')])

A['tiempo-lectura'] = dict(
 u=['Indicar el tiempo de lectura en un artículo de blog o un boletín.',
    'Calcular cuánto durará la lectura en voz alta de un discurso o una exposición.',
    'Planificar el tiempo de estudio de unos apuntes.'],
 p=('¿Cuánto se tarda en leer un artículo de 1.500 palabras?',
    ['Pega el texto: la herramienta cuenta las palabras.',
     'Usa una velocidad de 200 palabras por minuto, una estimación prudente para lectura en silencio: 1.500 ÷ 200 = 7,5 minutos.',
     'En voz alta, a unas 130–150 palabras por minuto, serían unos 10–11 minutos.']),
 l=['La velocidad depende mucho del lector y del texto: un texto técnico, con fórmulas o en otro idioma se lee bastante más despacio.',
    'Para estudiar, la lectura comprensiva con subrayado puede ir a la mitad de velocidad o menos.'],
 f=[('¿Cuántas palabras por minuto lee una persona?', 'Un estudio de 2019 que revisó cerca de 200 investigaciones estimó una media de unas 238 palabras por minuto en lectura silenciosa en inglés.'),
    ('¿Cuánto dura un discurso de 5 minutos?', 'Unas 650–750 palabras habladas.')])

A['convertidor-mayusculas'] = dict(
 u=['Corregir un texto escrito por error con el bloqueo de mayúsculas activado.',
    'Poner títulos en formato de oración o pasar nombres a mayúsculas para un formulario.',
    'Normalizar listas de datos antes de compararlas o eliminar duplicados.'],
 p=('Convertir «EL INFORME FINAL ESTÁ LISTO», escrito con el bloqueo de mayúsculas activado.',
    ['Pega el texto y pulsa el botón.',
     'La herramienta muestra a la vez cuatro versiones: MAYÚSCULAS, minúsculas, Tipo Título y Tipo oración.',
     'Copia la de tipo oración, «El informe final está listo», y revisa los nombres propios: la herramienta no sabe que «madrid» va en mayúscula.']),
 l=['En español, las mayúsculas llevan tilde cuando corresponde («ÁRBOL»). Si el texto original no las tenía, la conversión no las añade.',
    'El formato «Título» (cada palabra en mayúscula) es habitual en inglés, pero en español la norma de la RAE es escribir en mayúscula solo la primera palabra y los nombres propios.'],
 f=[('¿Las mayúsculas llevan tilde?', 'Sí. Según la RAE, la tilde es obligatoria también en mayúsculas.'),
    ('¿Qué es el «camelCase»?', 'Una forma de escribir nombres en programación juntando palabras y poniendo en mayúscula la inicial de cada una salvo la primera: «nombreCompleto».')])

A['limpiador-texto'] = dict(
 u=['Quitar espacios dobles y líneas vacías de un texto copiado de un PDF, una web o un correo.',
    'Dejar limpio un texto antes de pegarlo en un documento, una web o un formulario.',
    'Preparar listas de datos para importarlas en una hoja de cálculo.'],
 p=('Limpiar una lista copiada con espacios repetidos y líneas en blanco entre los elementos.',
    ['Pega el texto en la herramienta y pulsa el botón.',
     'La herramienta convierte los espacios repetidos en uno solo y elimina las líneas vacías.',
     'Resultado: «hola   mundo» queda como «hola mundo», y la lista queda con un elemento por línea, sin huecos.']),
 l=['La herramienta no une las líneas: si un texto copiado de un PDF tiene saltos de línea en mitad de las frases, se mantienen. Tendrás que unirlas en tu editor de texto.',
    'Tampoco corrige palabras cortadas con guion al final de línea («informa- ción»): revísalas a mano.'],
 f=[('¿Por qué los PDF tienen saltos de línea raros?', 'Porque el PDF guarda el texto tal como está colocado en la página, línea a línea, y no como párrafos.'),
    ('¿Se envía mi texto a algún servidor?', 'No: la limpieza se hace en tu navegador.')])

A['eliminar-duplicados'] = dict(
 u=['Limpiar una lista de correos, nombres o productos con entradas repetidas.',
    'Unir dos listas y quedarte solo con los elementos únicos.',
    'Preparar datos antes de importarlos en una hoja de cálculo o una base de datos.'],
 p=('Lista: «Ana», «Luis», «ana», «Ana».',
    ['Pega la lista, un elemento por línea, y pulsa el botón.',
     'La herramienta elimina las líneas exactamente iguales: la segunda «Ana» desaparece.',
     'Resultado: «Ana», «Luis», «ana». «ana» se mantiene porque se diferencia en la mayúscula.']),
 l=['La comparación es exacta: «Ana» y «ana», o «Luis» y «Luis » (con un espacio al final), cuentan como distintas. Si quieres que se consideren iguales, pasa antes la lista a minúsculas con el convertidor de mayúsculas y limpia los espacios con el limpiador de texto.',
    'Se conserva la primera aparición de cada línea y el orden original. Variantes como «José» y «Jose» no se detectan como duplicadas.'],
 f=[('¿Puedo eliminar duplicados en Excel?', 'Sí, con la función «Quitar duplicados» de la pestaña Datos. Esta herramienta es más rápida para listas que tienes copiadas.'),
    ('¿Cuántas líneas admite?', 'Miles sin problema: el límite lo pone la memoria de tu navegador.')])

A['ordenador-lineas'] = dict(
 u=['Ordenar alfabéticamente una lista de alumnos, productos o palabras.',
    'Ordenar una bibliografía o un glosario.',
    'Preparar listas para compararlas con otras.'],
 p=('Ordenar: «zapato», «Árbol», «ñandú», «nube», «avión», «nube».',
    ['Pega la lista y pulsa el botón.',
     'La herramienta quita los espacios de los extremos, elimina las líneas vacías y las repetidas, y ordena con las reglas del idioma de tu navegador.',
     'Resultado: «Árbol», «avión», «nube», «ñandú», «zapato»: la «á» se ordena como «a», la «ñ» va después de la «n» y la «nube» repetida aparece una sola vez.']),
 l=['Los números se ordenan como texto: «10» va antes que «9», porque se compara carácter a carácter. Si necesitas orden numérico, escribe los números con el mismo número de cifras (09, 10).',
    'Además de ordenar, la herramienta elimina los duplicados y las líneas vacías. Si necesitas conservar las repeticiones, ten en cuenta que desaparecerán.'],
 f=[('¿La «ch» y la «ll» van aparte?', 'No. Desde 1994, la RAE las ordena dentro de la «c» y de la «l», como dos letras.'),
    ('¿Puedo ordenar de la Z a la A?', 'La herramienta ordena de la A a la Z. Para el orden inverso, pega el resultado en el inversor de texto línea a línea o en una hoja de cálculo.')])

A['comparador-textos'] = dict(
 u=['Ver qué ha cambiado entre dos versiones de un trabajo, un contrato o un documento.',
    'Comparar dos listas para saber qué elementos están en una y no en la otra.',
    'Revisar cambios en fragmentos de código o en archivos de configuración.'],
 p=('Comparar dos listas de asistentes: la de inscritos y la de los que vinieron.',
    ['Escribe la primera lista, una línea con tres guiones (---) y debajo la segunda lista.',
     'La herramienta cuenta las líneas de cada lista y cuántas coinciden.',
     'Te muestra las líneas que están «solo en A» y «solo en B»: las de solo A son las personas inscritas que no vinieron.']),
 l=['La comparación es línea a línea: un cambio de una sola letra marca toda la línea como distinta.',
    'Para documentos de Word con formato, copia el texto plano. La herramienta no compara negritas, colores ni imágenes.'],
 f=[('¿Distingue mayúsculas y espacios?', 'Sí: «Hola» y «hola» son líneas distintas. Si no te importa, normaliza antes los textos con el convertidor de mayúsculas.'),
    ('¿Mis textos se suben a algún sitio?', 'No: la comparación se hace en tu navegador.')])

A['buscar-palabras'] = dict(
 u=['Saber cuántas veces aparece una palabra en una redacción para no repetirla.',
    'Comprobar si un término está en un texto largo, como unas bases o unos apuntes.',
    'Contar menciones de un nombre o una marca en un documento.'],
 p=('Contar cuántas veces aparece «datos» en un texto.',
    ['Escribe la palabra, una línea con tres guiones (---) y debajo el texto.',
     'La herramienta busca sin distinguir mayúsculas: cuenta «datos» y «DATOS».',
     'Ojo: también cuenta las apariciones dentro de otras palabras, como en «metadatos».']),
 l=['La búsqueda encuentra el texto también dentro de otras palabras: buscar «sol» cuenta también «soldado». Para buscar solo palabras completas, usa el probador de expresiones regulares con \bsol\b.',
    'Las variantes no se agrupan: «dato» y «datos» se buscan por separado, y «está» y «esta» también.'],
 f=[('¿Distingue mayúsculas y minúsculas?', 'No: «Datos», «datos» y «DATOS» cuentan como la misma palabra.'),
    ('¿Puedo buscar una frase?', 'Sí: escribe la frase completa antes de la línea de guiones.')])

A['extractor-emails'] = dict(
 u=['Sacar las direcciones de correo de un texto largo, como un hilo de correos o un documento.',
    'Recopilar los contactos de tu propio equipo o de tus alumnos para una lista.',
    'Detectar correos escritos con errores en un listado.'],
 p=('De un texto con «Escribid a ana@ejemplo.com o a soporte@ejemplo.es», sacar los correos.',
    ['Pega el texto en la herramienta.',
     'La herramienta detecta las cadenas con formato usuario@dominio.',
     'Resultado: ana@ejemplo.com y soporte@ejemplo.es, uno por línea y sin duplicados.']),
 l=['Que un correo tenga un formato válido no significa que exista. La herramienta no comprueba si la dirección recibe correo.',
    'Usar los correos extraídos para enviar publicidad sin el consentimiento de sus dueños es ilegal en España (LSSI y RGPD). Utilízala solo con datos que tengas derecho a tratar.'],
 f=[('¿Detecta correos ocultos como «ana [arroba] ejemplo.com»?', 'No: solo detecta el formato estándar con @.'),
    ('¿Mis datos se envían a algún servidor?', 'No: la extracción se hace en tu navegador.')])

A['inversor-texto'] = dict(
 u=['Comprobar si una palabra o frase es un palíndromo, como «reconocer».',
    'Crear acertijos, juegos o mensajes ocultos sencillos.',
    'Practicar ejercicios de programación sobre cadenas de texto.'],
 p=('¿Es «Anita lava la tina» un palíndromo?',
    ['Invierte el texto: «anit al aval atinA».',
     'Quita los espacios y pasa todo a minúsculas en las dos versiones: «anitalavalatina».',
     'Son iguales, así que sí es un palíndromo.']),
 l=['Los emojis y algunos caracteres compuestos pueden romperse al invertirse, porque están formados por varios códigos.',
    'Para palíndromos hay que ignorar espacios, tildes y signos de puntuación, algo que conviene hacer antes de invertir.'],
 f=[('¿Qué es un palíndromo?', 'Una palabra o frase que se lee igual al derecho y al revés, como «oso» o «somos».'),
    ('¿Invierte palabras o letras?', 'Letras: invierte el texto carácter a carácter, de modo que «hola mundo» queda «odnum aloh».')])

A['slug-generator'] = dict(
 u=['Crear la dirección (URL) de un artículo de blog a partir de su título.',
    'Generar nombres de archivo limpios, sin espacios ni tildes.',
    'Crear identificadores legibles para secciones de una web.'],
 p=('Convertir «¿Cómo calcular el 21 % de IVA?» en un slug.',
    ['Pasa todo a minúsculas y quita las tildes: «¿como calcular el 21 % de iva?».',
     'Elimina los signos y cambia los espacios por guiones.',
     'Resultado: «como-calcular-el-21-de-iva». Puedes acortarlo a «calcular-iva».']),
 l=['Un slug corto y descriptivo suele ser mejor que copiar el título completo. Quita palabras vacías si no aportan.',
    'Cambiar el slug de una página ya publicada rompe los enlaces que apuntan a ella. Si lo cambias, crea una redirección desde la dirección antigua.'],
 f=[('¿La ñ se puede usar en una URL?', 'Técnicamente sí, pero se codifica como %C3%B1 y puede dar problemas al copiarla. Lo habitual es cambiarla por «n».'),
    ('¿Guiones o guiones bajos?', 'Guiones: Google los trata como separadores de palabras.')])

A['lorem-ipsum'] = dict(
 u=['Rellenar el diseño de una web o una maqueta antes de tener los textos definitivos.',
    'Probar cómo se ve una tipografía o un bloque de texto con distintas longitudes.',
    'Crear datos de ejemplo para presentaciones o plantillas.'],
 p=('Rellenar una maqueta con dos párrafos de texto de relleno.',
    ['Escribe el número de párrafos (2) y pulsa el botón.',
     'Copia el texto generado.',
     'Pégalo en el diseño y comprueba cómo se ajusta al espacio.']),
 l=['Nunca publiques una web con lorem ipsum: los buscadores y las plataformas de anuncios lo consideran contenido sin valor y es una causa habitual de rechazo.',
    'Como el latín no tiene las mismas longitudes de palabra que el español, el texto real puede ocupar algo más o algo menos. Revisa el diseño con textos reales antes de publicar.'],
 f=[('¿De dónde viene el lorem ipsum?', 'De un texto de Cicerón, <em>De finibus bonorum et malorum</em> (45 a. C.), alterado para que no se entienda.'),
    ('¿Por qué no usar texto real?', 'Para que quien revisa el diseño se fije en la forma y no se distraiga leyendo el contenido.')])

A['audio-a-texto'] = dict(
 u=['Transcribir una grabación de clase, una entrevista o una nota de voz.',
    'Pasar a texto ideas dictadas para no tener que escribirlas.',
    'Crear un primer borrador de subtítulos para un vídeo.'],
 p=('Transcribir una nota de voz de 2 minutos.',
    ['Elige el archivo de audio. La primera vez, la herramienta descarga el modelo de reconocimiento de voz, lo que puede tardar un poco.',
     'Espera a que termine el procesamiento: el audio se analiza en tu propio dispositivo.',
     'Revisa el texto: corrige nombres propios, términos técnicos y la puntuación.']),
 l=['La calidad depende mucho del audio: el ruido de fondo, varias personas hablando a la vez o un micrófono malo generan errores.',
    'En dispositivos poco potentes o con audios largos, el proceso puede ser lento, porque todo el cálculo se hace en tu navegador y no en un servidor.'],
 f=[('¿Se sube mi audio a algún servidor?', 'No: el audio se procesa en tu dispositivo. Solo se descarga el modelo de reconocimiento, no se envía tu grabación.'),
    ('¿Distingue quién habla?', 'No: genera el texto seguido, sin separar a los hablantes.')])
