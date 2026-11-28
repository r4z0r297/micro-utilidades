T = {}

T['porcentaje'] = dict(
 kicker='Calculadoras · Porcentajes',
 desc='Calcula el porcentaje de una cantidad (X % de Y). Fórmula, ejemplos y cómo calcular aumentos, rebajas y porcentajes inversos.',
 h2='Cómo calcular el porcentaje de una cantidad',
 intro=['Introduce un porcentaje y una cantidad para saber cuánto representa: el 20 % de 150, el 7 % de comisión de una venta o el 15 % de una nota.'],
 how=['La fórmula es <code>resultado = cantidad × porcentaje / 100</code>. El 20 % de 150 es 150 × 20 / 100 = 30.',
      'Otros cálculos frecuentes con el mismo resultado: para <strong>aumentar</strong> un 20 % suma el resultado (150 + 30 = 180), y para <strong>rebajar</strong> un 20 % réstalo (150 − 30 = 120). Para saber qué porcentaje es A de B, calcula A / B × 100.'],
 ex=[('20 % de 150','30'),('10 % de 85','8,5'),('7 % de 1.200','84'),('150 % de 40','60'),('0,5 % de 10.000','50'),('¿Qué % es 45 de 60?','45 / 60 × 100 = 75 %')],
 tips=['Un porcentaje mayor de 100 da un resultado mayor que la cantidad original: el 150 % de 40 es 60.','Subir un 10 % y después bajar un 10 % no te deja igual: 100 → 110 → 99.','Para precios con impuestos usa la calculadora de IVA, y para rebajas la de descuentos.'],
 faq=[('¿Cómo calculo un porcentaje de cabeza?','El 10 % se obtiene moviendo la coma un lugar a la izquierda. A partir de ahí, el 5 % es la mitad y el 20 % el doble.'),('¿Qué diferencia hay entre «puntos porcentuales» y «por ciento»?','Pasar del 10 % al 12 % es subir 2 puntos porcentuales, pero supone un aumento del 20 % respecto al valor inicial.')],
 rel=['descuento','iva','regla-tres'])

T['iva'] = dict(
 kicker='Calculadoras · Impuestos',
 desc='Calcula el IVA y el precio final de un importe. Tipos de IVA en España (21 %, 10 %, 4 %) y cómo quitar el IVA a un precio.',
 h2='Calcular el IVA y el precio con IVA incluido',
 intro=['Introduce la base imponible (precio sin IVA) y el tipo aplicable. La herramienta muestra la cuota de IVA y el total que pagaría el cliente.'],
 how=['<code>IVA = base × tipo / 100</code> y <code>total = base + IVA</code>. Con una base de 100 € y un IVA del 21 %, la cuota es de 21 € y el total de 121 €.',
      'Para hacer lo contrario, <strong>quitar el IVA</strong> a un precio final, divide entre (1 + tipo/100): 121 € / 1,21 = 100 €. Un error frecuente es restar el 21 % al total, que daría 95,59 €.'],
 ex=[('100 € al 21 %','IVA 21 € · total 121 €'),('250 € al 21 %','IVA 52,50 € · total 302,50 €'),('80 € al 10 %','IVA 8 € · total 88 €'),('20 € al 4 %','IVA 0,80 € · total 20,80 €'),('Quitar IVA a 60,50 €','60,50 / 1,21 = 50 € de base')],
 tips=['En España el tipo general es del 21 %, el reducido del 10 % (hostelería, transporte…) y el superreducido del 4 % (pan, libros, medicamentos…). Comprueba siempre el tipo vigente para tu producto.','En Canarias no se aplica el IVA sino el IGIC, con tipos distintos (el general es del 7 %).','Si a la vez hay un descuento, usa la calculadora de descuento e IVA: el descuento se aplica antes del impuesto.'],
 faq=[('¿El IVA se calcula sobre el precio con descuento?','Sí. El IVA se aplica sobre la base imponible final, es decir, después de los descuentos comerciales.'),('¿Cómo sé cuánto IVA lleva un ticket?','Divide el total entre 1,21 (o el tipo que corresponda) para obtener la base. La diferencia con el total es el IVA.')],
 rel=['calculadora-descuento','porcentaje','descuento'])

