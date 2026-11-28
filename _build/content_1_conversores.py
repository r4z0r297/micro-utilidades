T = {}

T['celsius-fahrenheit'] = dict(
 kicker='Conversores · Temperatura',
 desc='Convierte grados Celsius a Fahrenheit con la fórmula °F = °C × 9/5 + 32. Incluye tabla de equivalencias y ejemplos.',
 h2='Pasar de grados Celsius a Fahrenheit',
 intro=['La escala Celsius se usa en casi todo el mundo y la Fahrenheit sobre todo en Estados Unidos. Esta conversión aparece al leer recetas americanas, manuales de hornos, previsiones meteorológicas de EE. UU. o fichas técnicas de electrónica.'],
 how=['La fórmula es <code>°F = °C × 9/5 + 32</code>. Primero se multiplica por 1,8 porque un grado Celsius equivale a 1,8 grados Fahrenheit, y después se suman 32 porque el agua se congela a 0 °C pero a 32 °F.',
      'Para un cálculo mental aproximado puedes duplicar los grados Celsius y sumar 30: 20 °C → 70 °F (el valor exacto es 68 °F). El error crece cuanto más alta es la temperatura.'],
 ex=[('-40 °C','-40 °F (las dos escalas coinciden)'),('0 °C','32 °F (congelación del agua)'),('20 °C','68 °F (temperatura ambiente)'),('37 °C','98,6 °F (temperatura corporal)'),('100 °C','212 °F (ebullición del agua)'),('180 °C','356 °F (horno para repostería)')],
 ex_title='Tabla de equivalencias', ex_head=('Celsius','Fahrenheit'),
 tips=['El orden importa: primero multiplicas por 9/5 y después sumas 32. Si sumas antes, el resultado sale mal.','En recetas, los hornos americanos suelen ir en saltos de 25 °F: 180 °C se redondea normalmente a 350 °F.','Para el cálculo contrario usa el conversor de Fahrenheit a Celsius: allí primero se restan 32.'],
 faq=[('¿A qué temperatura coinciden Celsius y Fahrenheit?','A −40. Es el único punto donde las dos escalas marcan el mismo número.'),('¿Por qué se suman 32?','Porque el cero de cada escala está en un sitio distinto: 0 °C es el punto de congelación del agua, que en la escala Fahrenheit corresponde a 32 °F.')],
 rel=['fahrenheit-celsius','km-millas','kg-libras'])

T['fahrenheit-celsius'] = dict(
 kicker='Conversores · Temperatura',
 desc='Convierte grados Fahrenheit a Celsius con la fórmula °C = (°F − 32) × 5/9. Tabla de valores habituales y ejemplos.',
 h2='Pasar de grados Fahrenheit a Celsius',
 intro=['Si ves una temperatura en °F en una receta, un termómetro importado o una web estadounidense, esta herramienta te dice a cuántos grados Celsius equivale, con dos decimales.'],
 how=['La fórmula es <code>°C = (°F − 32) × 5/9</code>. Primero se restan 32 para que los dos ceros coincidan y después se divide entre 1,8.',
      'Aproximación mental: resta 30 y divide entre 2. Por ejemplo, 80 °F → (80 − 30) / 2 = 25 °C (el valor exacto es 26,67 °C).'],
 ex=[('32 °F','0 °C'),('50 °F','10 °C'),('77 °F','25 °C'),('98,6 °F','37 °C'),('350 °F','176,67 °C'),('451 °F','232,78 °C')],
 ex_title='Tabla de equivalencias', ex_head=('Fahrenheit','Celsius'),
 tips=['No olvides el paréntesis: la resta va antes que la multiplicación por 5/9.','Una fiebre de 100,4 °F son 38 °C. En EE. UU. se considera fiebre a partir de ese valor.','Los valores negativos también funcionan: 0 °F son −17,78 °C.'],
 faq=[('¿Cuántos grados Celsius son 0 °F?','−17,78 °C. Es una temperatura de congelador doméstico.'),('¿Hay que redondear el resultado?','Depende del uso. En cocina basta con redondear a la decena; en un informe de laboratorio conserva los decimales.')],
 rel=['celsius-fahrenheit','millas-km','libras-kg'])

