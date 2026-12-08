# Ampliación del contenido de los conversores: usos (u), ejemplo paso a paso (p), limitaciones (l) y preguntas (f).
A = {}

A['celsius-fahrenheit'] = dict(
 u=['Entender la previsión del tiempo o una receta de un blog de Estados Unidos, donde las temperaturas se dan en °F.',
    'Ajustar el horno: muchas recetas americanas piden 350 °F, que son unos 175 °C.',
    'Resolver ejercicios de física y química de ESO, donde se practica el cambio entre escalas.'],
 p=('Convertir 37 °C (la temperatura corporal normal) a Fahrenheit.',
    ['Multiplica por 9/5 (o por 1,8): 37 × 1,8 = 66,6.',
     'Suma 32: 66,6 + 32 = 98,6.',
     'Resultado: 37 °C son 98,6 °F, el valor que verás en los termómetros de EE. UU.']),
 l=['La conversión es exacta, pero los termómetros y las recetas suelen redondear: un horno a 180 °C se suele indicar como 350 °F aunque en rigor sean 356 °F. Para cocinar, ese margen no importa.',
    'No sirve para diferencias de temperatura: una subida de 10 °C equivale a una subida de 18 °F, sin sumar 32. El 32 solo se suma al convertir temperaturas concretas.'],
 f=[('¿A cuántos grados coinciden las dos escalas?', 'A −40: −40 °C son exactamente −40 °F. Es el único punto donde marcan lo mismo.'),
    ('¿Por qué el agua hierve a 212 °F?', 'Porque la escala Fahrenheit sitúa la congelación del agua en 32 °F y la ebullición, a nivel del mar, 180 grados más arriba.')])

A['fahrenheit-celsius'] = dict(
 u=['Interpretar temperaturas de series, noticias o apps del tiempo de Estados Unidos.',
    'Pasar a °C la temperatura de una receta americana antes de encender el horno.',
    'Comprobar si una fiebre medida con un termómetro en °F es preocupante.'],
 p=('Convertir 350 °F (temperatura típica de horno) a Celsius.',
    ['Resta 32: 350 − 32 = 318.',
     'Multiplica por 5/9 (o divide entre 1,8): 318 ÷ 1,8 = 176,7.',
     'Resultado: 350 °F son unos 177 °C. En la práctica, pon el horno a 175–180 °C.']),
 l=['El orden importa: primero se resta 32 y luego se divide. Si lo haces al revés, el resultado sale muy desviado.',
    'Para diferencias de temperatura no se resta 32: una variación de 18 °F equivale a 10 °C.'],
 f=[('¿100 °F es fiebre?', 'Equivale a unos 37,8 °C, una febrícula. Ante dudas de salud, consulta siempre a un profesional sanitario.'),
    ('¿Qué temperatura es 0 °F?', 'Unos −17,8 °C. Es una temperatura de congelador o de invierno muy frío.')])

A['km-millas'] = dict(
 u=['Saber cuántas millas son una carrera de 5 km, 10 km o una maratón (42,195 km).',
    'Entender las señales y los límites de velocidad al conducir en Reino Unido o Estados Unidos.',
    'Comparar distancias de aplicaciones deportivas configuradas en otra unidad.'],
 p=('Convertir una media maratón (21,0975 km) a millas.',
    ['Una milla terrestre mide 1,609344 km, así que 1 km equivale a unas 0,621371 millas.',
     'Multiplica: 21,0975 × 0,621371 ≈ 13,11.',
     'Resultado: la media maratón son unas 13,1 millas.']),
 l=['La herramienta usa la milla terrestre internacional. La milla náutica, usada en barcos y aviones, es distinta: mide 1,852 km.',
    'Para velocidades funciona igual: 100 km/h son unas 62 mph.'],
 f=[('¿Cuántas millas son 5 km?', 'Unas 3,11 millas.'),
    ('¿Por qué la maratón mide 42,195 km?', 'Es la distancia que se fijó oficialmente en 1921, tomando como referencia el recorrido de los Juegos Olímpicos de Londres de 1908, y equivale a 26,2 millas.')])

