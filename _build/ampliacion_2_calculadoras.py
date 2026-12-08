# Ampliación del contenido de las calculadoras.
A = {}

A['porcentaje'] = dict(
 u=['Calcular comisiones, propinas, impuestos o rebajas sin hacer la cuenta a mano.',
    'Saber qué parte de una nota supone un examen que vale un porcentaje concreto.',
    'Interpretar estadísticas y noticias: «el 35 % de 2.400 encuestados» son 840 personas.'],
 p=('En una encuesta de 2.400 personas, el 35 % prefiere una opción. ¿Cuántas personas son?',
    ['Escribe 35 en «Porcentaje» y 2400 en «Cantidad».',
     'La herramienta aplica cantidad × porcentaje ÷ 100: 2.400 × 35 ÷ 100.',
     'Resultado: 840 personas.']),
 l=['El porcentaje de variación siempre se calcula sobre el valor inicial. Si divides entre el valor final, el resultado sale distinto y es incorrecto.',
    'Para encadenar varios cambios (subidas y bajadas sucesivas) no basta con sumar porcentajes: hay que aplicar cada uno sobre el resultado anterior.'],
 f=[('¿Cómo calculo cuánto ha subido un precio en porcentaje?', 'Resta el precio inicial al final, divide entre el inicial y multiplica por 100: de 80 € a 92 € es (92 − 80) ÷ 80 × 100 = 15 %.'),
    ('¿Cómo calculo el precio original si sé el final y el descuento?', 'Divide el precio final entre (1 − descuento): si pagaste 68 € con un 15 % de rebaja, el original era 68 ÷ 0,85 = 80 €.')])

A['iva'] = dict(
 u=['Saber el precio final de un producto o servicio cuando te lo dan «más IVA».',
    'Quitar el IVA a un precio para conocer la base imponible de una factura.',
    'Preparar presupuestos y facturas si trabajas como autónomo.'],
 p=('Un servicio cuesta 100 € sin IVA. ¿Cuánto pagas con el 21 %?',
    ['Escribe 100 en «Precio sin IVA» y 21 en «IVA %».',
     'La herramienta calcula el impuesto: 100 × 21 ÷ 100 = 21 €.',
     'Y el total: 100 + 21 = 121 €.']),
 l=['La herramienta añade el IVA a un precio. Para quitarlo de un precio final no se resta el 21 %: se divide entre 1,21. Así, 121 € con IVA son 100 € de base, mientras que 121 − 21 % daría 95,59 €, que es incorrecto.',
    'En Canarias no se aplica IVA sino IGIC, y en Ceuta y Melilla el IPSI, con tipos distintos. Los tipos también pueden cambiar por ley; para facturar, compruébalos en la web de la Agencia Tributaria.'],
 f=[('¿Qué productos llevan IVA del 4 %?', 'El tipo superreducido se aplica a bienes de primera necesidad como el pan, la leche, las frutas, las verduras, los libros o los medicamentos de uso humano.'),
    ('¿Qué es la base imponible?', 'El importe sobre el que se calcula el impuesto: el precio sin IVA.')])

A['descuento'] = dict(
 u=['Comprobar en rebajas o en el Black Friday cuánto pagas de verdad.',
    'Comparar dos ofertas con descuentos distintos sobre precios distintos.',
    'Calcular el precio para clientes con un descuento fijo en tu negocio.'],
 p=('Un artículo de 80 € tiene un 30 % de descuento. ¿Cuánto pagas?',
    ['Calcula el descuento: 80 × 30 / 100 = 24 €.',
     'Réstalo del precio: 80 − 24 = 56 €.',
     'Atajo: multiplica por (1 − 0,30) = 0,70. 80 × 0,70 = 56 €.']),
 l=['Dos descuentos seguidos no se suman: un 20 % y después un 10 % equivalen a un 28 %, no a un 30 %, porque el segundo se aplica sobre el precio ya rebajado.',
    'Si el precio no incluye IVA, usa la calculadora de descuento con IVA para obtener el precio final real.'],
 f=[('¿Qué es mejor, un 3×2 o un 30 % de descuento?', 'Un 3×2 equivale a un 33,3 % de descuento si compras tres unidades iguales, así que es algo mejor, pero solo si de verdad necesitas las tres.'),
    ('¿Cómo sé qué descuento me han hecho?', 'Divide la diferencia entre el precio original: de 50 € a 40 € es 10 ÷ 50 = 20 %.')])