T['descuento'] = dict(
 kicker='Calculadoras · Compras',
 desc='Calcula el precio final y el ahorro de un descuento. Ejemplos de rebajas, descuentos encadenados y ofertas 3x2.',
 h2='Calcular el precio con descuento',
 intro=['Indica el precio original y el porcentaje de rebaja. Verás cuánto te ahorras y cuánto pagas al final.'],
 how=['<code>ahorro = precio × descuento / 100</code> y <code>precio final = precio − ahorro</code>. Una camiseta de 40 € con un 25 % de descuento cuesta 30 €.',
      '<strong>Descuentos encadenados:</strong> un 20 % más un 10 % adicional no equivale a un 30 %. Se aplican uno detrás de otro: 100 → 80 → 72 €, es decir, un 28 % en total.'],
 ex=[('100 € −20 %','pagas 80 € · ahorras 20 €'),('40 € −25 %','pagas 30 € · ahorras 10 €'),('59,99 € −15 %','pagas 50,99 € · ahorras 9,00 €'),('1.200 € −8 %','pagas 1.104 € · ahorras 96 €'),('3x2 (equivale a)','un 33,3 % por unidad')],
 tips=['Para un descuento encadenado, calcula el primero, toma el resultado como nuevo precio y aplica el segundo.','Un «segunda unidad al 50 %» equivale a un 25 % de descuento sobre las dos unidades.','Si el precio no incluye IVA, usa la calculadora de descuento e IVA.'],
 faq=[('¿Cómo sé qué porcentaje me han descontado?','Divide el ahorro entre el precio original y multiplica por 100: (50 − 40) / 50 × 100 = 20 %.'),('¿Un 50 % + 50 % es gratis?','No. Aplicados en cadena dan un 75 % de descuento: 100 → 50 → 25.')],
 rel=['calculadora-descuento','porcentaje','iva'])

T['calculadora-descuento'] = dict(
 kicker='Calculadoras · Compras',
 desc='Aplica un descuento y después el IVA para obtener el precio final de una factura o presupuesto. Orden correcto del cálculo.',
 h2='Precio final con descuento e IVA',
 intro=['Pensada para presupuestos y facturas: escribe precio, descuento e IVA (por ejemplo <code>100 20 21</code>) y obtienes la base con descuento, la cuota de IVA y el total. Si no indicas IVA, se usa el 21 %.'],
 how=['El orden correcto es: primero el descuento sobre la base y después el IVA sobre el importe rebajado.',
      '<code>base = precio × (1 − descuento/100)</code>, <code>IVA = base × tipo/100</code> y <code>total = base + IVA</code>. Con 100 €, un 20 % y un 21 %: base 80 €, IVA 16,80 € y total 96,80 €.'],
 ex=[('100 20 21','base 80 € · IVA 16,80 € · total 96,80 €'),('250 10 21','base 225 € · IVA 47,25 € · total 272,25 €'),('80 15 10','base 68 € · IVA 6,80 € · total 74,80 €'),('500 0 21','base 500 € · IVA 105 € · total 605 €'),('40 50 4','base 20 € · IVA 0,80 € · total 20,80 €')],
 ex_head=('Precio, % descuento, % IVA','Resultado'),
 tips=['Separa los tres números con espacios. Usa punto como separador decimal (59.90).','Aplicar el IVA antes o después da el mismo total, pero en la factura el descuento debe figurar antes del impuesto.','Si solo te interesa la rebaja, usa la calculadora de descuentos.'],
 faq=[('¿Por qué el total no es el 80 % de 121 €?','Sí lo es: 121 × 0,8 = 96,80 €. El resultado coincide, pero la factura debe mostrar la base rebajada y el IVA por separado.'),('¿Puedo usar otro tipo de IVA?','Sí. Escribe el tipo como tercer número, por ejemplo 10 o 4.')],
 rel=['descuento','iva','porcentaje'])

