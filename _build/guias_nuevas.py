# Guías nuevas (diciembre de 2026). Se generan a partir del diseño de una guía existente.
# Uso: py _build/guias_nuevas.py  y después  py _build/confianza.py  y  py _build/terceros.py
import os, re, html, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
E = lambda x: html.escape(x, quote=True)
PLANTILLA = 'guias/calcular-subredes-ipv4/index.html'
REVISADA = '8 de diciembre de 2026'

G = []
G.append(dict(slug='como-calcular-el-iva', kicker='Calculadoras', tool='iva', tool2='calculadora-descuento',
 titulo='Cómo calcular el IVA: añadirlo, quitarlo y tipos en España',
 desc='Cómo sumar el IVA a un precio, cómo quitarlo de un precio final sin equivocarte y qué tipos de IVA se aplican en España, con ejemplos resueltos.',
 resumen='Guía para calcular el IVA de una compra o una factura: las dos fórmulas que necesitas y el error más común al quitarlo.',
 pasos=['Identifica si el precio que tienes es sin IVA (base imponible) o con IVA incluido.','Elige el tipo: 21 % general, 10 % reducido o 4 % superreducido.','Para añadirlo, multiplica por 1,21 (o 1,10 o 1,04).','Para quitarlo, divide entre ese mismo número; nunca restes el porcentaje.'],
 cuerpo='''<h2>Qué es el IVA</h2><p>El Impuesto sobre el Valor Añadido es un impuesto indirecto que se aplica a la mayoría de compras de bienes y servicios. Quien vende lo cobra en el precio y lo ingresa después a Hacienda. Por eso en una factura aparecen tres cantidades: la <strong>base imponible</strong> (el precio sin impuesto), la <strong>cuota de IVA</strong> y el <strong>total</strong>.</p>
<h2>Los tipos de IVA en España</h2><p>En la península y Baleares hay tres tipos principales:</p><ul><li><strong>21 % (general):</strong> la mayoría de productos y servicios, como ropa, electrónica o reparaciones.</li><li><strong>10 % (reducido):</strong> entre otros, la hostelería, el transporte de viajeros y algunos alimentos.</li><li><strong>4 % (superreducido):</strong> bienes de primera necesidad como el pan, la leche, las frutas y verduras, los libros o los medicamentos.</li></ul><p>En Canarias no se aplica el IVA sino el IGIC, y en Ceuta y Melilla el IPSI. Los tipos pueden cambiar por ley, así que para facturar comprueba siempre los vigentes en la web de la Agencia Tributaria.</p>
<h2>Cómo añadir el IVA a un precio</h2><p>Multiplica la base por 1 más el tipo expresado en decimal. Con el 21 %: <code>total = base × 1,21</code>.</p><p><strong>Ejemplo:</strong> un servicio de 250 € sin IVA cuesta 250 × 1,21 = <strong>302,50 €</strong>. La cuota de IVA es 302,50 − 250 = 52,50 €, que es lo mismo que 250 × 0,21.</p>
<h2>Cómo quitar el IVA de un precio final</h2><p>Aquí está el error más habitual. Si un producto cuesta 121 € con IVA incluido, <strong>no</strong> se resta el 21 % de 121 (daría 95,59 €). Hay que dividir: <code>base = total ÷ 1,21</code>.</p><p><strong>Ejemplo:</strong> 121 ÷ 1,21 = <strong>100 €</strong> de base, y el IVA son 21 €. Puedes comprobarlo al revés: 100 × 1,21 = 121.</p><p>El motivo es que el 21 % se calculó sobre la base, no sobre el total. Restar un porcentaje del total es restar un porcentaje de una cantidad distinta.</p>
<h2>IVA y descuentos</h2><p>Cuando hay un descuento, en la factura se aplica primero a la base y después se calcula el IVA sobre la base rebajada. Por ejemplo, 100 € con un 15 % de descuento y 21 % de IVA: 100 × 0,85 = 85 € de base, y 85 × 1,21 = 102,85 € en total. Matemáticamente el orden no cambia el total, pero así es como debe figurar en la factura.</p>
<h2>Tabla rápida con el 21 %</h2><table><thead><tr><th>Base</th><th>IVA (21 %)</th><th>Total</th></tr></thead><tbody><tr><td>10 €</td><td>2,10 €</td><td>12,10 €</td></tr><tr><td>50 €</td><td>10,50 €</td><td>60,50 €</td></tr><tr><td>100 €</td><td>21,00 €</td><td>121,00 €</td></tr><tr><td>500 €</td><td>105,00 €</td><td>605,00 €</td></tr></tbody></table>''',
 faq=[('¿Cuánto es el IVA de 100 €?','Al 21 %, 21 €, y el total son 121 €.'),('¿Cómo quito el IVA del 10 %?','Divide el precio final entre 1,10. 55 € con IVA son 50 € de base.'),('¿Los particulares pagan IVA?','Sí: va incluido en el precio de casi todo lo que compran. Quien lo declara es el vendedor.')],
 fuentes=[('Agencia Tributaria · tipos impositivos del IVA','https://sede.agenciatributaria.gob.es/Sede/iva/calculo-iva-repercutido-clientes/tipos-impositivos-iva.html')]))