A['calculadora-descuento'] = dict(
 u=['Calcular el precio final de un producto profesional que se anuncia sin IVA.',
    'Preparar presupuestos con un descuento comercial antes de aplicar el impuesto.',
    'Revisar que una factura con descuento y IVA esté bien calculada.'],
 p=('Un servicio cuesta 100 € sin IVA, con un 15 % de descuento y un 21 % de IVA.',
    ['Aplica el descuento: 100 × 0,85 = 85 € de base.',
     'Aplica el IVA a la base: 85 × 1,21 = 102,85 €.',
     'Resultado: el cliente paga 102,85 €, de los cuales 17,85 € son IVA.']),
 l=['Matemáticamente da igual aplicar primero el descuento o el IVA, porque son multiplicaciones. Pero en una factura el IVA siempre se calcula sobre la base ya descontada, y así debe aparecer.',
    'La herramienta redondea a céntimos. En facturas con muchas líneas, el redondeo línea a línea puede diferir en algún céntimo del total.'],
 f=[('¿El descuento se aplica antes o después del IVA?', 'En las facturas, antes: el IVA se calcula sobre el importe ya rebajado.'),
    ('¿Puedo poner un descuento del 0 %?', 'Sí; entonces la herramienta solo añade el IVA al precio.')])

A['propina'] = dict(
 u=['Dividir la cuenta de una cena entre amigos, con o sin propina.',
    'Calcular la propina habitual al viajar a países donde se espera, como Estados Unidos.',
    'Saber cuánto pone cada persona cuando alguien paga con tarjeta y los demás le hacen un bizum.'],
 p=('Cuatro amigos pagan una cuenta de 86,40 € y quieren dejar un 10 % de propina.',
    ['Propina: 86,40 × 0,10 = 8,64 €.',
     'Total: 86,40 + 8,64 = 95,04 €.',
     'Por persona: 95,04 ÷ 4 = 23,76 €.']),
 l=['En España la propina es voluntaria y no hay un porcentaje fijo. En Estados Unidos, en cambio, se considera casi obligatoria y suele estar entre el 15 % y el 20 %.',
    'Si el reparto no sale exacto, redondea hacia arriba: es mejor que sobren unos céntimos a que falten.'],
 f=[('¿La propina se calcula antes o después de impuestos?', 'En Estados Unidos se suele calcular sobre el importe antes de impuestos; en España el precio ya incluye el IVA.'),
    ('¿Y si uno ha consumido más?', 'Para repartos desiguales, calcula lo de cada persona por separado y aplica a cada uno el mismo porcentaje de propina.')])

A['calculadora-notas'] = dict(
 u=['Saber la media de una evaluación cuando todos los exámenes valen lo mismo.',
    'Calcular qué nota necesitas en el último examen para llegar a un 5 o a un 7.',
    'Calcular la media del expediente de un curso con asignaturas del mismo peso.'],
 p=('Notas de cuatro exámenes: 6,5; 7; 8,25 y 5. ¿Cuál es la media?',
    ['Suma todas las notas: 6,5 + 7 + 8,25 + 5 = 26,75.',
     'Divide entre el número de notas: 26,75 ÷ 4 = 6,6875.',
     'Resultado redondeado: 6,69.']),
 l=['Si los exámenes no pesan lo mismo (por ejemplo, el final vale el 50 %), la media simple no sirve: usa la calculadora de media ponderada.',
    'Algunos centros exigen una nota mínima en cada examen para hacer media. La calculadora no lo comprueba: revisa los criterios de evaluación de tu asignatura.'],
 f=[('¿Qué nota necesito en el último examen para sacar un 5 de media?', 'Multiplica 5 por el número total de exámenes y réstale la suma de los que ya tienes. Con 4,5 y 5,5 en dos exámenes de tres: 15 − 10 = 5.'),
    ('¿Se redondea la media?', 'Depende del centro. Lo habitual es redondear a dos decimales y, en la nota del boletín, al entero más próximo.')])

A['media-ponderada'] = dict(
 u=['Calcular la nota de una asignatura donde el examen, las prácticas y los trabajos pesan distinto.',
    'Calcular la nota media del expediente universitario, ponderada por créditos.',
    'Calcular precios medios de compra o promedios con cantidades distintas.'],
 p=('Examen (60 %): 7; prácticas (30 %): 8; actitud (10 %): 9.',
    ['Multiplica cada nota por su peso: 7 × 0,6 = 4,2; 8 × 0,3 = 2,4; 9 × 0,1 = 0,9.',
     'Suma los resultados: 4,2 + 2,4 + 0,9 = 7,5.',
     'Como los pesos suman 100 %, la nota final es 7,5.']),
 l=['Si los pesos no suman 100 % (o 1), hay que dividir el resultado entre la suma de los pesos. Con créditos ocurre siempre: suma las notas × créditos y divide entre el total de créditos.',
    'Algunos sistemas de evaluación exigen aprobar cada parte por separado aunque la media ponderada salga aprobada.'],
 f=[('¿Cómo calculo la media del expediente por créditos?', 'Multiplica la nota de cada asignatura por sus créditos, suma todo y divide entre el total de créditos.'),
    ('¿Qué diferencia hay con la media normal?', 'En la media normal todas las notas pesan igual; en la ponderada, cada una pesa según su importancia.')])