T['km-millas'] = dict(
 kicker='Conversores · Distancia',
 desc='Convierte kilómetros a millas (1 km = 0,621371 mi). Tabla para carreras de 5K, 10K, media maratón y maratón.',
 h2='Convertir kilómetros a millas',
 intro=['Útil para corredores que siguen planes de entrenamiento en inglés, para entender límites de velocidad en Reino Unido o EE. UU. y para comparar distancias en apps de deporte.'],
 how=['Una milla terrestre mide exactamente 1.609,344 metros, así que <code>millas = km × 0,621371</code>. Multiplicar por 0,62 da una aproximación suficiente para el día a día.',
      'Truco rápido: multiplica por 6 y divide entre 10. 50 km → 300 / 10 = 30 millas (exacto: 31,07).'],
 ex=[('1 km','0,621 mi'),('5 km','3,107 mi'),('10 km','6,214 mi'),('21,0975 km (media maratón)','13,109 mi'),('42,195 km (maratón)','26,219 mi'),('100 km/h','62,137 mph')],
 ex_head=('Kilómetros','Millas'),
 tips=['La herramienta usa la milla terrestre. La milla náutica (1.852 m) es distinta y se usa en navegación y aviación.','Para velocidades la conversión es la misma: km/h × 0,621371 = mph.','Para el cálculo inverso usa el conversor de millas a kilómetros.'],
 faq=[('¿Cuántas millas tiene una maratón?','26,2 millas, que corresponden a 42,195 km.'),('¿Es lo mismo milla que milla náutica?','No. La milla náutica mide 1.852 m, unos 243 m más que la terrestre.')],
 rel=['millas-km','metros-pies','celsius-fahrenheit'])

T['millas-km'] = dict(
 kicker='Conversores · Distancia',
 desc='Convierte millas a kilómetros (1 mi = 1,609344 km). Ejemplos de velocidades, distancias de carrera y viajes.',
 h2='Convertir millas a kilómetros',
 intro=['Cuando una ruta, un coche o una carrera viene en millas, esta herramienta da el equivalente en kilómetros con tres decimales.'],
 how=['La equivalencia oficial es <code>1 milla = 1,609344 km</code>, así que basta con multiplicar. Para una estimación rápida multiplica por 1,6, o suma a las millas su mitad y una décima: 10 mi → 10 + 5 + 1 = 16 km.'],
 ex=[('1 mi','1,609 km'),('3,1 mi','4,989 km (≈ 5K)'),('26,2 mi','42,165 km (≈ maratón)'),('60 mph','96,561 km/h'),('70 mph','112,654 km/h'),('250 mi','402,336 km')],
 ex_head=('Millas','Kilómetros'),
 tips=['El cuentakilómetros de un coche importado de EE. UU. o Reino Unido marca mph: 70 mph son unos 113 km/h.','Si te dan la distancia en millas náuticas, multiplica por 1,852 en lugar de 1,609.','Los resultados con muchos decimales se pueden redondear sin problema para viajes o deporte.'],
 faq=[('¿Por qué la milla mide 1,609 km?','Porque se definió en 1959 como 1.760 yardas, y una yarda son exactamente 0,9144 m.'),('¿Cuántos km son 100 millas?','160,934 km.')],
 rel=['km-millas','pies-metros','tiempo-transferencia'])

T['kg-libras'] = dict(
 kicker='Conversores · Peso',
 desc='Convierte kilogramos a libras (1 kg = 2,20462 lb). Tabla de valores para gimnasio, equipaje y recetas.',
 h2='Convertir kilogramos a libras',
 intro=['Las libras aparecen en discos de gimnasio, básculas importadas, límites de equipaje de aerolíneas americanas y recetas en inglés.'],
 how=['La libra internacional mide exactamente 0,45359237 kg, de modo que <code>lb = kg × 2,2046226</code>. Una aproximación cómoda es multiplicar por 2,2: duplicas y sumas una décima del resultado.'],
 ex=[('1 kg','2,20 lb'),('5 kg','11,02 lb'),('20 kg','44,09 lb (disco olímpico)'),('23 kg','50,71 lb (maleta facturada)'),('70 kg','154,32 lb'),('100 kg','220,46 lb')],
 ex_head=('Kilogramos','Libras'),
 tips=['En EE. UU. el peso corporal se expresa en libras, y en Reino Unido a menudo en stones: 1 stone = 14 lb = 6,35 kg.','Las libras de peso (lb) no tienen nada que ver con la libra esterlina (£).','Para pasar libras a kilos usa la herramienta inversa.'],
 faq=[('¿Cuántas libras son 50 kg?','110,23 lb.'),('¿Qué significa «lb»?','Viene del latín <em>libra pondo</em>. Es la abreviatura habitual de la libra de peso.')],
 rel=['libras-kg','bmi','litros-galones'])