T['propina'] = dict(
 kicker='Calculadoras · Día a día',
 desc='Calcula la propina, el total de la cuenta y cuánto paga cada persona. Ejemplos y costumbres de propina por país.',
 h2='Calcular la propina y dividir la cuenta',
 intro=['Introduce el importe de la cuenta, el porcentaje de propina y el número de comensales. La herramienta reparte el total a partes iguales.'],
 how=['<code>propina = cuenta × % / 100</code>, <code>total = cuenta + propina</code> y <code>por persona = total / personas</code>. 50 € con un 10 % entre 2 personas: 5 € de propina, 55 € en total y 27,50 € cada uno.'],
 ex=[('50 €, 10 %, 2 personas','propina 5 € · 27,50 € por persona'),('84 €, 15 %, 4 personas','propina 12,60 € · 24,15 € por persona'),('120 €, 18 %, 3 personas','propina 21,60 € · 47,20 € por persona'),('35 €, 5 %, 1 persona','propina 1,75 € · 36,75 €')],
 tips=['En España la propina es voluntaria y suele rondar el 5–10 %. En EE. UU. lo habitual es el 15–20 %, porque forma parte del sueldo del personal.','En EE. UU. los precios de la carta no incluyen impuestos: calcula la propina sobre el subtotal.','Redondea el importe por persona hacia arriba para no quedarte corto al pagar en efectivo.'],
 faq=[('¿La propina se calcula con o sin IVA?','En España los precios ya llevan IVA y la propina se calcula sobre el total. En EE. UU. se suele calcular antes del impuesto.'),('¿Y si no todos han consumido lo mismo?','Esta herramienta reparte a partes iguales. Para pagar por consumo, calcula la propina de cada uno sobre su parte.')],
 rel=['porcentaje','descuento','regla-tres'])

T['calculadora-notas'] = dict(
 kicker='Calculadoras · Estudios',
 desc='Calcula la media aritmética de tus notas o de cualquier lista de números. Ejemplos, diferencias con la media ponderada y consejos.',
 h2='Calcular la media de tus notas',
 intro=['Escribe tus notas separadas por espacios o comas (por ejemplo <code>7 8,5 6 9</code>) y obtén la media aritmética. También sirve para cualquier lista de valores: gastos, tiempos o mediciones.'],
 how=['La media aritmética es la suma de los valores dividida entre cuántos hay: <code>media = (x₁ + x₂ + … + xₙ) / n</code>.',
      'Con 7, 8, 9 y 6: (7 + 8 + 9 + 6) / 4 = 30 / 4 = 7,5. Todas las notas cuentan lo mismo. Si cada examen tiene un peso distinto, necesitas la media ponderada.'],
 ex=[('7 8 9 6','7,50'),('5 5 10','6,67'),('4,5 6 7,25','5,92'),('10 9 8 7 6 5','7,50'),('3 9','6,00')],
 ex_head=('Notas','Media'),
 tips=['Usa punto o coma decimal, pero separa las notas con espacios para no confundirlas: «7.5 8» en lugar de «7,5,8».','La media se ve muy afectada por un valor extremo: un 0 entre varios nueves baja mucho el resultado.','Si tu profesor da porcentajes a cada parte (exámenes 60 %, prácticas 40 %), usa la media ponderada.'],
 faq=[('¿Cuántas notas puedo meter?','Las que necesites. La herramienta cuenta cuántos valores ha leído.'),('¿Redondea el resultado?','Muestra dos decimales. El redondeo oficial de tu centro puede ser distinto: consulta su normativa.')],
 rel=['media-ponderada','convertidor-notas','calculadora-tiempo-estudio'],
 guides=[('como-calcular-una-nota-final','Guía: cómo calcular una nota final')])