A['convertidor-notas'] = dict(
 u=['Pasar una nota sobre 10 a una escala sobre 100, como piden algunas plataformas o becas.',
    'Convertir a nota sobre 10 una puntuación que te han dado sobre 100.',
    'Comparar notas de dos sistemas que usan escalas distintas.'],
 p=('Tienes un 7,3 y la plataforma de una beca te pide la nota sobre 100.',
    ['Escribe 7.3 en la herramienta.',
     'Como es un valor de 0 a 10, la herramienta lo interpreta sobre 10 y lo multiplica por 10.',
     'Resultado: 73 sobre 100. Si escribes un número mayor que 10, como 85, hace el paso contrario: 8,5 sobre 10.']),
 l=['La herramienta solo convierte entre las escalas de 10 y de 100. Para un test con otra puntuación máxima (por ejemplo, 34 aciertos de 40), divide los aciertos entre el total y multiplica por 10: 34 ÷ 40 × 10 = 8,5.',
    'Las escalas de otros países no siempre son proporcionales: una «A» o un 18/20 no se traducen directamente a un número sobre 10 sin la tabla oficial del centro.'],
 f=[('¿Cómo paso una nota de 100 a 10?', 'Divide entre 10: 73 sobre 100 es un 7,3.'),
    ('¿Y de una escala de 0 a 20?', 'Divide entre 2: un 15 sobre 20 equivale a un 7,5 sobre 10, si la escala es proporcional.')])

A['regla-tres'] = dict(
 u=['Calcular precios por cantidad: si 3 kg cuestan 7,50 €, cuánto cuestan 5 kg.',
    'Adaptar las cantidades de una receta a más o menos comensales.',
    'Resolver problemas de proporcionalidad de matemáticas y física.'],
 p=('Si 3 kg de naranjas cuestan 7,50 €, ¿cuánto cuestan 5 kg?',
    ['Plantea la proporción: 3 kg → 7,50 €; 5 kg → x.',
     'Como es directa (más kilos, más precio), multiplica en cruz: x = 5 × 7,50 ÷ 3.',
     'x = 37,50 ÷ 3 = 12,50 €.']),
 l=['Esta herramienta resuelve la regla de tres directa. En la inversa (más obreros, menos días) se multiplica en línea: si 4 obreros tardan 6 días, 3 obreros tardan 4 × 6 ÷ 3 = 8 días.',
    'Solo es válida si la relación es realmente proporcional. Los precios con descuentos por volumen o las tarifas con una parte fija no lo son.'],
 f=[('¿Cómo sé si es directa o inversa?', 'Pregúntate si al aumentar una magnitud la otra también aumenta (directa) o disminuye (inversa).'),
    ('¿Qué es una regla de tres compuesta?', 'La que relaciona tres magnitudes o más, por ejemplo obreros, días y horas. Se resuelve combinando varias reglas de tres simples.')])

A['interes-simple'] = dict(
 u=['Calcular los intereses de un depósito o un préstamo a corto plazo sin capitalización.',
    'Resolver ejercicios de matemáticas financieras de bachillerato y FP.',
    'Comparar ofertas de interés de forma rápida y aproximada.'],
 p=('Inviertes 5.000 € al 3 % anual de interés simple durante 4 años.',
    ['Aplica la fórmula I = C × r × t.',
     'I = 5.000 × 0,03 × 4 = 600 €.',
     'Capital final: 5.000 + 600 = 5.600 €.']),
 l=['En el interés simple los intereses no generan nuevos intereses. La mayoría de productos financieros reales usan interés compuesto, así que para plazos largos el resultado real será algo mayor.',
    'El cálculo no incluye comisiones ni impuestos. En España, los intereses de depósitos tributan en el IRPF como rendimientos del capital mobiliario.'],
 f=[('¿Qué es el TIN y la TAE?', 'El TIN es el tipo de interés nominal; la TAE incluye además la frecuencia de pago y algunas comisiones, y sirve para comparar productos.'),
    ('¿Cómo calculo el interés de unos meses?', 'Expresa el tiempo en años: 6 meses son 0,5 años.')])