G.append(dict(slug='como-calcular-un-porcentaje', kicker='Calculadoras', tool='porcentaje', tool2='descuento',
 titulo='Cómo calcular un porcentaje: fórmulas y ejemplos del día a día',
 desc='Las cuatro operaciones con porcentajes que más se usan: el X % de una cantidad, qué porcentaje representa un número, aumentos y descuentos, con ejemplos.',
 resumen='Guía práctica para calcular porcentajes de cabeza y con la calculadora, sin equivocarte con aumentos y descuentos encadenados.',
 pasos=['Pasa el porcentaje a decimal dividiendo entre 100 (20 % → 0,20).','Para el X % de una cantidad, multiplica la cantidad por ese decimal.','Para aumentar o rebajar, multiplica por (1 + decimal) o (1 − decimal).','Para saber qué % es A de B, divide A entre B y multiplica por 100.'],
 cuerpo='''<h2>Qué es un porcentaje</h2><p>Un porcentaje expresa una parte de cada 100. El 20 % significa 20 de cada 100, es decir, 0,20 o 1/5. Por eso, para operar con porcentajes casi siempre basta con pasarlos a decimal.</p>
<h2>1. Calcular el X % de una cantidad</h2><p><code>resultado = cantidad × porcentaje ÷ 100</code>. El 15 % de 240 es 240 × 15 ÷ 100 = <strong>36</strong>.</p><p><strong>Truco mental:</strong> el 10 % se obtiene moviendo la coma un lugar (10 % de 240 = 24). El 5 % es la mitad (12) y el 15 % la suma de ambos (36).</p>
<h2>2. Qué porcentaje representa un número de otro</h2><p><code>porcentaje = parte ÷ total × 100</code>. Si en un examen aciertas 18 de 24 preguntas: 18 ÷ 24 × 100 = <strong>75 %</strong>.</p>
<h2>3. Aumentos y descuentos</h2><p>Para subir un precio un 8 %, multiplica por 1,08: 50 € pasan a 54 €. Para rebajarlo un 30 %, multiplica por 0,70: 80 € pasan a 56 €.</p><p>Para saber cuánto ha variado algo, calcula la diferencia y divídela entre el valor <strong>inicial</strong>: de 80 € a 92 € es (92 − 80) ÷ 80 × 100 = <strong>15 %</strong> de subida.</p>
<h2>4. El error de los porcentajes encadenados</h2><p>Los porcentajes sucesivos no se suman. Una rebaja del 20 % y después otra del 10 % no es un 30 %: 100 × 0,80 × 0,90 = 72, es decir, un <strong>28 %</strong> de descuento total. Del mismo modo, subir un 10 % y luego bajar un 10 % no te deja igual: 100 → 110 → 99.</p>
<h2>5. Recuperar el valor original</h2><p>Si pagaste 68 € después de un 15 % de descuento, el precio original era 68 ÷ 0,85 = <strong>80 €</strong>. Se divide, no se suma el 15 % (68 × 1,15 daría 78,20 €, que es incorrecto).</p>
<h2>Puntos porcentuales</h2><p>Si el paro pasa del 10 % al 12 %, ha subido <strong>2 puntos porcentuales</strong>, pero en términos relativos ha aumentado un 20 % (2 ÷ 10 × 100). Las noticias a veces confunden ambas cosas.</p>''',
 faq=[('¿Cómo calculo el 25 %?','Divide entre 4: el 25 % de 200 es 50.'),('¿Un porcentaje puede ser mayor que 100?','Sí: el 150 % de 40 es 60. Indica que el resultado supera la cantidad original.'),('¿Cómo calculo un porcentaje con la calculadora del móvil?','Multiplica la cantidad por el porcentaje y divide entre 100: 240 × 15 ÷ 100.')],
 fuentes=[('Wikipedia · porcentaje','https://es.wikipedia.org/wiki/Porcentaje')]))