T['media-ponderada'] = dict(
 kicker='Calculadoras · Estudios',
 desc='Calcula la media ponderada de notas con su peso (por ejemplo 8,40 y 7,60). Fórmula, ejemplos de evaluación y nota final.',
 h2='Calcular una media ponderada',
 intro=['Cuando cada parte de una asignatura vale distinto (exámenes 60 %, prácticas 30 %, actitud 10 %), la media simple no sirve. Escribe una línea por nota con su peso, separados por coma: <code>8,60</code>.'],
 how=['<code>media ponderada = Σ(nota × peso) / Σ(pesos)</code>. Con 8 (peso 40) y 7 (peso 60): (8·40 + 7·60) / (40 + 60) = (320 + 420) / 100 = 7,4.',
      'Los pesos no tienen que sumar 100: también puedes usar créditos (6, 4.5, 3) o coeficientes (2, 1, 1). La fórmula normaliza dividiendo entre la suma de pesos.'],
 ex=[('8,40 / 7,60','7,40'),('6,30 / 9,70','8,10'),('5,50 / 7,30 / 10,20','6,60'),('7,6 / 9,3 (créditos)','7,67'),('4,60 / 10,40','6,40')],
 ex_head=('Nota,peso (una por línea)','Media'),
 tips=['Escribe cada par en su propia línea con el formato nota,peso. Usa punto para los decimales de la nota (7.5,40).','Antes de calcular, revisa si tu centro exige una nota mínima en cada parte. La media no lo tiene en cuenta.','Para saber qué nota necesitas en el último examen, prueba distintos valores en esa línea hasta llegar al 5.'],
 faq=[('¿Qué pasa si los pesos no suman 100?','No importa. El resultado es el mismo porque se divide entre la suma de los pesos.'),('¿Sirve para la nota media del expediente?','Sí: usa como peso los créditos de cada asignatura.')],
 rel=['calculadora-notas','convertidor-notas','porcentaje'],
 guides=[('como-calcular-una-nota-final','Guía: cómo calcular una nota final')])

T['convertidor-notas'] = dict(
 kicker='Calculadoras · Estudios',
 desc='Convierte una nota sobre 10 a sobre 100 y al revés. Equivalencias con suspenso, aprobado, notable y sobresaliente.',
 h2='Pasar una nota de 10 a 100 (y al revés)',
 intro=['Muchas plataformas educativas puntúan sobre 100 y las actas sobre 10. Escribe una nota y verás su equivalente en las dos escalas.'],
 how=['Si el número es 10 o menos, se interpreta como nota sobre 10 y se multiplica por 10. Si es mayor de 10, se toma como nota sobre 100 y se divide entre 10.',
      'Para otras escalas usa una regla de tres: un 18 sobre 20 equivale a 18 / 20 × 10 = 9 sobre 10.'],
 ex=[('8,5','85 sobre 100'),('72','7,2 sobre 10'),('5','50 sobre 100'),('93','9,3 sobre 10'),('6,25','63 sobre 100 (redondeado)')],
 ex_head=('Nota','Equivalente'),
 tips=['En España, sobre 10: 0–4,9 suspenso, 5–6,9 aprobado, 7–8,9 notable y 9–10 sobresaliente.','Una nota de exactamente 10 se interpreta como sobre 10. Para pasar «10 sobre 100», el resultado es 1 sobre 10.','La nota sobre 100 se redondea a entero.'],
 faq=[('¿Cómo convierto una nota sobre 20?','Divide entre 20 y multiplica por 10, o usa la herramienta de regla de tres.'),('¿Un 4,95 es aprobado?','Depende de la normativa de redondeo de tu centro. Matemáticamente, 4,95 redondeado a una cifra es 5,0.')],
 rel=['calculadora-notas','media-ponderada','regla-tres'])

