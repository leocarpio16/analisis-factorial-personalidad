# Guion · "No medimos la extraversión"

Video de **8:00** (16:9, 1920×1080), voz sintética en español de México, música ambiente.
Estilo del reel de referencia: órdenes cortas en segunda persona, cada idea termina en **"Eso es X"** y en ese momento aparece la palabra en serif itálica. La cadena va de lo pequeño a lo grande y regresa al inicio:

> una respuesta → una correlación → un factor latente → una carga → una rotación → el Big Five → … → una sola respuesta

Convenciones para el render:
- Cada escena es un bloque `### Ennn`. La narración va en las líneas que empiezan con `>`.
- `**palabra**` en la narración = palabra clave que aparece en pantalla (serif itálica) cuando la voz la dice.
- Las cifras salen de `data/processed/resultados.json`.
- Los tiempos se calculan a ~145 palabras por minuto; el ensamblado final los ajusta con el audio real.

---

## 1 · Intro (0:00 – 0:30)

### E00 · Carátula (0:00 – 0:04)
Sin voz. Música entra.

### E01 · Una respuesta (0:04 – 0:30)
> Contesta esta pregunta: ¿eres el alma de la fiesta? Del uno al cinco.
> Ahora esta otra: ¿inicias conversaciones?
> Y una más: ¿te molesta ser el centro de atención?
> Si contestaste alto en la primera, casi seguro contestaste alto en las otras dos.
> No es casualidad. Algo dentro de ti contestó las tres.
> Hoy vamos a buscar ese algo en las respuestas de más de cuarenta mil personas.

---

## 2 · Cómo funciona el análisis factorial (0:30 – 3:00)

### E02 · Correlación (0:30 – 1:00)
> Pon a veinte mil personas a contestar cincuenta preguntas.
> Cada pregunta es un punto.
> Toma dos preguntas. Si quien contesta alto en una también contesta alto en la otra, esas dos suben y bajan juntas.
> Acércalas. Eso es una **correlación**.
> Haz lo mismo con las mil doscientas veinticinco parejas posibles.
> Y los cincuenta puntos ya no están revueltos: forman grupos.

### E03 · Factor latente (1:00 – 1:35)
> Ahora pregúntate: ¿por qué se juntan?
> Porque detrás de cada grupo hay algo que empuja todas las respuestas en la misma dirección.
> No lo ves. No lo preguntaste. Nadie lo midió. Pero ahí está.
> Eso es un **factor latente**.
> El modelo lo dice así: cada respuesta es una mezcla de unos pocos factores comunes, más una parte que es solo de esa pregunta.
> Las preguntas no hacen al factor. El factor hace a las preguntas.

### E04 · Carga (1:35 – 2:05)
> Cada pregunta depende de su factor en distinta medida.
> Dibuja una flecha desde el factor hasta la pregunta. Entre más larga, más depende.
> "Hablo con mucha gente en las fiestas": cero punto setenta y cuatro. Eso es una **carga**.
> Elévala al cuadrado y sabes qué parte de la respuesta viene de los factores: más o menos la mitad. Eso es la comunalidad.
> Lo que sobra es de la pregunta: su unicidad. Ahí caben los matices de cada frase y el error de quien contesta.

### E05 · Rotación (2:05 – 2:40)
> Para encontrar las cargas usé ejes principales: el algoritmo adivina qué parte de cada pregunta es común, calcula las cargas, corrige su adivinanza y repite hasta que ya no cambia.
> Pero los ejes que encuentra no apuntan a nada en especial.
> Así que gíralos. Gíralos hasta que cada eje pase justo por un grupo de preguntas.
> Eso es una **rotación**. No cambia lo que el modelo explica; solo lo hace legible.
> Y si dejas que los ejes no queden perpendiculares, los factores pueden correlacionarse.
> Eso es una rotación **oblicua**. La que usé se llama promax.

### E06 · No es componentes principales (2:40 – 3:00)
> Ojo: esto no es análisis de componentes principales.
> Componentes resume toda la varianza de las preguntas, incluido el ruido.
> El análisis factorial solo explica la parte que comparten.
> Busca la causa común, no el resumen.

---

## 3 · El proyecto paso a paso (3:00 – 7:30)

### E07 · Los datos (3:00 – 3:40)
> Mi proyecto pone a prueba la teoría más famosa de la personalidad: el **Big Five**.
> Cinco rasgos: extraversión, neuroticismo, amabilidad, responsabilidad y apertura.
> Usé dos bases públicas. Open Psychometrics: diecinueve mil setecientas personas, cincuenta preguntas, todas contestadas.
> Y SAPA: veintitrés mil personas, pero cada una contestó solo una parte.
> Revisando las claves, encontré algo importante: SAPA trae exactamente las mismas cincuenta preguntas.
> Mismas preguntas. Otras personas.