T['libras-kg'] = dict(
 kicker='Conversores · Peso',
 desc='Convierte libras a kilogramos (1 lb = 0,45359237 kg). Ejemplos de peso corporal, gimnasio y cocina.',
 h2='Convertir libras a kilogramos',
 intro=['Para entender un peso escrito en libras: una receta con «1 lb de harina», un programa de entrenamiento o la ficha de un producto americano.'],
 how=['Se multiplica por la equivalencia exacta <code>1 lb = 0,45359237 kg</code>. De cabeza puedes dividir entre 2 y restar un 10 % del resultado: 200 lb → 100 − 10 = 90 kg (exacto: 90,72 kg).'],
 ex=[('1 lb','0,45 kg'),('10 lb','4,54 kg'),('45 lb','20,41 kg (barra olímpica)'),('150 lb','68,04 kg'),('200 lb','90,72 kg'),('0,5 lb','0,23 kg (media libra)')],
 ex_head=('Libras','Kilogramos'),
 tips=['En cocina, 1 lb de mantequilla son unos 454 g. Redondear a 450 g suele ser suficiente.','Las onzas (oz) son otra unidad: 16 oz = 1 lb, y 1 oz son unos 28,35 g.','Si un dato viene en stones, multiplica por 14 para pasarlo a libras antes de convertir.'],
 faq=[('¿Cuántos kilos son 100 libras?','45,36 kg.'),('¿La libra americana y la británica pesan igual?','Sí. Desde 1959 las dos usan la libra internacional de 0,45359237 kg.')],
 rel=['kg-libras','bmi','pies-metros'])

T['metros-pies'] = dict(
 kicker='Conversores · Longitud',
 desc='Convierte metros a pies (1 m = 3,28084 ft). Ejemplos de altura de personas, techos, altitud y piscinas.',
 h2='Convertir metros a pies',
 intro=['Los pies se usan en EE. UU. para la altura de personas y edificios, y en todo el mundo para la altitud en aviación. Con esta herramienta pasas metros a pies con dos decimales.'],
 how=['Un pie mide exactamente 0,3048 m, así que <code>pies = metros × 3,28084</code>. Para expresar una estatura en pies y pulgadas, toma la parte decimal de los pies y multiplícala por 12.'],
 ex=[('1 m','3,28 ft'),('1,75 m','5,74 ft (≈ 5 ft 9 in)'),('2,5 m','8,20 ft (altura de techo)'),('10 m','32,81 ft'),('100 m','328,08 ft'),('3.000 m','9.842,52 ft (altitud)')],
 ex_head=('Metros','Pies'),
 tips=['Una estatura de 5,74 ft no es «5 pies y 74»: 0,74 × 12 = 8,9 pulgadas, es decir, unos 5 ft 9 in.','Una pulgada son 2,54 cm, y 12 pulgadas forman un pie.','Para el paso contrario usa el conversor de pies a metros.'],
 faq=[('¿Cuántos pies mide una persona de 1,80 m?','5,91 ft, que son unos 5 pies y 11 pulgadas.'),('¿Por qué los aviones usan pies?','Es una convención internacional de la aviación: la altitud de vuelo se expresa en pies casi en todo el mundo.')],
 rel=['pies-metros','km-millas','litros-galones'])

T['pies-metros'] = dict(
 kicker='Conversores · Longitud',
 desc='Convierte pies a metros (1 ft = 0,3048 m). Útil para alturas, planos, altitud y medidas de muebles.',
 h2='Convertir pies a metros',
 intro=['Para traducir medidas de planos, anuncios inmobiliarios americanos, alturas de vuelo o fichas de productos en pies (ft) a metros.'],
 how=['La conversión es directa: <code>metros = pies × 0,3048</code>. Si la medida trae pulgadas, por ejemplo 6 ft 2 in, conviértelas primero a pies (2 / 12 = 0,167) y suma: 6,167 ft × 0,3048 = 1,88 m.'],
 ex=[('1 ft','0,30 m'),('6 ft','1,83 m'),('10 ft','3,05 m'),('30.000 ft','9.144 m (altitud de crucero)'),('29.032 ft','8.849 m (Everest)'),('500 ft','152,40 m')],
 ex_head=('Pies','Metros'),
 tips=['El símbolo ′ (un apóstrofo) indica pies y ″ indica pulgadas: 5′10″ son 5 pies y 10 pulgadas.','En superficies, 1 pie cuadrado son 0,0929 m². No uses este conversor lineal para áreas.','Redondea a centímetros cuando sean medidas de muebles o estancias.'],
 faq=[('¿Cuántos metros son 100 pies?','30,48 m.'),('¿Sirve para pies cuadrados?','No. Para superficies multiplica los pies cuadrados por 0,0929.')],
 rel=['metros-pies','millas-km','kg-libras'])