T['regla-tres'] = dict(
 kicker='Calculadoras · Matemáticas',
 desc='Resuelve una regla de tres directa: si A es a B, ¿cuánto es C? Fórmula, ejemplos de recetas, precios y escalas.',
 h2='Resolver una regla de tres directa',
 intro=['Si conoces una relación (A corresponde a B) y quieres saber qué corresponde a C, la regla de tres directa te da la respuesta. Introduce A, B y C.'],
 how=['Se plantea como una proporción: <code>A → B</code> y <code>C → x</code>, de donde <code>x = B × C / A</code>.',
      'Ejemplo: si 2 kg de naranjas cuestan 5 €, 10 kg cuestan 5 × 10 / 2 = 25 €. Solo vale cuando las dos magnitudes crecen a la vez (proporcionalidad directa).'],
 ex=[('2 → 5, 10 → x','25'),('4 personas → 300 g, 6 → x','450 g'),('100 km → 6,5 L, 350 km → x','22,75 L'),('3 h → 180 km, 5 h → x','300 km'),('18 sobre 20 → x sobre 10','9')],
 ex_head=('Planteamiento','Resultado'),
 tips=['A no puede ser 0: sería dividir entre cero.','En la regla de tres <strong>inversa</strong> (más obreros, menos días) la fórmula cambia a x = A × B / C. Esta herramienta resuelve la directa.','Comprueba que las unidades de A y C sean las mismas (los dos en kg, los dos en horas…).'],
 faq=[('¿Cómo sé si es directa o inversa?','Si al aumentar una magnitud la otra también aumenta, es directa. Si una aumenta y la otra disminuye, es inversa.'),('¿Sirve para porcentajes?','Sí: 100 → total, X → parte. Aun así, la calculadora de porcentajes es más directa.')],
 rel=['porcentaje','conversion-fraccion','convertidor-notas'])

T['interes-simple'] = dict(
 kicker='Calculadoras · Finanzas',
 desc='Calcula el interés simple de un capital: I = C × r × t. Ejemplos, diferencia con el interés compuesto y uso real.',
 h2='Calcular el interés simple',
 intro=['El interés simple se calcula siempre sobre el capital inicial, sin reinvertir los intereses. Introduce el capital, el tipo anual y el tiempo en años.'],
 how=['<code>interés = C × r/100 × t</code> y <code>capital final = C + interés</code>. 1.000 € al 5 % durante 2 años generan 1.000 × 0,05 × 2 = 100 € de interés, con un total de 1.100 €.',
      'Si el plazo está en meses, divídelo entre 12: 18 meses son 1,5 años.'],
 ex=[('1.000 €, 5 %, 2 años','interés 100 € · total 1.100 €'),('5.000 €, 3 %, 1 año','interés 150 € · total 5.150 €'),('2.000 €, 4 %, 6 meses (0,5)','interés 40 € · total 2.040 €'),('10.000 €, 2,5 %, 3 años','interés 750 € · total 10.750 €')],
 tips=['El interés simple crece de forma lineal: cada año genera lo mismo.','Los depósitos y préstamos reales suelen usar interés compuesto. Compara los dos resultados con la calculadora de interés compuesto.','Este cálculo no tiene en cuenta impuestos ni comisiones.'],
 faq=[('¿Dónde se usa el interés simple?','En operaciones a corto plazo, algunos pagarés y en ejercicios de matemáticas financieras básicas.'),('¿Por qué sale menos que con el compuesto?','Porque los intereses no generan a su vez nuevos intereses.')],
 rel=['interes-compuesto','prestamo','porcentaje'])