A['millas-km'] = dict(
 u=['Pasar a kilómetros las distancias de un mapa, una ruta o un anuncio de coche de EE. UU. o Reino Unido.',
    'Convertir velocidades en mph de series, videojuegos o fichas técnicas.',
    'Entender los entrenamientos de corredores que planifican en millas.'],
 p=('Convertir 26,2 millas (una maratón) a kilómetros.',
    ['Multiplica por 1,609344, que es lo que mide una milla en kilómetros.',
     '26,2 × 1,609344 ≈ 42,16.',
     'Resultado: unos 42,2 km (la distancia oficial exacta es 42,195 km).']),
 l=['No confundas la milla terrestre (1,609 km) con la milla náutica (1,852 km), que se usa en navegación marítima y aérea.',
    'Un cálculo mental rápido: multiplica las millas por 1,6. Para 50 millas salen 80 km, muy cerca del valor exacto (80,47 km).'],
 f=[('¿Cuántos km/h son 60 mph?', 'Unos 96,6 km/h.'),
    ('¿Se usan millas en España?', 'En carreteras no, pero sí en navegación (millas náuticas) y en algunas carreras populares de «la milla», que miden 1.609 metros.')])

A['kg-libras'] = dict(
 u=['Entender el peso en libras de equipaje, máquinas de gimnasio o pesas de fabricación americana.',
    'Rellenar formularios o webs extranjeras que piden el peso corporal en libras.',
    'Adaptar las cantidades de una receta inglesa o americana.'],
 p=('Convertir 70 kg a libras.',
    ['Una libra equivale exactamente a 0,45359237 kg, así que 1 kg son unas 2,20462 libras.',
     'Multiplica: 70 × 2,20462 ≈ 154,32.',
     'Resultado: 70 kg son unas 154,3 lb.']),
 l=['La herramienta usa la libra avoirdupois internacional, la habitual. Existen otras libras históricas, como la castellana, con valores distintos.',
    'En Reino Unido el peso corporal a menudo se da en «stones» (1 stone = 14 libras): 154 libras son 11 stones.'],
 f=[('¿Cuántas libras son 23 kg, el límite habitual de una maleta?', 'Unas 50,7 libras. Por eso las aerolíneas americanas fijan el límite en 50 lb.'),
    ('¿Qué significa «lb»?', 'Viene del latín <em>libra</em>, una unidad de peso romana.')])

A['libras-kg'] = dict(
 u=['Pasar a kilos el peso de un producto comprado en una tienda online extranjera.',
    'Interpretar los kilos de los discos y mancuernas de gimnasios con material americano.',
    'Entender el peso que aparece en series y noticias de EE. UU.'],
 p=('Convertir 180 libras a kilos.',
    ['Multiplica por 0,45359237, que son los kilos de una libra.',
     '180 × 0,45359237 ≈ 81,65.',
     'Resultado: 180 libras son unos 81,6 kg.']),
 l=['Un cálculo mental rápido es dividir entre 2,2: 180 ÷ 2,2 ≈ 81,8, muy cerca del valor exacto.',
    'Las onzas (oz) son otra unidad: 1 libra tiene 16 onzas, y 1 onza son unos 28,35 g.'],
 f=[('¿Un disco de 45 libras cuántos kilos son?', 'Unos 20,4 kg. Por eso se considera equivalente al disco olímpico de 20 kg.'),
    ('¿Cuántos gramos tiene una libra?', 'Unos 453,6 gramos.')])

A['metros-pies'] = dict(
 u=['Entender la altura de una persona o de un edificio expresada en pies.',
    'Pasar a pies la altitud para temas de aviación, donde los vuelos se miden en pies.',
    'Convertir medidas de planos o anuncios inmobiliarios de EE. UU.'],
 p=('Convertir 1,80 m (una altura de persona) a pies y pulgadas.',
    ['Un pie mide exactamente 0,3048 m: 1,80 ÷ 0,3048 ≈ 5,906 pies.',
     'La parte entera son 5 pies. Los 0,906 pies restantes se pasan a pulgadas multiplicando por 12: 0,906 × 12 ≈ 10,9.',
     'Resultado: 1,80 m son unos 5 pies y 11 pulgadas (5\'11").']),
 l=['Las alturas en EE. UU. se expresan en pies y pulgadas, no en pies con decimales: «5,9 pies» no significa 5 pies y 9 pulgadas.',
    'Para superficies hay que elevar el factor al cuadrado: 1 m² son unos 10,76 pies cuadrados.'],
 f=[('¿A cuántos pies vuela un avión comercial?', 'Suelen ir a unos 35.000–38.000 pies, entre 10.700 y 11.600 metros.'),
    ('¿Cuánto mide una pulgada?', 'Exactamente 2,54 cm. Un pie tiene 12 pulgadas.')])