T['litros-galones'] = dict(
 kicker='Conversores · Volumen',
 desc='Convierte litros a galones estadounidenses (1 L = 0,264172 gal). Ejemplos de combustible, agua y depósitos.',
 h2='Convertir litros a galones',
 intro=['El galón aparece en el precio del combustible en EE. UU., en la capacidad de acuarios, depósitos y bidones, y en recetas o fichas técnicas americanas.'],
 how=['La herramienta usa el <strong>galón estadounidense</strong>, que mide 3,785411784 litros, así que <code>galones = litros × 0,264172</code>.',
      'El galón imperial británico es más grande (4,54609 L). Si tu dato viene de Reino Unido, divide los litros entre 4,546.'],
 ex=[('1 L','0,264 gal'),('3,785 L','1,000 gal'),('10 L','2,642 gal'),('50 L (depósito de coche)','13,209 gal'),('200 L (bidón)','52,834 gal'),('1.000 L','264,172 gal')],
 ex_head=('Litros','Galones (EE. UU.)'),
 tips=['Para comparar precios de gasolina: precio por galón ÷ 3,785 = precio por litro.','En EE. UU. un «gallon» de leche son casi 3,8 litros.','Comprueba siempre si el dato es de galón americano o imperial: la diferencia ronda el 20 %.'],
 faq=[('¿Cuántos litros tiene un galón?','3,785 L el estadounidense y 4,546 L el imperial británico.'),('¿Qué galón usa esta herramienta?','El estadounidense, que es el más habitual en webs y productos.')],
 rel=['kg-libras','metros-pies','celsius-fahrenheit'])

T['bytes-unidades'] = dict(
 kicker='Conversores · Informática',
 desc='Convierte bytes a KB, MB, GB y TB en base 1024. Explica la diferencia entre MB y MiB y por qué tu disco «tiene menos».',
 h2='Convertir bytes a KB, MB, GB y TB',
 intro=['Sirve para saber cuánto ocupa de verdad un archivo cuando una aplicación te lo da en bytes, o para entender por qué un disco de 1 TB aparece en Windows como unos 931 GB.'],
 how=['La herramienta divide entre potencias de 1024: 1 KB = 1024 B, 1 MB = 1024² B (1.048.576 B), etc. Es el criterio que usan Windows y muchos programas.',
      'Los fabricantes de discos usan base 1000 (1 GB = 1.000.000.000 B). Por eso 1 TB «comercial» son 10¹² B ÷ 1024⁴ ≈ 0,909 TiB, que el sistema muestra como 931 GB.'],
 ex=[('1.024 B','1 KB'),('1.048.576 B','1 MB'),('5.000.000 B','4,77 MB'),('1.000.000.000 B','0,93 GB'),('1.000.000.000.000 B','931,32 GB'),('2.048 B','2 KB')],
 ex_head=('Bytes','Resultado (base 1024)'),
 tips=['Un bit no es un byte: 1 byte = 8 bits. Las velocidades de Internet se miden en bits (Mbps), no en bytes.','Si necesitas el valor en base 1000, divide los bytes entre 10⁶ para MB o 10⁹ para GB.','Para estimar cuánto tarda una descarga, combina este dato con la calculadora de tiempo de transferencia.'],
 faq=[('¿Qué diferencia hay entre MB y MiB?','El MiB (mebibyte) es siempre 1.048.576 bytes. El MB debería ser 1.000.000 según el SI, pero muchos programas llaman MB al MiB.'),('¿Por qué mi pendrive de 32 GB muestra 29,8 GB?','Porque el fabricante cuenta en base 1000 y el sistema operativo en base 1024. No falta espacio.')],
 rel=['tiempo-transferencia','decimal-binario','comprimir-imagen'],
 guides=[('gb-gib-mib-y-mb','Guía: GB, GiB, MiB y MB')])