G.append(dict(slug='como-calcular-la-cuota-de-un-prestamo', kicker='Finanzas personales', tool='prestamo', tool2='interes-compuesto',
 titulo='Cómo calcular la cuota de un préstamo: sistema francés, TIN y TAE',
 desc='Cómo se calcula la cuota mensual de un préstamo con el sistema francés, qué diferencia hay entre TIN y TAE y cuánto pagas en intereses según el plazo.',
 resumen='Guía para entender la cuota de un préstamo personal o de un coche antes de firmar: la fórmula, un ejemplo resuelto y en qué fijarte.',
 pasos=['Pasa el interés anual (TIN) a mensual dividiendo entre 12.','Cuenta el número total de cuotas (años × 12).','Aplica la fórmula del sistema francés para obtener la cuota.','Multiplica la cuota por el número de pagos para saber el total y los intereses.'],
 cuerpo='''<h2>El sistema francés</h2><p>Es el sistema de amortización más usado en España para préstamos personales e hipotecas. Pagas siempre la misma cuota, pero su composición cambia: al principio la mayor parte son intereses y, con el tiempo, cada vez amortizas más capital.</p>
<h2>La fórmula</h2><p><code>cuota = C × i ÷ (1 − (1 + i)<sup>−n</sup>)</code>, donde C es el capital, i el interés mensual (TIN ÷ 12 ÷ 100) y n el número de cuotas.</p>
<h2>Ejemplo resuelto</h2><p>Préstamo de 10.000 € a 5 años con un TIN del 5 %:</p><ul><li>Interés mensual: 5 ÷ 12 ÷ 100 ≈ 0,004167.</li><li>Número de cuotas: 5 × 12 = 60.</li><li>(1 + i)<sup>−60</sup> ≈ 0,7792, así que el denominador es 1 − 0,7792 = 0,2208.</li><li>Cuota: 10.000 × 0,004167 ÷ 0,2208 ≈ <strong>188,71 € al mes</strong>.</li><li>Total pagado: 188,71 × 60 ≈ 11.322,60 €, de los que unos <strong>1.322,60 €</strong> son intereses.</li></ul>
<h2>Cómo influye el plazo</h2><table><thead><tr><th>Plazo (10.000 € al 5 %)</th><th>Cuota aproximada</th><th>Intereses totales</th></tr></thead><tbody><tr><td>3 años</td><td>299,71 €</td><td>789,56 €</td></tr><tr><td>5 años</td><td>188,71 €</td><td>1.322,60 €</td></tr></tbody></table><p>Alargar el plazo baja la cuota, pero aumenta lo que pagas en total.</p>
<h2>TIN y TAE</h2><p>El <strong>TIN</strong> (tipo de interés nominal) es el que se usa para calcular la cuota. La <strong>TAE</strong> (tasa anual equivalente) incluye además la frecuencia de los pagos y algunas comisiones, y es obligatoria en la publicidad de préstamos precisamente para poder compararlos. Para comparar ofertas, fíjate en la TAE; para calcular la cuota, en el TIN.</p>
<h2>Qué más revisar antes de firmar</h2><ul><li>Comisión de apertura y de amortización anticipada.</li><li>Seguros o productos vinculados que te obliguen a contratar.</li><li>El coste total del préstamo, que debe figurar en la información precontractual.</li></ul><p>Esta guía es informativa y no constituye asesoramiento financiero.</p>''',
 faq=[('¿Por qué al principio pago casi todo intereses?','Porque los intereses de cada mes se calculan sobre el capital que aún debes, que al principio es mayor.'),('¿Me conviene amortizar anticipadamente?','Reduce los intereses totales, pero revisa si hay comisión por hacerlo.'),('¿Qué es el TIN?','El tipo de interés nominal anual que se aplica al capital pendiente.')],
 fuentes=[('Banco de España · Portal del Cliente Bancario','https://clientebancario.bde.es/pcb/es/')]))