A['pies-metros'] = dict(
 u=['Saber cuánto mide en metros alguien de «6 pies».',
    'Pasar a metros la altitud de una montaña o de un vuelo expresada en pies.',
    'Convertir las medidas de un mueble o de una casa de un catálogo americano.'],
 p=('Convertir 6 pies y 2 pulgadas (6\'2") a metros.',
    ['Pasa todo a pulgadas: 6 × 12 + 2 = 74 pulgadas.',
     'Cada pulgada mide 2,54 cm: 74 × 2,54 = 187,96 cm.',
     'Resultado: unos 1,88 m.']),
 l=['Si tienes pies y pulgadas, no los escribas como decimal (6,2 pies no es 6\'2"). Pasa primero todo a pulgadas o a pies.',
    'Para áreas, 1 pie cuadrado son unos 0,0929 m², no 0,3048.'],
 f=[('¿Cuántos metros son 1.000 pies?', '304,8 metros.'),
    ('¿Qué altura tiene el Everest en pies?', 'Unos 29.032 pies, equivalentes a sus 8.849 m.')])

A['litros-galones'] = dict(
 u=['Entender el precio de la gasolina o el consumo de un coche en EE. UU., que se dan por galón.',
    'Pasar capacidades de depósitos, acuarios o bidones de fichas técnicas americanas.',
    'Adaptar recetas o productos de limpieza con medidas en galones.'],
 p=('Convertir 50 litros (un depósito de coche) a galones estadounidenses.',
    ['Un galón estadounidense mide exactamente 3,785411784 litros.',
     'Divide: 50 ÷ 3,785 ≈ 13,21.',
     'Resultado: unos 13,2 galones estadounidenses.']),
 l=['Hay dos galones distintos: el estadounidense (3,785 L) y el imperial británico (4,546 L). Comprueba de qué país es el dato antes de convertir.',
    'Los consumos también cambian de forma: en EE. UU. se dan en millas por galón (mpg), al revés que los litros a los 100 km. 30 mpg equivalen a unos 7,8 L/100 km.'],
 f=[('¿Cuántos litros tiene un galón británico?', 'Unos 4,546 litros, un 20 % más que el estadounidense.'),
    ('¿Qué es un barril de petróleo?', 'Una unidad de 42 galones estadounidenses, unos 159 litros.')])

A['bytes-unidades'] = dict(
 u=['Saber si un archivo cabe en un adjunto de correo, un pendrive o un plan de almacenamiento en la nube.',
    'Entender por qué un disco «de 1 TB» aparece en el ordenador con unos 931 GB.',
    'Resolver ejercicios de FP y de informática sobre unidades de almacenamiento.'],
 p=('¿Cuánto ocupa un archivo de 2.500.000.000 bytes?',
    ['Escribe 2500000000 en la herramienta y calcula.',
     'La herramienta divide entre 1.024 en cada paso (unidades binarias): 2.441.406 KB, 2.384 MB y 2,33 GB.',
     'Con prefijos decimales, los que usan los fabricantes de discos, serían 2,5 GB (2.500.000.000 ÷ 10⁹). Es el mismo archivo medido de dos formas.']),
 l=['Los fabricantes de discos usan prefijos decimales (1 TB = 10¹² bytes) y algunos sistemas operativos usan binarios aunque escriban «GB». Por eso parece que «falta» espacio.',
    'No confundas bits (b) con bytes (B): un byte son 8 bits. Las velocidades de conexión se dan en bits por segundo (Mbps).'],
 f=[('¿Cuántos MB tiene un GB?', '1.000 MB con prefijos decimales, o 1.024 MiB por GiB con prefijos binarios.'),
    ('¿Qué es un KiB?', 'Un kibibyte: 1.024 bytes. Es el nombre correcto de la unidad binaria, para distinguirla del kilobyte de 1.000 bytes.')])