T['decimal-binario'] = dict(
 kicker='Conversores · Sistemas de numeración',
 desc='Convierte números decimales a binario y aprende el método de divisiones sucesivas entre 2 con ejemplos resueltos.',
 h2='Convertir un número decimal a binario',
 intro=['Pasar de decimal a binario es un ejercicio básico en Sistemas Informáticos, Redes y Programación. La herramienta acepta enteros positivos y devuelve su representación en base 2.'],
 how=['<strong>Método de divisiones sucesivas:</strong> divide el número entre 2 y anota el resto (0 o 1). Repite con el cociente hasta llegar a 0. El número binario son los restos leídos de abajo arriba.',
      'Ejemplo con 42: 42/2 = 21 (resto 0), 21/2 = 10 (1), 10/2 = 5 (0), 5/2 = 2 (1), 2/2 = 1 (0), 1/2 = 0 (1). Leído al revés: <code>101010</code>.'],
 ex=[('5','101'),('10','1010'),('42','101010'),('192','11000000'),('255','11111111'),('1024','10000000000')],
 ex_head=('Decimal','Binario'),
 tips=['En redes cada octeto IPv4 se escribe con 8 bits: si sale menos, rellena con ceros a la izquierda (5 → 00000101).','Las potencias de 2 siempre son un 1 seguido de ceros: 2⁸ = 256 = 100000000.','Para comprobar el resultado, usa el conversor de binario a decimal.'],
 faq=[('¿Admite números negativos o decimales?','No. Está pensada para enteros positivos, que es lo habitual en ejercicios y en direccionamiento IP.'),('¿Cuántos bits necesito para un número?','Los mismos que tenga su binario. Con n bits puedes representar desde 0 hasta 2ⁿ − 1.')],
 rel=['binario-decimal','ipv4-binario','ascii-texto'])

T['binario-decimal'] = dict(
 kicker='Conversores · Sistemas de numeración',
 desc='Convierte números binarios a decimal sumando potencias de 2. Ejemplos resueltos y tabla de valores por posición.',
 h2='Convertir un número binario a decimal',
 intro=['Escribe una cadena de ceros y unos y obtén su valor en decimal. Sirve para comprobar ejercicios, leer máscaras de red o entender permisos y flags.'],
 how=['Cada posición vale una potencia de 2, empezando por 2⁰ = 1 a la derecha. Se suman los valores de las posiciones que tienen un 1.',
      'Ejemplo: <code>11000000</code> → 1·128 + 1·64 = 192. Con 8 bits los valores por posición son 128, 64, 32, 16, 8, 4, 2 y 1.'],
 ex=[('1010','10'),('1111','15'),('101010','42'),('11000000','192'),('11111111','255'),('10000000000','1024')],
 ex_head=('Binario','Decimal'),
 tips=['Solo se admiten 0 y 1. Si aparece otro carácter, la herramienta te avisa.','Los ceros a la izquierda no cambian el valor: 00001010 y 1010 son los dos 10.','Para convertir una IPv4 completa en binario, usa la herramienta específica de Binario a IPv4.'],
 faq=[('¿Cuál es el mayor número con 8 bits?','255 (11111111). Por eso cada octeto de una IPv4 va de 0 a 255.'),('¿Qué es el bit más significativo?','El de la izquierda: es el que más vale dentro del número.')],
 rel=['decimal-binario','binario-ipv4','bytes-unidades'])

T['conversion-fraccion'] = dict(
 kicker='Calculadoras · Matemáticas',
 desc='Simplifica fracciones con el máximo común divisor y obtén su valor decimal. Ejemplos de simplificación paso a paso.',
 h2='Simplificar una fracción y pasarla a decimal',
 intro=['Escribe una fracción como <code>18/24</code> y la herramienta la reduce a su forma irreducible y te da su valor decimal. Es útil para deberes de matemáticas, recetas y proporciones.'],
 how=['Para simplificar se divide numerador y denominador entre su <strong>máximo común divisor</strong> (MCD). En 18/24 el MCD es 6, así que 18/24 = 3/4.',
      'El valor decimal se obtiene dividiendo el numerador entre el denominador: 3 ÷ 4 = 0,75.'],
 ex=[('18/24','3/4 = 0,75'),('10/4','5/2 = 2,5'),('7/21','1/3 ≈ 0,3333'),('45/60','3/4 = 0,75'),('-6/8','-3/4 = -0,75'),('9/7','9/7 ≈ 1,2857 (ya irreducible)')],
 ex_head=('Fracción','Resultado'),
 tips=['El denominador no puede ser 0: una división entre cero no está definida.','Si el MCD es 1, la fracción ya es irreducible.','Para obtener el MCD de dos números cualesquiera usa la calculadora de MCD y MCM.'],
 faq=[('¿Qué formato tengo que usar?','Numerador, barra y denominador, por ejemplo 18/24. También se admiten negativos, como -6/8.'),('¿Qué es una fracción irreducible?','La que no se puede simplificar más porque numerador y denominador no comparten divisores.')],
 rel=['mcd-mcm','porcentaje','regla-tres'])