G.append(dict(slug='sistema-binario-y-hexadecimal', kicker='Informática', tool='decimal-binario', tool2='binario-decimal',
 titulo='Sistema binario y hexadecimal: cómo convertir entre bases paso a paso',
 desc='Cómo pasar números de decimal a binario y hexadecimal y al revés, por qué los usan los ordenadores y ejemplos resueltos para exámenes de informática y FP.',
 resumen='Guía para entender y practicar los cambios de base que aparecen en informática, redes y programación.',
 pasos=['Para pasar de decimal a binario, divide entre 2 y anota los restos.','Lee los restos de abajo arriba.','Para pasar de binario a decimal, suma los pesos (1, 2, 4, 8…) donde haya un 1.','Para hexadecimal, agrupa los bits de cuatro en cuatro.'],
 cuerpo='''<h2>Por qué los ordenadores usan binario</h2><p>Los circuitos electrónicos distinguen con facilidad dos estados: hay tensión o no la hay. Por eso los ordenadores representan todo con dos símbolos, 0 y 1. Cada uno es un <strong>bit</strong>, y 8 bits forman un <strong>byte</strong>, que puede tomar 256 valores (de 0 a 255).</p>
<h2>De decimal a binario</h2><p>Divide el número entre 2 sucesivamente y apunta los restos. Con 45: 45 → resto 1; 22 → 0; 11 → 1; 5 → 1; 2 → 0; 1 → 1. Leyendo de abajo arriba: <strong>101101</strong>.</p>
<h2>De binario a decimal</h2><p>Cada posición vale el doble que la anterior, empezando por 1 a la derecha: 1, 2, 4, 8, 16, 32, 64, 128. Suma las posiciones que tienen un 1. En 101101: 32 + 8 + 4 + 1 = <strong>45</strong>.</p>
<h2>El sistema hexadecimal</h2><p>Usa 16 símbolos: del 0 al 9 y de la A (10) a la F (15). Es muy cómodo porque cada cifra hexadecimal equivale exactamente a 4 bits, así que un byte se escribe con 2 cifras. Por eso se usa en colores web (#10B981), direcciones MAC o volcados de memoria.</p><p><strong>Ejemplo:</strong> 11010110 se separa en 1101 y 0110, que son 13 (D) y 6: <strong>D6</strong>, es decir, 214 en decimal.</p>
<h2>Tabla de referencia</h2><table><thead><tr><th>Decimal</th><th>Binario</th><th>Hexadecimal</th></tr></thead><tbody><tr><td>0</td><td>0000</td><td>0</td></tr><tr><td>5</td><td>0101</td><td>5</td></tr><tr><td>10</td><td>1010</td><td>A</td></tr><tr><td>15</td><td>1111</td><td>F</td></tr><tr><td>16</td><td>1 0000</td><td>10</td></tr><tr><td>255</td><td>1111 1111</td><td>FF</td></tr></tbody></table>
<h2>Dónde lo vas a necesitar</h2><ul><li><strong>Redes:</strong> las máscaras y direcciones IPv4 se entienden en binario (255.255.255.192 = 26 unos seguidos).</li><li><strong>Programación:</strong> permisos, banderas y operaciones a nivel de bit.</li><li><strong>Diseño web:</strong> los colores HEX son tres bytes: rojo, verde y azul.</li></ul>''',
 faq=[('¿Cuántos valores caben en 8 bits?','256, del 0 al 255.'),('¿Qué es el complemento a dos?','La forma habitual de representar números negativos en binario: se invierten los bits y se suma 1.'),('¿Cómo paso de hexadecimal a decimal?','Multiplica cada cifra por 16 elevado a su posición: 2F = 2 × 16 + 15 = 47.')],
 fuentes=[('Wikipedia · sistema binario','https://es.wikipedia.org/wiki/Sistema_binario'),('Wikipedia · sistema hexadecimal','https://es.wikipedia.org/wiki/Sistema_hexadecimal')]))