A['interes-compuesto'] = dict(
 u=['Estimar cuánto crecerán unos ahorros si reinviertes los intereses.',
    'Entender el efecto del tiempo en la inversión a largo plazo.',
    'Resolver ejercicios de capitalización compuesta.'],
 p=('Inviertes 5.000 € al 3 % anual durante 10 años, reinvirtiendo los intereses.',
    ['Aplica la fórmula Cf = C × (1 + r)ⁿ.',
     'Cf = 5.000 × 1,03¹⁰ = 5.000 × 1,3439 ≈ 6.719,58 €.',
     'Intereses ganados: unos 1.719,58 €, frente a 1.500 € con interés simple.']),
 l=['Es una simulación con un tipo constante. En inversiones reales la rentabilidad varía, puede ser negativa y no está garantizada. No es asesoramiento financiero.',
    'No descuenta la inflación ni los impuestos, que reducen la rentabilidad real.'],
 f=[('¿Qué es la regla del 72?', 'Un truco para estimar en cuántos años se duplica un capital: divide 72 entre el interés. Al 3 %, unos 24 años.'),
    ('¿Importa la frecuencia de capitalización?', 'Sí: capitalizar mensualmente da algo más que anualmente con el mismo tipo nominal.')])

A['prestamo'] = dict(
 u=['Saber qué cuota mensual pagarías por un préstamo personal o de un coche.',
    'Comparar cuánto pagas en total en intereses según el plazo.',
    'Comprobar la cuota que te ofrece un banco antes de firmar.'],
 p=('Préstamo de 10.000 € a 5 años con un TIN del 5 %.',
    ['Interés mensual: 5 % ÷ 12 ≈ 0,4167 %. Número de cuotas: 60.',
     'Fórmula del sistema francés: cuota = C × i ÷ (1 − (1 + i)⁻ⁿ).',
     'Cuota ≈ 10.000 × 0,004167 ÷ 0,2208 ≈ 188,71 € al mes.',
     'Total pagado: 188,71 × 60 ≈ 11.322,60 €, de los que unos 1.322,60 € son intereses.']),
 l=['El cálculo usa el TIN. Las comisiones de apertura, los seguros vinculados y otros gastos no se incluyen; por eso la TAE de la oferta suele ser mayor.',
    'Es orientativo y no sustituye la información precontractual que el banco está obligado a darte. No es asesoramiento financiero.'],
 f=[('¿Qué es el sistema francés?', 'El método de amortización más habitual en España: la cuota es siempre la misma y, al principio, la mayor parte son intereses.'),
    ('¿Me conviene un plazo más largo?', 'La cuota baja, pero pagas más intereses en total.')])

A['potencias'] = dict(
 u=['Comprobar operaciones con potencias de los ejercicios de matemáticas.',
    'Calcular potencias de 2 en informática (memoria, direcciones, combinaciones).',
    'Trabajar con notación científica en física y química.'],
 p=('Calcula 2¹⁰, (−3)³ y 2⁻³.',
    ['2¹⁰ = 2 multiplicado por sí mismo 10 veces = 1.024.',
     '(−3)³ = (−3) × (−3) × (−3) = −27: una base negativa con exponente impar da un resultado negativo.',
     '2⁻³ = 1 ÷ 2³ = 1 ÷ 8 = 0,125.']),
 l=['Los números muy grandes se muestran en notación científica o pierden precisión, porque el navegador trabaja con unos 15–16 dígitos significativos.',
    'Las bases negativas con exponentes decimales (como (−8)^0,5) no tienen resultado real.'],
 f=[('¿Por qué cualquier número elevado a 0 es 1?', 'Por las propiedades de las potencias: aⁿ ÷ aⁿ = aⁿ⁻ⁿ = a⁰, y cualquier número (salvo 0) dividido entre sí mismo es 1.'),
    ('¿No es lo mismo −3² que (−3)²?', 'No: −3² = −9, porque la potencia se calcula antes que el signo, y (−3)² = 9.')])

A['mcd-mcm'] = dict(
 u=['Simplificar fracciones dividiendo entre el MCD.',
    'Sumar fracciones con distinto denominador usando el MCM.',
    'Resolver problemas como «cada cuántos días coinciden dos autobuses».'],
 p=('Calcula el MCD y el MCM de 48 y 180.',
    ['Descompón en factores primos: 48 = 2⁴ × 3 y 180 = 2² × 3² × 5.',
     'MCD: factores comunes con el menor exponente = 2² × 3 = 12.',
     'MCM: todos los factores con el mayor exponente = 2⁴ × 3² × 5 = 720.',
     'Comprobación: 48 × 180 = 8.640 = 12 × 720.']),
 l=['La comprobación MCD × MCM = a × b solo funciona con dos números, no con tres o más.',
    'La herramienta trabaja con enteros positivos.'],
 f=[('¿Qué es el algoritmo de Euclides?', 'Un método rápido para el MCD: se divide el mayor entre el menor y se repite con el divisor y el resto hasta que el resto es 0. El último divisor es el MCD.'),
    ('¿Cuándo uso el MCM en un problema?', 'Cuando buscas cuándo vuelven a coincidir dos ciclos: dos luces que parpadean cada 6 y cada 8 segundos coinciden cada 24.')])