T['interes-compuesto'] = dict(
 kicker='Calculadoras · Finanzas',
 desc='Calcula el capital final con interés compuesto: C × (1 + r)ⁿ. Ejemplos a 1, 10 y 30 periodos y la regla del 72.',
 h2='Calcular el interés compuesto',
 intro=['Con interés compuesto, los intereses de cada periodo se suman al capital y generan intereses en el siguiente. Introduce el capital, la tasa por periodo y el número de periodos.'],
 how=['<code>capital final = C × (1 + r/100)ⁿ</code>. 1.000 € al 5 % durante 2 periodos: 1.000 × 1,05² = 1.102,50 €. Son 2,50 € más que con interés simple, y la diferencia crece mucho con el tiempo.',
      '<strong>Regla del 72:</strong> divide 72 entre la tasa para saber, de forma aproximada, en cuántos periodos se duplica el capital. Al 6 %, unos 12 años.'],
 ex=[('1.000 €, 5 %, 2','1.102,50 €'),('1.000 €, 5 %, 10','1.628,89 €'),('1.000 €, 5 %, 30','4.321,94 €'),('10.000 €, 3 %, 5','11.592,74 €'),('500 €, 7 %, 20','1.934,84 €')],
 ex_head=('Capital, tasa, periodos','Capital final'),
 tips=['La tasa y los periodos deben estar en la misma unidad: si capitalizas mensualmente, usa la tasa mensual (anual / 12) y el número de meses.','No incluye aportaciones periódicas, inflación ni impuestos.','Úsalo para comparar escenarios, no como una previsión de rentabilidad.'],
 faq=[('¿Qué es la TAE?','Es el tipo anual equivalente si los intereses se capitalizan varias veces al año. Sirve para comparar productos con frecuencias distintas.'),('¿Esto es asesoramiento financiero?','No. Es un cálculo matemático orientativo.')],
 rel=['interes-simple','prestamo','porcentaje'])

T['prestamo'] = dict(
 kicker='Calculadoras · Finanzas',
 desc='Calcula la cuota mensual de un préstamo con el sistema francés y el total pagado. Ejemplos de préstamo personal y de coche.',
 h2='Calcular la cuota mensual de un préstamo',
 intro=['Indica el importe, el interés nominal anual y el plazo en meses. La herramienta estima la cuota fija mensual y lo que pagarás en total.'],
 how=['Usa el <strong>sistema francés</strong> (cuota constante), el más habitual en España: <code>cuota = P × i / (1 − (1 + i)^−n)</code>, donde i es el interés mensual (anual / 12 / 100) y n el número de meses.',
      'Ejemplo: 10.000 € al 5 % a 36 meses → i = 0,004167 y una cuota de 299,71 €. En total pagas 10.789,56 €, de los que 789,56 € son intereses.'],
 ex=[('10.000 €, 5 %, 36 meses','cuota 299,71 € · total 10.789,56 €'),('20.000 €, 7 %, 60 meses','cuota 396,02 € · total 23.761,20 €'),('5.000 €, 9 %, 24 meses','cuota 228,42 € · total 5.482,08 €'),('3.000 €, 0 %, 12 meses','cuota 250 € · total 3.000 €')],
 tips=['Introduce el TIN (tipo nominal), no la TAE. La TAE incluye comisiones y sale algo más alta.','Alargar el plazo baja la cuota, pero aumenta los intereses totales.','El cálculo no incluye seguros vinculados, comisiones de apertura ni impuestos.'],
 faq=[('¿Qué diferencia hay entre TIN y TAE?','El TIN es el interés puro. La TAE añade comisiones y la frecuencia de pago, por eso sirve para comparar ofertas.'),('¿Vale para hipotecas?','Sí para hipotecas a tipo fijo. Introduce el plazo en meses: 25 años son 300.')],
 rel=['interes-compuesto','interes-simple','porcentaje'])