G.append(dict(slug='que-es-base64', kicker='Desarrollo', tool='base64-codificador', tool2='base64-decodificador',
 titulo='Qué es Base64, cómo funciona y para qué sirve (y para qué no)',
 desc='Qué es la codificación Base64, cómo convierte bytes en texto, dónde se usa (correo, data URL, APIs) y por qué no sirve para proteger datos.',
 resumen='Guía para entender Base64 cuando te lo encuentras en una API, un correo o un archivo de configuración.',
 pasos=['Toma los datos como bytes (un texto se pasa antes a UTF-8).','Agrupa los bytes de 3 en 3 (24 bits).','Divide cada grupo en 4 bloques de 6 bits.','Sustituye cada bloque por uno de los 64 caracteres del alfabeto Base64.'],
 cuerpo='''<h2>Qué problema resuelve</h2><p>Muchos sistemas antiguos, como el correo electrónico, solo transmitían texto. Para enviar una imagen o un archivo hacía falta convertir sus bytes en caracteres «seguros». Base64 hace exactamente eso: representa cualquier dato binario usando solo 64 caracteres: A–Z, a–z, 0–9, «+» y «/».</p>
<h2>Cómo funciona</h2><p>Cada 3 bytes (24 bits) se dividen en 4 bloques de 6 bits, y cada bloque (un número de 0 a 63) se cambia por un carácter. Por eso el resultado ocupa unos <strong>4/3 del original</strong>, es decir, alrededor de un 33 % más. Si los datos no son múltiplo de 3 bytes, se añade relleno con «=».</p><p><strong>Ejemplo:</strong> «Hola, mundo» se codifica como <code>SG9sYSwgbXVuZG8=</code>.</p>
<h2>Dónde se usa</h2><ul><li><strong>Correo electrónico:</strong> los adjuntos viajan codificados en Base64 (MIME).</li><li><strong>Data URL:</strong> imágenes pequeñas incrustadas en HTML o CSS, como <code>data:image/png;base64,…</code>.</li><li><strong>APIs:</strong> para enviar archivos dentro de un JSON.</li><li><strong>Autenticación básica HTTP:</strong> usuario y contraseña se envían en Base64 (por eso siempre debe usarse con HTTPS).</li><li><strong>Tokens JWT:</strong> usan una variante, Base64URL, que cambia «+» y «/» por «-» y «_».</li></ul>
<h2>Lo que Base64 NO es</h2><p>Base64 <strong>no es cifrado</strong>. No tiene clave: cualquiera puede decodificarlo al instante. Si ves una contraseña «guardada en Base64», en realidad está guardada en claro. Para proteger información se usa cifrado (como AES) y, para contraseñas, funciones hash específicas (bcrypt, Argon2).</p>
<h2>Errores habituales</h2><ul><li>Decodificar Base64URL como si fuera Base64 normal: cambia antes «-» por «+» y «_» por «/».</li><li>Pegar la cadena con saltos de línea o espacios en medio.</li><li>Intentar leer como texto un Base64 que en realidad es una imagen o un PDF.</li></ul>''',
 faq=[('¿Base64 comprime los datos?','No: los hace un 33 % más grandes.'),('¿Qué significan los «=» del final?','Son relleno para que la longitud sea múltiplo de 4.'),('¿Es seguro enviar contraseñas en Base64?','Solo dentro de una conexión cifrada (HTTPS); Base64 por sí mismo no protege nada.')],
 fuentes=[('IETF · RFC 4648, codificaciones Base16, Base32 y Base64','https://www.rfc-editor.org/rfc/rfc4648')]))