A['decimal-binario'] = dict(
 u=['Practicar el cambio de base para exámenes de informática, FP y bachillerato.',
    'Calcular máscaras de red y direcciones IP en binario en redes.',
    'Entender cómo se guardan los números dentro de un ordenador.'],
 p=('Pasar el número 45 a binario por divisiones sucesivas.',
    ['Divide entre 2 y apunta el resto: 45 ÷ 2 = 22, resto 1; 22 ÷ 2 = 11, resto 0; 11 ÷ 2 = 5, resto 1.',
     'Sigue: 5 ÷ 2 = 2, resto 1; 2 ÷ 2 = 1, resto 0; 1 ÷ 2 = 0, resto 1.',
     'Lee los restos de abajo arriba: 101101.',
     'Comprobación: 32 + 8 + 4 + 1 = 45. Resultado: 45₁₀ = 101101₂.']),
 l=['Para números negativos, los ordenadores usan el complemento a dos, que depende del número de bits; esta conversión básica trabaja con enteros positivos.',
    'Los decimales con coma (como 0,1) a menudo no tienen una representación binaria exacta, y por eso a veces 0,1 + 0,2 no da exactamente 0,3 en programación.'],
 f=[('¿Cuántos bits hacen falta para el número 255?', 'Ocho: 255 es 11111111, el mayor número que cabe en un byte.'),
    ('¿Hay un truco para potencias de 2?', 'Sí: una potencia de 2 en binario es un 1 seguido de ceros. 64 es 1000000.')])

A['binario-decimal'] = dict(
 u=['Comprobar ejercicios de sistemas de numeración en ESO, bachillerato o FP.',
    'Interpretar octetos de una dirección IP o una máscara escritos en binario.',
    'Leer valores de registros o banderas en programación de bajo nivel.'],
 p=('Pasar 11010110 a decimal.',
    ['Asigna a cada bit su peso, de derecha a izquierda: 1, 2, 4, 8, 16, 32, 64, 128.',
     'Suma los pesos donde hay un 1: 128 + 64 + 16 + 4 + 2.',
     'Resultado: 214.']),
 l=['Si el número binario representa un valor con signo (complemento a dos), el bit de la izquierda indica el signo y el resultado cambia: 11010110 con signo en 8 bits es −42.',
    'Los ceros a la izquierda no cambian el valor: 00101 y 101 valen 5.'],
 f=[('¿Cuál es el valor máximo con 16 bits?', '65.535 (2¹⁶ − 1) sin signo.'),
    ('¿Cómo paso de binario a hexadecimal?', 'Agrupa los bits de cuatro en cuatro desde la derecha y convierte cada grupo: 1101 0110 es D6.')])

A['conversion-fraccion'] = dict(
 u=['Simplificar fracciones de los deberes de matemáticas y comprobar el resultado.',
    'Pasar una proporción, como 3 de cada 8, a decimal o porcentaje.',
    'Ajustar medidas de recetas o de bricolaje expresadas en fracciones (¾ de taza, ⅝ de pulgada).'],
 p=('Simplificar 84/126 y pasarla a decimal.',
    ['Calcula el máximo común divisor de 84 y 126: es 42.',
     'Divide numerador y denominador entre 42: 84 ÷ 42 = 2 y 126 ÷ 42 = 3. La fracción simplificada es 2/3.',
     'Para el decimal, divide: 2 ÷ 3 = 0,666…, un decimal periódico (0,6̅).']),
 l=['Los decimales periódicos se muestran redondeados: 2/3 aparece como 0,6667, pero su valor exacto es 0,666… infinito.',
    'Una fracción solo es simplificable si numerador y denominador tienen un divisor común mayor que 1; si el MCD es 1, la fracción ya es irreducible.'],
 f=[('¿Cómo paso una fracción a porcentaje?', 'Divide y multiplica por 100: 3/8 = 0,375 = 37,5 %.'),
    ('¿Qué es una fracción impropia?', 'La que tiene el numerador mayor que el denominador, como 7/4. Equivale a 1 entero y 3/4.')])