### E08 · Limpieza (3:40 – 4:10)
> Primero, limpiar.
> Dieciocho preguntas están redactadas al revés. "No hablo mucho" mide extraversión, pero al contrario.
> Así que las volteé: el cinco se vuelve uno, y el uno, cinco.
> En SAPA la escala va del uno al seis y el neuroticismo viene volteado, así que también lo alineé.
> Después quité a veintiséis personas que contestaron lo mismo en las cincuenta preguntas.
> Con preguntas al revés, eso solo pasa si no leíste.
> Quedaron diecinueve mil seiscientas noventa y dos personas.

### E09 · ¿Hay algo que buscar? (4:10 – 4:45)
> ¿Las preguntas se contestan en grupos? Mira la matriz de correlaciones. Cada punto es una pareja de preguntas.
> Cinco bloques.
> Las preguntas del mismo rasgo correlacionan cero punto treinta y cinco. Las de rasgos distintos, apenas cero punto cero nueve.
> La prueba de Bartlett descarta que no haya relación.
> Y el índice **KMO** compara las correlaciones con las parciales: cero punto noventa y uno.
> Maravilloso, según Kaiser. Sí hay algo que buscar.

### E10 · ¿Cuántos factores? (4:45 – 5:35)
> ¿Cuántos factores? Aquí los criterios se pelean.
> El codo de la gráfica dice cinco. La prueba MAP, seis. El análisis paralelo, siete. Kaiser, ocho.
> El análisis paralelo compara cada valor propio con el que daría el puro azar. Pero con veinte mil personas, hasta un detalle diminuto le gana al azar.
> Así que no me quedé con el número: miré qué eran los factores de más.
> El sexto juntaba preguntas redactadas al revés. No es un rasgo: es la forma de preguntar.
> El séptimo juntaba dos preguntas casi iguales sobre vocabulario.
> Son **artefactos** del cuestionario. Me quedé con cinco.

### E11 · Las cargas (5:35 – 6:15)
> Extraje cinco factores con ejes principales y los roté con promax.
> Y pasó esto: cada factor tomó exactamente las diez preguntas de un rasgo.
> Nadie le dijo al modelo qué preguntas iban juntas.
> Cuarenta y siete de cincuenta cargan arriba de cero punto cuarenta en su rasgo, y ninguna carga fuerte en otro.
> La más alta: "me identifico con lo que sienten los demás". Cero punto ochenta y dos.
> Las tres más débiles también caen en su rasgo, pero se reparten: "rara vez me siento triste" está redactada al revés, y "hago que la gente se sienta a gusto" tiene algo de extraversión.

### E12 · ¿Van de la mano? (6:15 – 6:40)
> ¿Los rasgos son independientes? No del todo.
> El neuroticismo va en contra de la extraversión y de la responsabilidad: menos cero punto treinta y uno.
> La amabilidad va de la mano con las dos.
> Están relacionados, pero son distintos. Por eso la rotación oblicua, aunque varimax da casi lo mismo.

### E13 · La prueba de fuego (6:40 – 7:30)
> Faltaba la prueba de fuego: SAPA.
> Cada persona contestó unas seis preguntas, así que cada correlación sale de un grupo distinto de unas quinientas personas.
> La matriz que resulta ni siquiera es válida: tiene valores propios negativos, como si alguna varianza fuera menor que cero.
> La suavicé, y ninguna correlación cambió más de dos centésimas.
> Aquí el KMO no sirve, porque necesita invertir una matriz casi singular. Pero sus correlaciones se parecen a las de la otra base en cero punto noventa y seis.
> Repetí todo. Ahora el codo y MAP coinciden en cinco. Cuarenta y nueve de cincuenta preguntas en su rasgo.
> Y la congruencia de **Tucker**, que compara las cargas de las dos muestras, dio entre cero punto noventa y ocho y cero punto noventa y nueve.
> Arriba de cero punto noventa y cinco, se consideran el mismo factor.
> Son los mismos cinco rasgos.

---

## 4 · Cierre (7:30 – 8:00)

### E14 · Remate (7:30 – 7:50)
Pantalla negra.
> Ojo con los límites: son voluntarios de internet, casi todos jóvenes, y las preguntas se diseñaron para encontrar estos cinco rasgos.
> Pero nadie ha visto nunca la extraversión. Nadie la ha pesado.
> No medimos la extraversión.
> La **inferimos**.

### E15 · Cierre circular (7:50 – 8:00)
> De cincuenta preguntas y cuarenta mil personas, salieron cinco rasgos.
> Y si lo desmontas entero, vuelves al principio.
> Una sola respuesta.