G.append(dict(slug='fechas-timestamps-y-zonas-horarias', kicker='Desarrollo', tool='convertidor-timestamp', tool2='reloj-mundial',
 titulo='Fechas, timestamps Unix y zonas horarias: guía práctica',
 desc='Qué es un timestamp Unix, por qué conviene usar el formato ISO 8601, qué es UTC y cómo evitar los errores de zona horaria más comunes en programación.',
 resumen='Guía para trabajar con fechas sin sorpresas: formatos, UTC, horario de verano y timestamps.',
 pasos=['Guarda y envía las fechas en UTC.','Usa el formato ISO 8601 (AAAA-MM-DDTHH:MM:SSZ).','Convierte a la hora local solo al mostrarla al usuario.','Comprueba si un timestamp está en segundos (10 cifras) o milisegundos (13).'],
 cuerpo='''<h2>Qué es un timestamp Unix</h2><p>Es el número de segundos transcurridos desde el 1 de enero de 1970 a las 00:00 UTC. Por ejemplo, 1757980800 corresponde al 16 de septiembre de 2025 a las 00:00 UTC. Es cómodo para los programas porque es un solo número, independiente del idioma y del formato local.</p><p>Ojo: en JavaScript se trabaja en <strong>milisegundos</strong> (13 cifras), mientras que Unix, PHP o muchas bases de datos usan <strong>segundos</strong> (10 cifras). Confundirlos da fechas de 1970 o del año 57000.</p>
<h2>UTC y las zonas horarias</h2><p>UTC (tiempo universal coordinado) es la referencia mundial. Cada zona se expresa como un desfase: la España peninsular está en UTC+1 en invierno y UTC+2 en verano; Canarias, una hora menos. Las zonas se identifican con nombres IANA como <code>Europe/Madrid</code> o <code>Atlantic/Canary</code>, que incluyen las reglas del horario de verano.</p>
<h2>El formato ISO 8601</h2><p>Escribe las fechas como <code>2026-12-08</code> y las fechas con hora como <code>2026-12-08T10:30:00Z</code> (la «Z» indica UTC) o <code>2026-12-08T11:30:00+01:00</code>. Ventajas: no es ambiguo (08/12 puede ser 8 de diciembre o 12 de agosto) y se ordena bien alfabéticamente.</p>
<h2>Errores típicos</h2><ul><li><strong>Guardar la hora local:</strong> al cambiar el horario de verano aparecen horas repetidas o que no existen. Guarda en UTC.</li><li><strong>Fechas sin hora que «cambian de día»:</strong> «2026-12-08» interpretado como medianoche UTC se muestra como el día 7 en América.</li><li><strong>Tareas programadas en el servidor:</strong> muchos servidores usan UTC, así que una tarea «a las 9:00» puede ejecutarse a las 10:00 u 11:00 en España.</li></ul>
<h2>El problema del año 2038</h2><p>Los sistemas que guardan el timestamp en un entero de 32 bits con signo se desbordarán el 19 de enero de 2038 a las 03:14:07 UTC. Los sistemas modernos usan 64 bits y no tienen ese problema.</p>''',
 faq=[('¿Qué hora es UTC ahora en España?','Resta 1 hora a la hora peninsular en invierno y 2 en verano.'),('¿Por qué mi fecha sale un día antes?','Normalmente porque se interpretó como medianoche UTC y se mostró en una zona con desfase negativo.'),('¿Qué es la «Z» al final de una fecha?','Indica que la hora está en UTC (zona «Zulu»).')],
 fuentes=[('Wikipedia · ISO 8601','https://es.wikipedia.org/wiki/ISO_8601'),('IANA · base de datos de zonas horarias','https://www.iana.org/time-zones')]))