T['potencias'] = dict(
 kicker='Calculadoras · Matemáticas',
 desc='Calcula potencias a partir de base y exponente, incluidos exponentes negativos y decimales. Propiedades y ejemplos.',
 h2='Calcular una potencia',
 intro=['Introduce la base y el exponente para obtener el resultado. Sirve para deberes, para potencias de 2 en informática o para comprobar notación científica.'],
 how=['Una potencia <code>aⁿ</code> multiplica la base a por sí misma n veces: 2⁸ = 2·2·2·2·2·2·2·2 = 256.',
      'Casos especiales: a⁰ = 1, un exponente negativo es el inverso (2⁻³ = 1/8 = 0,125) y un exponente fraccionario es una raíz (9^0,5 = 3).'],
 ex=[('2 ^ 8','256'),('10 ^ 6','1.000.000'),('3 ^ 4','81'),('2 ^ -3','0,125'),('9 ^ 0,5','3 (raíz cuadrada)'),('1,05 ^ 10','1,6289')],
 ex_head=('Base ^ exponente','Resultado'),
 tips=['Las potencias de 2 aparecen sin parar en informática: 2¹⁰ = 1024 bytes es un KiB y 2³² son las direcciones IPv4 posibles.','Para números muy grandes el resultado puede mostrarse en notación científica (1e+21).','Una base negativa con exponente decimal no tiene resultado real.'],
 faq=[('¿Cuánto es cualquier número elevado a 0?','1, salvo el caso 0⁰, que en matemáticas se trata aparte.'),('¿Cómo calculo una raíz cúbica?','Eleva a 1/3: 27^(0,3333) ≈ 3.')],
 rel=['decimal-binario','interes-compuesto','mcd-mcm'])

T['mcd-mcm'] = dict(
 kicker='Calculadoras · Matemáticas',
 desc='Calcula el máximo común divisor (MCD) y el mínimo común múltiplo (MCM) de dos números con el algoritmo de Euclides.',
 h2='Calcular el MCD y el MCM de dos números',
 intro=['Introduce dos enteros y obtén a la vez su máximo común divisor y su mínimo común múltiplo. Es muy útil para simplificar fracciones o sumar fracciones con distinto denominador.'],
 how=['El MCD se calcula con el <strong>algoritmo de Euclides</strong>: divide el mayor entre el menor y sustituye el par por (menor, resto) hasta que el resto sea 0. Con 24 y 18: 24 mod 18 = 6, 18 mod 6 = 0 → MCD = 6.',
      'El MCM se obtiene a partir del MCD: <code>MCM = a × b / MCD</code>. 24 × 18 / 6 = 72.'],
 ex=[('24 y 18','MCD 6 · MCM 72'),('12 y 8','MCD 4 · MCM 24'),('17 y 5','MCD 1 · MCM 85'),('100 y 75','MCD 25 · MCM 300'),('36 y 48','MCD 12 · MCM 144')],
 ex_head=('Números','Resultado'),
 tips=['Si el MCD es 1, los números son primos entre sí.','Para sumar 1/24 + 1/18 usa el MCM como denominador común: 3/72 + 4/72 = 7/72.','Para simplificar una fracción directamente usa el conversor de fracciones.'],
 faq=[('¿Para qué sirve el MCM en la vida real?','Para problemas de coincidencias: dos autobuses que pasan cada 12 y 18 minutos coinciden cada 36 minutos.'),('¿Admite más de dos números?','Esta herramienta trabaja con dos. Para tres, calcula primero el de dos y después combina el resultado con el tercero.')],
 rel=['conversion-fraccion','potencias','regla-tres'])

T['bmi'] = dict(
 kicker='Calculadoras · Salud',
 desc='Calcula el índice de masa corporal (IMC) con peso en kg y altura en metros. Rangos de la OMS y limitaciones del IMC.',
 h2='Calcular el índice de masa corporal (IMC)',
 intro=['El IMC relaciona peso y altura para dar una cifra orientativa. Introduce el peso en kilogramos y la altura en metros (por ejemplo, 1.75).'],
 how=['<code>IMC = peso / altura²</code>. Una persona de 70 kg y 1,75 m tiene un IMC de 70 / (1,75 × 1,75) = 22,86.',
      'Clasificación de la OMS para adultos: menos de 18,5 es bajo peso, de 18,5 a 24,9 peso normal, de 25 a 29,9 sobrepeso y 30 o más obesidad.'],
 ex=[('70 kg, 1,75 m','22,86'),('55 kg, 1,68 m','19,49'),('90 kg, 1,80 m','27,78'),('110 kg, 1,72 m','37,18'),('48 kg, 1,65 m','17,63')],
 ex_head=('Peso, altura','IMC'),
 tips=['La altura va en metros: 175 cm se escriben 1.75.','El IMC no distingue entre músculo y grasa, así que una persona muy musculada puede salir con «sobrepeso».','No es válido para niños, adolescentes ni embarazadas, que usan tablas específicas.'],
 faq=[('¿El IMC es un diagnóstico?','No. Es un indicador orientativo de población. Para una valoración personal, consulta con un profesional sanitario.'),('¿Cómo paso mi peso de libras?','Usa el conversor de libras a kilogramos antes de calcular.')],
 rel=['libras-kg','edad','pies-metros'])