A['bmi'] = dict(
 u=['Hacerte una idea orientativa de si tu peso está en un rango saludable.',
    'Resolver ejercicios de educación física o biología sobre el IMC.',
    'Seguir la evolución del peso a lo largo del tiempo.'],
 p=('Una persona pesa 70 kg y mide 1,75 m.',
    ['Eleva la altura al cuadrado: 1,75 × 1,75 = 3,0625.',
     'Divide el peso entre ese valor: 70 ÷ 3,0625 ≈ 22,9.',
     'Según la clasificación de la OMS para adultos (18,5–24,9 es peso normal), está en el rango normal.']),
 l=['El IMC no distingue entre músculo y grasa: una persona muy musculada puede salir con «sobrepeso» estando sana. Tampoco tiene en cuenta la edad ni el sexo.',
    'En menores de 18 años se usan tablas de percentiles por edad, no estos rangos. El IMC es un indicador orientativo, no un diagnóstico: ante cualquier duda, consulta a un profesional sanitario.'],
 f=[('¿Cuáles son los rangos de la OMS?', 'En adultos: menos de 18,5, bajo peso; 18,5–24,9, normal; 25–29,9, sobrepeso; 30 o más, obesidad.'),
    ('¿La altura va en centímetros?', 'En la fórmula va en metros. Si la tienes en centímetros, divide entre 100.')])

A['edad'] = dict(
 u=['Saber la edad exacta en años, meses y días para un formulario.',
    'Calcular la edad que tendrá alguien en una fecha futura, por ejemplo para una inscripción.',
    'Comprobar si alguien ha cumplido la mayoría de edad en una fecha concreta.'],
 p=('¿Cuántos años tiene el 8 de diciembre de 2026 alguien nacido el 15 de marzo de 2008?',
    ['Resta los años: 2026 − 2008 = 18.',
     'Comprueba si ya ha pasado el cumpleaños: el 15 de marzo es anterior al 8 de diciembre, así que sí.',
     'Resultado: 18 años cumplidos.']),
 l=['Los nacidos un 29 de febrero celebran el cumpleaños los años no bisiestos el 28 de febrero o el 1 de marzo, según el criterio que se use. Para un trámite oficial, comprueba qué criterio aplica.',
    'La herramienta usa la fecha de tu dispositivo como «hoy». Si está mal configurada, el resultado también lo estará.'],
 f=[('¿Cuántos días he vivido?', 'Usa la calculadora de diferencia entre fechas con tu fecha de nacimiento y la de hoy.'),
    ('¿Se cuenta el día del cumpleaños?', 'Sí: el mismo día del cumpleaños ya se ha cumplido el año.')])

A['calculadora-tiempo-estudio'] = dict(
 u=['Organizar una tarde de estudio en bloques con descansos.',
    'Repartir el temario de un examen entre los días que quedan.',
    'Aplicar técnicas como la Pomodoro sin hacer cuentas.'],
 p=('Tienes 3 horas (180 minutos) y quieres repartirlas en 3 bloques.',
    ['Escribe «180 3» en la herramienta: minutos totales y número de bloques.',
     'La herramienta divide el tiempo: 180 ÷ 3 = 60 minutos por bloque, sin minutos sobrantes.',
     'Dentro de cada bloque de 60 minutos, estudia unos 50 y descansa 10, como recomienda la propia herramienta.']),
 l=['La duración ideal de los bloques depende de cada persona y de la tarea: 25 minutos (Pomodoro) funcionan bien para empezar, y 45–50 para tareas que exigen concentración larga.',
    'Planificar el tiempo no garantiza el rendimiento: cambiar de tarea, dormir poco o estudiar con el móvil al lado lo reducen mucho.'],
 f=[('¿Qué hago en los descansos?', 'Levántate, bebe agua y evita las pantallas. Así el descanso es real.'),
    ('¿Cuántas horas al día puedo estudiar?', 'Depende de la persona, pero más de 6–8 horas de estudio intenso suele rendir poco. Es mejor repartirlo en varios días.')])