plantilla = open(PLANTILLA, encoding='utf-8').read()
def pagina(g):
    s = plantilla
    full = f"{g['titulo']} | AppQuickUtils"; url = f"https://appquickutils.com/guias/{g['slug']}/"
    s = re.sub(r'<title>.*?</title>', f'<title>{E(full)}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(g["desc"])}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(full)}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(g["desc"])}">', s, count=1)
    s = s.replace('https://appquickutils.com/guias/calcular-subredes-ipv4/', url)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
    css = ('<style id="aq-guia-extra">.aq-body table{width:100%;border-collapse:collapse;margin:1rem 0 1.4rem;font-size:.95rem}'
           '.aq-body th,.aq-body td{border-bottom:1px solid #20364e;padding:.55rem .6rem;text-align:left}.aq-body th{color:#34d399}'
           '.aq-body ul{list-style:disc;padding-left:1.3rem;margin:.6rem 0}.aq-body li{margin:.4rem 0}'
           '.aq-body code{background:#0f1c2e;border:1px solid #20364e;border-radius:6px;padding:.05rem .35rem;font-size:.92em}</style>')
    s = re.sub(r'<style id="aq-guia-extra">.*?</style>', '', s, flags=re.S).replace('</head>', css + '</head>', 1)
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in g['faq'])
    fu = ''.join(f'<li><a href="{E(u)}" rel="noopener noreferrer" target="_blank">{E(n)}</a></li>' for n, u in g['fuentes'])
    metodo = ''.join(f'<div><b>{i:02d}</b><span>{E(p)}</span></div>' for i, p in enumerate(g['pasos'], 1))
    main = (f'<main class="aq-guide-article"><section class="aq-article-hero"><div><span class="aq-info-kicker">{E(g["kicker"])}</span><h1>{E(g["titulo"])}</h1><p>{E(g["desc"])}</p>'
            f'<div class="actions"><a class="btn" href="../../herramientas/{g["tool"]}/">Abrir herramienta <i class="fa-solid fa-arrow-right"></i></a><a class="btn secondary" href="../">Todas las guías</a></div></div>'
            f'<div class="aq-article-meta"><div class="aq-meta-box"><small>Guía práctica</small><strong>{E(g["resumen"])}</strong></div><div class="aq-meta-box"><small>Revisada</small><strong>{REVISADA}</strong></div></div></section>'
            f'<section class="aq-method">{metodo}</section><section class="aq-content"><article class="aq-body">{g["cuerpo"]}'
            f'<h2>Preguntas frecuentes</h2><div class="aq-guide-faq">{faq}</div><h2>Fuentes y documentación</h2><p>Referencias para ampliar y contrastar la información.</p><ul>{fu}</ul></article>'
            f'<aside class="aq-side"><div class="aq-side-card"><strong>Herramientas relacionadas</strong><span>Comprueba los ejemplos de esta guía con tus propios datos.</span>'
            f'<a class="aq-guide-open" href="../../herramientas/{g["tool"]}/">Abrir herramienta <i class="fa-solid fa-arrow-right"></i></a>'
            f'<a class="aq-guide-open" href="../../herramientas/{g["tool2"]}/">Otra herramienta útil <i class="fa-solid fa-arrow-right"></i></a></div>'
            '<div class="aq-side-card"><strong>Uso responsable</strong><span>Una herramienta online ayuda a calcular o transformar datos, pero no sustituye la documentación oficial ni el asesoramiento profesional.</span></div></aside></section></main>')
    s = re.sub(r'<main class="aq-guide-article">.*?</main>', lambda m: main, s, count=1, flags=re.S)
    os.makedirs(f"guias/{g['slug']}", exist_ok=True)
    open(f"guias/{g['slug']}/index.html", 'w', encoding='utf-8', newline='\n').write(s)

for g in G: pagina(g)

# Índice de guías: añadir tarjetas que falten y actualizar el recuento
p = 'guias/index.html'; s = open(p, encoding='utf-8').read()
nums = [int(x) for x in re.findall(r'aq-guide-number">(\d+)', s)]
n = max(nums) if nums else 0
for g in G:
    if f'href="{g["slug"]}/"' in s: continue
    n += 1
    card = (f'<a href="{g["slug"]}/"><span class="aq-guide-number">{n:02d}</span><h2>{E(g["titulo"])}</h2><p class="aq-guide-summary">{E(g["desc"])}</p>'
            f'<div class="aq-guide-flow"><span><b>Incluye:</b> pasos, ejemplos, errores y preguntas frecuentes.</span><span><b>Relacionado:</b> {E(g["kicker"])}</span></div>'
            '<span class="aq-guide-open">Leer guía <i class="fa-solid fa-arrow-right"></i></span></a>')
    i = s.find('</section>', s.find('<section class="aq-guide-list">'))
    s = s[:i] + card + s[i:]
total = len(re.findall(r'aq-guide-number">', s))
s = re.sub(r'(<div class="aq-stat"><b>)\d+(</b><span>Guías</span>)', lambda m: f'{m.group(1)}{total}{m.group(2)}', s)
open(p, 'w', encoding='utf-8', newline='\n').write(s)

# Sitemap
p = 'sitemap.xml'; s = open(p, encoding='utf-8').read()
for g in G:
    loc = f"https://appquickutils.com/guias/{g['slug']}/"
    if loc not in s:
        s = s.replace('</urlset>', f'  <url><loc>{loc}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n</urlset>')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('Guías nuevas:', len(G), '· total en el índice:', total)