T['edad'] = dict(
 kicker='Calculadoras · Fechas',
 desc='Calcula tu edad exacta en años a partir de la fecha de nacimiento, teniendo en cuenta si ya has cumplido este año.',
 h2='Calcular la edad a partir de la fecha de nacimiento',
 intro=['Introduce una fecha de nacimiento en formato AAAA-MM-DD y obtén la edad en años cumplidos a día de hoy. Es útil para formularios, requisitos de edad o simple curiosidad.'],
 how=['Se resta el año de nacimiento al año actual y, si todavía no se ha llegado al día y mes del cumpleaños, se resta uno más.',
      'Por ejemplo, alguien nacido el 15-12-2000 tiene 25 años el 28-11-2026, porque aún no ha cumplido los 26.'],
 ex=[('2000-01-01','26 años (a 28-11-2026)'),('2000-12-15','25 años (aún no ha cumplido)'),('2008-11-28','18 años (cumple hoy)'),('1990-06-30','36 años')],
 ex_head=('Nacimiento','Edad'),
 tips=['Usa el formato AAAA-MM-DD, por ejemplo 2004-03-09, para evitar confusiones entre día y mes.','Si naciste un 29 de febrero, en los años no bisiestos se cuenta el cumpleaños a partir del 1 de marzo.','Para saber los días exactos entre dos fechas usa la calculadora de diferencia de fechas.'],
 faq=[('¿Tiene en cuenta la hora de nacimiento?','No. Se calcula por días completos, que es como se cuenta la edad legal.'),('¿Se guarda mi fecha?','No. El cálculo se hace en tu navegador.')],
 rel=['diferencia-fechas','dia-semana','cuenta-regresiva'])

T['calculadora-tiempo-estudio'] = dict(
 kicker='Estudio · Productividad',
 desc='Reparte tu tiempo de estudio en bloques iguales con descansos. Ejemplos de sesiones de 2, 3 y 4 horas.',
 h2='Planificar una sesión de estudio por bloques',
 intro=['Escribe los minutos totales que tienes y en cuántos bloques quieres dividirlos (por ejemplo <code>180 4</code>). La herramienta calcula cuánto dura cada bloque y los minutos que sobran.'],
 how=['Divide el tiempo total entre el número de bloques y redondea hacia abajo. El resto queda libre para repasar o descansar más.',
      'Ejemplo: 180 minutos en 4 bloques son 45 minutos por bloque. Con descansos de 5–10 minutos entre bloques, la sesión real dura unos 3 h 20 min.'],
 ex=[('120 4','4 bloques de 30 min'),('180 4','4 bloques de 45 min'),('150 3','3 bloques de 50 min'),('100 3','3 bloques de 33 min · sobra 1 min'),('240 6','6 bloques de 40 min')],
 ex_head=('Minutos y bloques','Plan'),
 tips=['Bloques de entre 25 y 50 minutos suelen funcionar bien para mantener la concentración.','Asigna cada bloque a una tarea concreta («tema 3, ejercicios 1 a 10») en lugar de «estudiar».','Si prefieres bloques fijos de 25 minutos, prueba el temporizador Pomodoro.'],
 faq=[('¿Los descansos se incluyen en el total?','No. El total se reparte entre los bloques de estudio. Suma los descansos aparte.'),('¿Cuántos bloques debería hacer al día?','Depende de cada persona. Es mejor hacer pocos bloques bien aprovechados que muchos con distracciones.')],
 rel=['pomodoro','cronometro','calculadora-notas'])
