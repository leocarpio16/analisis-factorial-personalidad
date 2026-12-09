// Proyecto final · Análisis factorial exploratorio de la personalidad
// Todos los números salen de doc.json, que escribe src/documento.py a partir de resultados.json.
// Compilar desde la raíz del repositorio:
//   typst compile --root . --font-path documento/fuentes documento/informe.typ documento/CarpioAngeles_Proyecto_AnalisisFactorial.pdf

#let d = json("doc.json")

// ------------------------------------------------------------------ paleta y fuentes
#let azul = rgb("#1f4e79")
#let naranja = rgb("#c55a11")
#let naranja-claro = rgb("#f2a35e")
#let tinta = rgb("#1c2733")
#let gris = rgb("#6b7785")
#let linea = rgb("#d5dee8")
#let fondo = rgb("#eef4fa")
#let durazno = rgb("#fdf3ea")
#let sans = "Inter"
#let serif = "Gelasio"
#let etiqueta = [ANÁLISIS MULTIVARIADO #h(0.5em)·#h(0.5em) PROYECTO FINAL]
#let alumno = "Leo Yahir Carpio Angeles"
#let meses = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
  "septiembre", "octubre", "noviembre", "diciembre")
#let hoy = datetime.today()
#let fecha = "9 de diciembre de 2026"

#set document(title: "Análisis factorial exploratorio de la personalidad", author: alumno)
#set text(lang: "es", region: "mx", font: serif, size: 10.5pt, fill: tinta)
#set par(justify: true, leading: 0.62em, spacing: 0.95em)
#set heading(numbering: "1.1")
#set list(marker: text(fill: naranja)[•], indent: 0.4em, body-indent: 0.55em)
#set enum(indent: 0.4em)

// ------------------------------------------------------------------ elementos de estilo
#let rh(t) = [#text(font: sans, weight: "semibold", size: 9.5pt, fill: azul)[#t.]#h(0.4em)]
#let etq(t) = text(font: sans, weight: "semibold", size: 7pt, tracking: 0.12em, fill: azul, upper(t))

#let nota(cuerpo) = block(breakable: false, width: 100%, fill: fondo, stroke: (left: 3pt + azul), radius: (right: 4pt),
  inset: (x: 13pt, y: 10pt), cuerpo)
#let clave(cuerpo) = block(breakable: false, width: 100%, fill: durazno, stroke: (left: 3pt + naranja), radius: (right: 4pt),
  inset: (x: 13pt, y: 10pt), cuerpo)

#show raw.where(block: false): it => box(fill: rgb("#eef1f5"), inset: (x: 3pt), outset: (y: 2.5pt),
  radius: 2pt, text(size: 8pt, fill: tinta, it))

#show math.equation.where(block: true): it => block(width: 100%, fill: fondo, stroke: 0.6pt + linea,
  radius: 3pt, inset: (x: 10pt, y: 9pt), it)

#show ref: it => text(fill: azul, it)
#show link: it => text(fill: azul, it)

// Tablas: encabezado azul, renglones alternados y bordes redondeados
#show table: set text(font: sans, size: 8pt)
#show table: set par(justify: false, leading: 0.5em)
#let tabla(columnas, encabezado, filas, alinear: auto, relleno: none, ancho: 100%, margen: 7pt) = block(
  width: ancho, radius: 4pt, stroke: 0.6pt + linea, clip: true, breakable: true,
  table(
    columns: columnas, stroke: none, inset: (x: margen, y: 4.6pt), align: alinear,
    fill: if relleno != none { relleno } else {
      (x, y) => if y == 0 { azul } else if calc.even(y) { fondo } else { white }
    },
    table.header(..encabezado.map(h => text(fill: white, weight: "semibold", h))),
    ..filas.flatten(),
  ))

#show figure.where(kind: table): set figure.caption(position: top)
#show figure: set block(spacing: 1.5em)
#show figure.where(kind: table): set block(breakable: true)
#show figure.caption: it => context {
  set align(left)
  set par(justify: false)
  set text(font: sans, size: 8.5pt, fill: tinta)
  text(weight: "semibold", fill: naranja)[#it.supplement #it.counter.display(it.numbering)]
  h(6pt)
  it.body
}

// Encabezados de sección
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(0.3em)
  block(below: 1.3em, {
    grid(columns: (auto, 1fr), column-gutter: 11pt, align: horizon,
      if it.numbering != none {
        box(fill: azul, radius: 3pt, inset: (x: 7.5pt, y: 5.5pt),
          text(font: sans, weight: "bold", fill: white, size: 15pt, counter(heading).display("1")))
      },
      text(font: "Inter Display", weight: "bold", size: 22pt, fill: azul, it.body))
    v(8pt)
    box(width: 100%, height: 2.4pt, {
      place(horizon, line(length: 100%, stroke: 0.6pt + linea))
      place(left + horizon, rect(width: 1.3in, height: 2.4pt, fill: naranja))
    })
  })
}
#show heading.where(level: 2): it => block(above: 1.5em, below: 0.85em, {
  set text(font: sans, weight: "semibold", size: 12pt)
  text(fill: naranja, counter(heading).display("1.1"))
  h(8pt)
  text(fill: azul, it.body)
})

#show heading.where(level: 3): it => block(above: 1.3em, below: 0.75em, {
  set text(font: sans, weight: "semibold", size: 10.5pt)
  text(fill: gris, counter(heading).display("1.1.1"))
  h(7pt)
  text(fill: azul, it.body)
})

// Encabezado y pie de página
#let encabezado = context {
  let aqui = here().page()
  let en-pagina = query(heading.where(level: 1)).filter(h => h.location().page() == aqui)
  let previos = query(selector(heading.where(level: 1)).before(here()))
  set text(font: sans, size: 7.5pt)
  grid(columns: (1fr, auto),
    text(fill: gris, tracking: 0.14em, etiqueta),
    if en-pagina.len() == 0 and previos.len() > 0 {
      let hd = previos.last()
      text(fill: azul, weight: "medium")[
        #if hd.numbering != none [#numbering("1", ..counter(heading).at(hd.location()))#h(6pt)]#hd.body]
    })
  v(-4pt)
  line(length: 100%, stroke: 0.6pt + linea)
}
#let pie = context {
  set text(font: sans, size: 8pt)
  line(length: 100%, stroke: 0.6pt + linea)
  v(-4pt)
  grid(columns: (1fr, auto), text(fill: gris, alumno),
    text(fill: azul, weight: "bold", size: 9pt, counter(page).display()))
}

// ------------------------------------------------------------------ portada
#page(paper: "us-letter", margin: 0pt, header: none, footer: none)[
  #place(top + left, rect(width: 100%, height: 7.65in,
    fill: gradient.linear(rgb("#1d4c78"), rgb("#12304f"), angle: -40deg)))
  #place(top + left, dy: 7.65in, rect(width: 100%, height: 0.085in, fill: naranja))
  #place(top + left, dx: 3.95in, dy: 1.92in, image("portada.svg", width: 4.2in))
  #place(top + left, dx: 0.94in, dy: 0.97in, grid(columns: (3pt, auto), column-gutter: 12pt,
    rect(width: 3pt, height: 0.76in, fill: naranja-claro),
    {
      set text(font: sans, fill: white)
      set par(spacing: 0.85em)
      text(weight: "semibold", size: 10pt)[Universidad Nacional Autónoma de México]
      parbreak()
      text(size: 9pt, fill: rgb("#c9d6e3"))[Facultad de Estudios Superiores Acatlán]
      parbreak()
      text(size: 9pt, fill: rgb("#c9d6e3"))[Licenciatura en Ciencia de Datos]
    }))
  #place(top + left, dx: 0.94in, dy: 4.25in,
    text(font: sans, weight: "semibold", size: 9.5pt, tracking: 0.14em, fill: naranja-claro, etiqueta))
  #place(top + left, dx: 0.94in, dy: 4.75in, block(width: 6.4in, {
    set par(justify: false, leading: 0.32em)
    text(font: "Inter Display", weight: "bold", size: 27pt, fill: white)[Análisis factorial exploratorio de la personalidad con datos de Open Psychometrics y SAPA-Project]
    v(14pt)
    set par(leading: 0.55em)
    text(font: sans, size: 12.5pt, fill: rgb("#c9d6e3"))[
      Ejes principales con rotación promax en #d.n_big5 y #d.n_sapa personas]
  }))
  #place(top + left, dx: 0.94in, dy: 8.78in, grid(columns: (2.5in, 1.85in, 2.27in), column-gutter: 0.12in,
    ..(("Alumno", alumno), ("Profesor", "Mahil Herrera"), ("Fecha", fecha)).map(((a, b)) => {
      line(length: 100%, stroke: 1pt + naranja)
      v(6pt)
      text(font: sans, size: 7pt, tracking: 0.12em, fill: gris, upper(a))
      v(4pt)
      text(font: sans, weight: "semibold", size: 11pt, fill: azul, b)
    })))
]

#set page(paper: "us-letter", margin: (x: 0.95in, top: 0.95in, bottom: 0.9in),
  header: encabezado, footer: pie, header-ascent: 35%, footer-descent: 35%)

// ------------------------------------------------------------------ índice
#block(below: 1.3em, {
  text(font: "Inter Display", weight: "bold", size: 22pt, fill: azul)[Índice]
  v(8pt)
  box(width: 100%, height: 2.4pt, {
    place(horizon, line(length: 100%, stroke: 0.6pt + linea))
    place(left + horizon, rect(width: 1.3in, height: 2.4pt, fill: naranja))
  })
})
#v(0.6em)
#context {
  set text(font: sans)
  for h in query(heading.where(outlined: true)).filter(h => h.level <= 2) {
    let num = numbering(h.numbering, ..counter(heading).at(h.location()))
    let pag = counter(page).at(h.location()).first()
    if h.level == 1 {
      v(9pt)
      grid(columns: (2.3em, 1fr, auto),
        text(size: 9.5pt, fill: naranja, weight: "semibold", num),
        link(h.location(), text(size: 9.5pt, fill: azul, weight: "semibold", h.body)),
        text(size: 9.5pt, fill: tinta, str(pag)))
    } else {
      v(3pt)
      grid(columns: (2.3em, 2.6em, 1fr, auto), [],
        text(size: 8.5pt, fill: gris, num),
        link(h.location(), text(size: 8.5pt, fill: tinta, h.body)),
        text(size: 8.5pt, fill: gris, str(pag)))
    }
  }
}

// Tabla de cargas: código, pregunta, cinco factores y comunalidad; en negritas |carga| >= 0.40
#let tabla-cargas(filas, marcas, h2: true) = {
  show table: set text(size: 7pt)
  tabla(
    if h2 { (0.45fr, 2.6fr, 0.62fr, 0.62fr, 0.62fr, 0.62fr, 0.62fr, 0.55fr) } else { (0.45fr, 2.6fr, 0.62fr, 0.62fr, 0.62fr, 0.62fr, 0.62fr) },
    ("", "Pregunta") + d.abrev + if h2 { ([$h^2$],) } else { () },
    filas.enumerate().map(((i, f)) => f.slice(0, if h2 { 8 } else { 7 }).enumerate().map(((j, c)) =>
      if j >= 2 and j <= 6 and marcas.at(i).at(j - 2) { text(weight: "bold", fill: azul, c) } else { c })),
    alinear: (left, left) + (right,) * 6, margen: 4.5pt)
}

// ================================================================== 1. objetivo
= Objetivo

#nota[
  #etq[Objetivo general]
  #v(2pt)
  Aplicar el análisis factorial a las respuestas de cuestionarios de personalidad para encontrar los rasgos ocultos (factores) que explican por qué ciertas preguntas se contestan de forma parecida, y comprobar si aparecen los cinco rasgos del modelo Big Five tanto en los datos de Open Psychometrics como en los del SAPA-Project.
]

Para cumplirlo planteamos cinco preguntas, que guían el análisis de la sección 5:

+ *¿Las preguntas se contestan en grupos?* Si alguien dice que es «el alma de la fiesta», ¿también tiende a decir que «inicia conversaciones»? ¿Esas coincidencias son tan fuertes que vale la pena buscar qué hay detrás?
+ *¿Cuántos rasgos ocultos hacen falta para explicar las respuestas?* ¿Los datos piden cinco, como dice la teoría, o más o menos?
+ *¿Esos rasgos son los del Big Five?* Si leemos qué preguntas se juntan en cada factor, ¿reconocemos la extraversión, el neuroticismo, la amabilidad, la responsabilidad y la apertura?
+ *¿Los rasgos son independientes o van de la mano?* Por ejemplo, ¿quien es más responsable también tiende a ser más amable?
+ *¿Aparecen los mismos rasgos con otras personas?* Si otras personas contestan las mismas preguntas, aunque cada una solo responda una parte, ¿encontramos los mismos cinco rasgos?

// ================================================================== 2. introducción
= Introducción

Para alcanzar el objetivo, el trabajo se hizo en siete etapas, que corresponden a las secciones del análisis:

+ *Revisión de los datos.* Descargamos las dos bases, comprobamos que usan las mismas 50 preguntas y las limpiamos: valores no válidos, personas que contestaron todo igual y estadística descriptiva.
+ *Cómo se acomodó la base.* Recodificamos las preguntas redactadas al revés y alineamos las dos escalas, para que en las dos bases todas las preguntas de un rasgo apunten en la misma dirección.
+ *Requisitos del análisis factorial.* Con la matriz de correlaciones, la prueba de esfericidad de Bartlett y el índice KMO revisamos si las preguntas están lo bastante relacionadas para buscar factores.
+ *Número de factores.* Comparamos cuatro criterios: el codo de la gráfica de sedimentación, el criterio de Kaiser, el análisis paralelo de Horn y la prueba MAP de Velicer. Además revisamos qué son los factores de más que piden algunos criterios.
+ *Estimación, rotación e interpretación.* Estimamos las cargas por ejes principales iterados, las rotamos con promax (oblicua) y con varimax (ortogonal) y les pusimos nombre.
+ *Correlaciones entre rasgos.* Con la matriz $Phi$ de la rotación oblicua vemos qué rasgos van de la mano.
+ *Replicación en SAPA.* Repetimos el análisis con otra muestra en la que cada persona contestó solo una parte de las preguntas, y comparamos los factores con el coeficiente de congruencia de Tucker.

Al final resumimos las conclusiones y las limitaciones. Todo el análisis se hizo en Python (versión #d.python). Las funciones clave (ejes principales, KMO, Bartlett, análisis paralelo, MAP, suavizado de matrices y congruencia) las programamos a mano siguiendo los apuntes. Para las rotaciones usamos el paquete factor_analyzer. El código está en un repositorio público y las líneas más importantes, en los anexos.

// ================================================================== 3. problemática
= Problemática

La personalidad no se puede medir de forma directa. No hay una regla para la extraversión ni una báscula para la responsabilidad. Lo que sí podemos hacer es preguntarle a las personas cosas concretas, como «inicio conversaciones» o «sigo un horario», y ver qué tanto están de acuerdo. El problema es que existen cientos de preguntas posibles y muchas se contestan de forma parecida. Quien dice que es «el alma de la fiesta» casi siempre dice también que «habla con mucha gente distinta en las fiestas». Si eso pasa, es razonable pensar que detrás de esas respuestas hay una misma característica oculta que las produce.

Desde los años treinta, la psicología ha usado el análisis factorial para encontrar esas características. Con el tiempo, investigadores que trabajaron con preguntas e idiomas distintos llegaron una y otra vez a cinco grandes rasgos, conocidos como el *Big Five* o modelo de los cinco factores (Goldberg, 1990, 1992; John y Srivastava, 1999):

- *Extraversión*: sociabilidad, energía y gusto por la compañía de otros.
- *Neuroticismo*: tendencia a sentir ansiedad, tristeza, irritación y cambios de humor. Su polo opuesto es la estabilidad emocional.
- *Amabilidad*: interés por los demás, empatía y trato cálido.
- *Responsabilidad*: orden, disciplina y cumplimiento de las obligaciones.
- *Apertura*: imaginación, interés por las ideas y gusto por lo intelectual.

Que un modelo aparezca en los estudios publicados no garantiza que aparezca en cualquier base de datos. Por eso en este proyecto lo ponemos a prueba con dos muestras grandes y públicas:

- *Open Psychometrics* (BIG5). #d.n_big5_crudo personas contestaron en línea, alrededor de 2012, un cuestionario de 50 preguntas: los marcadores del Big Five del International Personality Item Pool (IPIP; Goldberg, 1992). Cada pregunta se contesta en una escala de 1 («en desacuerdo») a 5 («de acuerdo»), y el 0 indica que no respondió.
- *SAPA-Project* (Condon y Revelle, 2015). #d.n_sapa_crudo personas contestaron en línea entre 2013 y 2014. El proyecto tiene 696 preguntas, pero a cada persona se le muestra solo una muestra aleatoria de ellas (*Synthetic Aperture Personality Assessment*). Por eso la base tiene muchos faltantes por diseño, completamente al azar. La escala va de 1 a 6.

Al revisar las claves de SAPA encontramos que, entre sus 696 preguntas, están *exactamente las mismas 50 preguntas* que en Open Psychometrics (la clave `IPIP50`). Las empatamos texto por texto. Eso convierte el problema en una replicación limpia: mismas preguntas, otras personas y otro formato de aplicación. La @tab-variables muestra las 50 preguntas, traducidas al español por nosotros.

#figure(
  {
    show table: set text(size: 7pt)
    tabla((0.5fr, 3.2fr, 0.45fr, 0.75fr, 0.65fr, 0.75fr, 0.75fr),
      ("Código", "Pregunta", "Clave", "Media BIG5", "D. E.", "Media SAPA", "n SAPA"),
      d.variables, alinear: (left, left, center, right, right, right, right), margen: 4.5pt)
  },
  caption: [Las 50 preguntas del IPIP Big Five. La clave «−» indica que la pregunta está redactada en contra del rasgo. Medias sin recodificar (BIG5 de 1 a 5; SAPA de 1 a 6)],
) <tab-variables>

#clave[
  #etq[Pregunta que queremos responder]
  #v(2pt)
  ¿Los cinco rasgos del Big Five son los factores que explican por qué las 50 preguntas se contestan de forma parecida, y aparecen igual en las dos muestras?
]

Los retos son cuatro: (i) 18 de las 50 preguntas están redactadas al revés y hay que voltearlas antes de analizar; (ii) las dos bases usan escalas distintas (1–5 y 1–6), y SAPA puntúa la *estabilidad* emocional en lugar del neuroticismo; (iii) en SAPA cada persona contestó en promedio solo #d.sapa_items_persona de las 50 preguntas, así que no hay ni una persona con todas sus respuestas y hay que calcular las correlaciones por pares, y (iv) con casi veinte mil personas, cualquier diferencia minúscula es «estadísticamente significativa», así que los criterios para el número de factores pueden pedir más de los que tienen sentido.

// ================================================================== 4. técnica
= Técnica utilizada

== Análisis factorial

El análisis factorial es una técnica que reduce un conjunto de variables aleatorias relacionadas entre sí a un grupo más pequeño de *factores comunes* (también llamados subyacentes o latentes). El número de factores es menor que el de variables, y los factores representan a las variables originales con una pérdida mínima de información (Herrera, s. f.).

El objetivo básico es determinar si las $p$ variables tienen patrones de relación entre sí, de manera que se puedan dividir en $m$ grupos. Cada grupo debe tener variables muy correlacionadas entre sí, pero poco correlacionadas con las variables de los otros grupos. A cada grupo se le pone un nombre según la característica que representa. El ejemplo clásico es justo el de este proyecto: en un examen psicométrico, las preguntas se agrupan en factores como la sociabilidad o la responsabilidad.

El análisis factorial se parece al de componentes principales, pero no es lo mismo. Los componentes resumen la *varianza total* con combinaciones de las variables. El análisis factorial, en cambio, modela las *correlaciones*: supone que cada variable es una combinación de factores ocultos más una parte propia (Peña, 2002). En otras palabras, en componentes principales las variables «hacen» a los componentes; en el análisis factorial los factores «causan» las respuestas.

== El modelo factorial

Las variables originales $X_1, dots, X_p$ se explican con $m$ factores comunes $F_1, dots, F_m$ y $p$ factores únicos $U_1, dots, U_p$:

$ X_1 &= mu_1 + a_(1 1) F_1 + a_(1 2) F_2 + dots + a_(1 m) F_m + U_1 \
  X_2 &= mu_2 + a_(2 1) F_1 + a_(2 2) F_2 + dots + a_(2 m) F_m + U_2 \
  &dots.v \
  X_p &= mu_p + a_(p 1) F_1 + a_(p 2) F_2 + dots + a_(p m) F_m + U_p . $

En forma matricial, $bold(X) = bold(mu) + A bold(F) + bold(U)$, donde:

- $A$ es la matriz de *cargas factoriales* ($p times m$). La carga $a_(i j)$ dice cuánto depende la variable $i$ del factor $j$.
- Los factores comunes tienen media cero y varianza uno: $E(bold(F)) = bold(0)$. En el modelo ortogonal además no están correlacionados, $V(bold(F)) = I$; en el modelo oblicuo pueden estarlo, $V(bold(F)) = Phi$.
- Los factores específicos tienen media cero y varianza propia: $E(bold(U)) = bold(0)$ y $V(bold(U)) = Psi$, una matriz diagonal con $psi_1, dots, psi_p$. Que sea diagonal quiere decir que no están correlacionados entre sí.
- $bold(F)$ y $bold(U)$ son independientes, $E(bold(U) bold(F)^t) = 0$. Por eso $mu_i$ es la media de la variable $i$.

#rh[La varianza se divide en dos partes] Con factores no correlacionados,

$ Sigma = E((bold(X) - bold(mu))(bold(X) - bold(mu))^t) = A E(bold(F) bold(F)^t) A^t + E(bold(U) bold(U)^t) = A A^t + Psi , $

y con factores correlacionados, $Sigma = A Phi A^t + Psi$. Como $Psi$ es diagonal, dos variables solo están correlacionadas si comparten factores. Esta es la idea central del proyecto: si dos preguntas se contestan parecido, es porque las dos dependen del mismo rasgo.

== Comunalidad y unicidad

La varianza de cada variable se reparte así: $sigma_(i i) = h_i^2 + psi_i$. Con variables estandarizadas, $h_i^2 + psi_i = 1$.

- La *comunalidad* $h_i^2$ es la parte de la varianza de la variable que comparte con las demás, a través de los factores comunes. Con factores no correlacionados, $h_i^2 = a_(i 1)^2 + dots + a_(i m)^2$.
- La *unicidad* $psi_i$ es la parte propia de la variable. Junta la varianza específica de la variable y el error de medición.

En los apuntes se explica con dos preguntas de una encuesta: «me lo paso muy bien en mi casa, con mis padres» y «algunas veces me gustaría marcharme de mi casa». Quien está a gusto en casa suele responder de forma coherente a las dos, así que las preguntas «comparten varianza». Si su correlación es de 0.9, el 81 % de su variabilidad es compartida ($0.9^2 = 0.81$) y el 19 % no. En un cuestionario de personalidad esperamos comunalidades moderadas: cada pregunta mide su rasgo, pero también matices propios y error.

== ¿Cuándo tiene sentido buscar factores?

Antes de estimar el modelo hay que comprobar que las variables estén correlacionadas. Si no lo están, no hay nada en común que los factores puedan explicar.

- *Prueba de esfericidad de Bartlett* (Bartlett, 1950). Contrasta $H_0: R = I$, es decir, que las variables no están correlacionadas. Con $n$ observaciones y $p$ variables usa $chi^2 = -(n - 1 - (2p + 5) slash 6) ln |R|$, con $p(p-1) slash 2$ grados de libertad.
- *Índice KMO* (Kaiser, 1974). Compara las correlaciones $r_(i j)$ con las correlaciones parciales $q_(i j)$, que miden la relación entre dos variables quitando el efecto de las demás. Si hay factores comunes, las parciales deben ser chicas:

$ "KMO" = (sum_(i != j) r_(i j)^2) / (sum_(i != j) r_(i j)^2 + sum_(i != j) q_(i j)^2) , quad q_(i j) = - (R^(-1))_(i j) / sqrt((R^(-1))_(i i) (R^(-1))_(j j)) . $

Kaiser (1974) da una escala para leerlo: 0.9 o más es «maravilloso», de 0.8 a 0.9 «meritorio», de 0.7 a 0.8 «mediano», de 0.6 a 0.7 «mediocre», de 0.5 a 0.6 «miserable» y menos de 0.5 «inaceptable». La misma fórmula, restringida a una variable, da su medida de adecuación individual (MSA). Notemos que el KMO necesita la inversa de $R$; esto será importante en SAPA.

== Estimación de las cargas por ejes principales

Se parte de $Sigma = A A^t + Psi$. Si conociéramos $Psi$, la matriz $Sigma^* = Sigma - Psi = A A^t$ solo tendría la parte común, y de ella sacaríamos $A$. De los tres métodos de los apuntes (componentes principales, ejes principales y máxima verosimilitud) usamos el de *ejes principales*, que es el del código de clase y no supone normalidad:

+ Se estima la comunalidad inicial de cada variable con su coeficiente de determinación múltiple con las demás, $R_i^2 = 1 - 1 slash (R^(-1))_(i i)$.
+ Esos valores se ponen en la diagonal de $R$ en lugar de los unos (la *matriz reducida*), y a esa matriz se le hace un análisis de componentes principales: $hat(A) = [sqrt(lambda_1) bold(e)_1, dots, sqrt(lambda_m) bold(e)_m]$.
+ Con las cargas se recalculan las comunalidades, $h_i^2 = a_(i 1)^2 + dots + a_(i m)^2$, se vuelven a poner en la diagonal y se repite hasta que ya no cambian.

Así se busca minimizar $"tr"(R - A A^t - Psi)^2$. Su inconveniente es que a veces da comunalidades mayores que 1, lo que se llama *caso Heywood*.

== Número de factores

Los apuntes dan tres criterios: los componentes principales (valores propios mayores que 1, o los que quedan antes del codo de la gráfica de sedimentación), la información previa y la interpretación. Con muestras grandes conviene agregar dos criterios más, que comparan los datos con lo que daría el puro azar:

- *Análisis paralelo* (Horn, 1965). Se simulan muchas bases del mismo tamaño ($n times p$) con variables normales independientes, sin ningún factor, y se calculan sus valores propios. Un factor se conserva solo si su valor propio real supera al percentil 95 de los simulados. Se puede hacer con los valores propios de $R$ (versión de componentes) o con los de la matriz reducida (versión de factores).
- *Prueba MAP de Velicer* (1976). Se quitan a $R$ los primeros $m$ componentes y se calcula el promedio de las correlaciones parciales al cuadrado que quedan. El número de factores es el $m$ que deja ese promedio en su mínimo: a partir de ahí, quitar más componentes ya no elimina variación común, sino que empieza a «comerse» la varianza propia de las variables.

Se sabe que el criterio de Kaiser tiende a pedir demasiados factores cuando hay muchas variables, y que el análisis paralelo, con muestras muy grandes, detecta factores reales pero triviales (Zwick y Velicer, 1986). Por eso usamos varios criterios y la interpretación para decidir.

== Rotación de los factores

Las cargas no son únicas. Si $B$ es una matriz ortogonal ($B B^t = I$), los factores rotados $bold(F)^* = B bold(F)$ con cargas $A^* = A B^t$ dan el mismo modelo: $A^* bold(F)^* = A B^t B bold(F) = A bold(F)$. Las comunalidades y unicidades no cambian, así que se puede elegir la rotación que haga más fácil la interpretación. Hay dos grandes grupos:

- *Ortogonales*, donde los factores siguen sin estar correlacionados. La más usada es *varimax* (Kaiser, 1958). Busca que, en cada factor, unas cargas sean muy grandes y otras casi cero, maximizando la varianza de las cargas al cuadrado de cada columna.
- *Oblicuas*, que permiten que los factores estén correlacionados. Usamos *promax* (Hendrickson y White, 1964), que es la oblicua del código de clase. Parte de varimax, eleva las cargas a una potencia (4) para exagerar las diferencias y ajusta una rotación oblicua a ese patrón. Además de las cargas (la *matriz patrón*), da la matriz de correlaciones entre los factores, $Phi$.

Elegimos promax como solución principal porque no hay razón teórica para pensar que los rasgos de personalidad sean independientes: es posible que la gente más responsable también tienda a ser más amable. Si los factores de verdad no están correlacionados, promax da casi lo mismo que varimax; si lo están, varimax los obliga a no estarlo. En una solución oblicua, la carga ya no es la correlación entre la variable y el factor, sino su peso en la ecuación (como un coeficiente de regresión).

== Correlaciones por pares y matrices no definidas positivas

Cuando cada persona contesta solo algunas preguntas, como en SAPA, no se puede calcular $R$ con casos completos. Lo que se hace es calcular cada correlación $r_(i j)$ con todas las personas que contestaron las dos preguntas $i$ y $j$ (*correlación por pares*). Como los faltantes son completamente al azar, cada $r_(i j)$ es un estimador insesgado de la correlación poblacional (Revelle, Wilt y Rosenthal, 2010).

El precio es que cada $r_(i j)$ sale de un grupo distinto de personas, y la matriz completa puede no corresponder a ningún conjunto de datos real: puede tener valores propios negativos. Una matriz así *no es definida positiva*, no tiene inversa confiable y no puede ser una matriz de correlaciones. La solución habitual es el *suavizado por valores propios* (Wothke, 1993): se sustituyen los valores propios negativos por un valor positivo muy pequeño, se reescalan para que sigan sumando $p$ y se reconstruye la matriz, $R^* = E Lambda^* E^t$, volviendo a poner unos en la diagonal. Si el cambio en las correlaciones es pequeño, el análisis no se altera.

Para la prueba de Bartlett y el análisis paralelo hace falta un solo tamaño de muestra. Usamos la media armónica del número de personas por par, que es el «$n$ efectivo» habitual para matrices por pares.

== Coeficiente de congruencia de Tucker

Para saber si un factor de una muestra es «el mismo» que uno de otra muestra, se comparan sus columnas de cargas, $bold(a)$ y $bold(b)$, con el coeficiente de congruencia de Tucker (Lorenzo-Seva y ten Berge, 2006):

$ phi(bold(a), bold(b)) = (sum_i a_i b_i) / sqrt((sum_i a_i^2)(sum_i b_i^2)) . $

Es el coseno del ángulo entre las dos columnas: vale 1 si las cargas son proporcionales y 0 si no tienen nada que ver. Lorenzo-Seva y ten Berge (2006) proponen leerlo así: de 0.95 en adelante, los factores pueden considerarse *iguales*; entre 0.85 y 0.94, tienen un *parecido aceptable*; por debajo de 0.85, son distintos.

// ================================================================== 5. análisis
= Análisis de la técnica

== Revisión de los datos

#rh[Open Psychometrics] La base `data.csv` tiene #d.n_big5_crudo renglones (personas) y 57 columnas: 7 demográficas y las 50 preguntas. Encontramos dos problemas:

- *Respuestas no válidas.* El 0 significa «no respondió». Solo #d.faltantes_big5 persona tiene alguna pregunta sin responder; como son tan pocas, la quitamos (análisis con casos completos).
- *Personas que contestaron todo igual.* #d.planos_big5 personas dieron la misma respuesta a las 50 preguntas. Como 18 preguntas están redactadas al revés, contestar «5» a «soy el alma de la fiesta» y también «5» a «no hablo mucho» es incoherente: lo más probable es que no leyeran. Las quitamos.

Quedan *#d.n_big5 personas*. La mediana de edad es de #d.edad años (la mitad central está entre #d.edad_q1 y #d.edad_q3), #d.pct_mujeres son mujeres y #d.pct_hombres hombres, vienen de #d.n_paises países (#d.pct_ee_uu desde Estados Unidos) y para #d.pct_ingles el inglés es su lengua materna. Es una muestra de voluntarios jóvenes de internet, no una muestra representativa de ninguna población.

#rh[SAPA] La base trae #d.n_sapa_crudo personas y 696 preguntas; nos quedamos con las 50 del IPIP. Todas las respuestas están entre 1 y 6. Quitamos a quien contestó menos de dos de las 50 preguntas, porque no aporta a ninguna correlación, y quedan *#d.n_sapa personas*. Falta el #d.sapa_faltante de las respuestas, por diseño: la mitad de las personas contestó #d.sapa_items_persona preguntas o menos. Cada pregunta la contestaron entre #d.sapa_resp_min y #d.sapa_resp_max personas, y cada *par* de preguntas, entre #d.sapa_par_min y #d.sapa_par_max (mediana de #d.sapa_par_med).

#rh[Estadística descriptiva] La @tab-variables (sección 3) da la media y la desviación estándar de cada pregunta en las dos bases. Las medias son parecidas una vez que se toma en cuenta la diferencia de escala. Las preguntas con media más alta en Open Psychometrics son de apertura y amabilidad, como O9 («dedico tiempo a reflexionar»), O3 («tengo una imaginación viva») y A4 («me identifico con lo que sienten los demás»): son conductas socialmente deseables. Las más bajas son las de apertura redactadas al revés, como O6 («no tengo buena imaginación»). Las desviaciones estándar están entre 0.9 y 1.4 puntos en Open Psychometrics y entre 1.0 y 1.7 en SAPA, así que todas las preguntas tienen variación suficiente para correlacionarse.

== Cómo se acomodó la base

#rh[Preguntas inversas] 18 preguntas están redactadas en contra de su rasgo; por ejemplo, «no hablo mucho» (E2) mide extraversión, pero quien está de acuerdo es *menos* extravertido. Las recodificamos con $x arrow.r 6 - x$ en BIG5 y $x arrow.r 7 - x$ en SAPA, de forma que un número alto siempre signifique «más del rasgo». Así, 1 y 5 se intercambian, 2 y 4 también, y 3 se queda igual.

#rh[Neuroticismo en las dos bases] SAPA puntúa la escala como *estabilidad emocional* (el polo opuesto del neuroticismo). Comprobamos que su clave es exactamente la de Open Psychometrics con el signo volteado en esas 10 preguntas, y usamos la de Open Psychometrics en las dos bases. Así el factor apunta al neuroticismo en ambas, y sus cargas se pueden comparar directamente.

#rh[La matriz que entra al análisis] Trabajamos con la matriz de correlaciones $R$ ($50 times 50$), lo que equivale a estandarizar cada pregunta, $z_(i j) = (x_(i j) - overline(x)_j) slash s_j$. En BIG5, la matriz de datos $Z$ tiene #d.n_big5 renglones y 50 columnas sin faltantes. En SAPA no hay una matriz completa: cada una de las 1,225 correlaciones se calcula con las personas que contestaron ese par. Todas las pruebas (`pytest`) comprueban que, después de la recodificación, las respuestas estén en su escala y que las preguntas de un mismo rasgo correlacionen positivamente entre sí.

== ¿Las preguntas se contestan en grupos?

La @fig-correlaciones muestra la matriz de correlaciones de Open Psychometrics. Cada punto es una correlación: su tamaño es el valor absoluto, y el punto relleno indica que es positiva y el aro hueco que es negativa. Las preguntas están ordenadas por rasgo. Se ven cinco bloques en la diagonal: las preguntas del mismo rasgo correlacionan en promedio *#d.r_mismo*, mientras que las de rasgos distintos apenas #d.r_distinto (en valor absoluto). La correlación más alta es de #d.r_max. Los aros huecos se concentran en las filas del neuroticismo: las personas más neuróticas tienden a ser algo menos extravertidas y menos responsables.

#figure(image("../figures/fig_correlaciones.pdf", width: 100%),
  caption: [Matriz de correlaciones de las 50 preguntas en Open Psychometrics, ordenadas por rasgo. Punto relleno: correlación positiva; aro hueco: negativa; tamaño: $|r|$]) <fig-correlaciones>

#rh[Prueba de Bartlett e índice KMO] La prueba de esfericidad da $chi^2 = #d.bart_chi$ con #d.bart_gl grados de libertad (p < 0.001), así que rechazamos que $R$ sea la identidad. El KMO global es de *#d.kmo*, «#d.kmo_etq» en la escala de Kaiser. Todas las preguntas tienen una MSA de al menos #d.msa_min (la más baja es #d.msa_min_item, «#d.msa_min_texto»), muy por encima del mínimo de 0.5. La @tab-msa las muestra todas.

#figure(
  {
    show table: set text(size: 7.5pt)
    grid(columns: (1fr, 1fr, 1fr, 1fr, 1fr), column-gutter: 7pt,
      ..range(5).map(k => tabla((1fr, 1fr), ("Ítem", "MSA"), d.msa_tabla.slice(10 * k, 10 * k + 10),
        alinear: (left, right), margen: 5pt)))
  },
  caption: [Medida de adecuación muestral (MSA) de cada pregunta en Open Psychometrics, de menor a mayor],
) <tab-msa>

#nota[Sí: las preguntas se contestan en grupos, y los grupos coinciden con los rasgos del Big Five. Vale la pena buscar los factores que hay detrás.]

== ¿Cuántos rasgos ocultos hacen falta?

=== Lo que dicen los criterios

La @tab-valores da los primeros valores propios, y la @fig-scree los dibuja junto con los del análisis paralelo. Los cinco primeros valores propios (#d.vp.at(0), #d.vp.at(1), #d.vp.at(2), #d.vp.at(3) y #d.vp.at(4)) se separan claramente del resto: después del quinto, la curva cae a #d.vp.at(5) y se aplana. Juntos, los cinco primeros componentes explican el #d.var_5pc de la varianza total.

#figure(image("../figures/fig_scree.pdf", width: 100%),
  caption: [Gráfica de sedimentación de Open Psychometrics. Puntos rellenos: valores propios de $R$; aros: percentil 95 de 100 bases simuladas sin factores (análisis paralelo); línea punteada: criterio de Kaiser]) <fig-scree>

#figure(
  {
    show table: set text(size: 7.5pt)
    tabla((0.5fr, 0.8fr, 0.85fr, 0.85fr, 0.75fr, 0.8fr, 0.75fr, 0.75fr, 0.75fr),
      ("", "Valor propio", "% de varianza", "% acumulado", "Azar p95", "V. p. reducida", "Azar p95 (red.)", "SAPA", "Azar SAPA"),
      d.tabla_vp, alinear: (center,) + (right,) * 8, margen: 5pt)
  },
  caption: [Valores propios de $R$ y de la matriz reducida, con el percentil 95 del análisis paralelo, en las dos muestras (los diez primeros)],
) <tab-valores>

Pero los criterios automáticos *no coinciden* (@tab-criterios). El codo de la gráfica indica #d.codo factores, la prueba MAP indica #d.map, el análisis paralelo #d.paralelo y el criterio de Kaiser #d.kaiser. La versión de factores del análisis paralelo llega a pedir #d.paralelo_fa. La prueba MAP queda casi empatada entre 5 y 6 factores (promedios de #d.map5 y #d.map6).

#figure(
  tabla((2.4fr, 1fr, 1fr), ("Criterio", "Open Psychometrics", "SAPA"), d.criterios, alinear: (left, center, center), ancho: 80%),
  caption: [Número de factores que sugiere cada criterio],
) <tab-criterios>

Esto es lo que se espera con casi veinte mil personas: con tanta información, el análisis paralelo distingue del azar incluso factores muy pequeños (los valores propios 6 y 7 son de #d.vp.at(5) y #d.vp.at(6)), y el criterio de Kaiser es conocido por sobreestimar con 50 variables. La pregunta importante no es si esos factores extra existen, sino *qué son*.

=== ¿Qué son los factores de más?

Estimamos también las soluciones de 6 y 7 factores (ejes principales y promax) y revisamos las preguntas que cargan más en los factores extra (@tab-extra).

#figure(
  tabla((0.8fr, 0.7fr, 2.8fr, 1fr), ("Solución", "Factor", "Preguntas con más carga", "¿Redacción inversa?"), d.extra,
    alinear: (left, left, left, center)),
  caption: [Preguntas que más cargan en los factores que se agregan al pasar de 5 a 6 y 7 factores],
) <tab-extra>

- *Con 6 factores*, el factor extra junta sobre todo preguntas *redactadas al revés*: A1 («me preocupan poco los demás»), N2 («estoy relajado la mayor parte del tiempo») y N4 («rara vez me siento triste»). No es un rasgo de personalidad, sino un *factor de método*: refleja la forma de preguntar. Es un fenómeno conocido en cuestionarios con preguntas inversas. Los cinco factores originales casi no cambian (congruencia con la solución de 5 de #d.congr_6.at(0) a #d.congr_6.at(4)).
- *Con 7 factores*, además del factor de redacción inversa aparece un *doblete*: O1 («tengo un vocabulario amplio») y O8 («uso palabras difíciles»), dos preguntas que dicen casi lo mismo y que se separan del resto de la apertura. Un factor con dos variables no es un rasgo.

#nota[Elegimos *5 factores*. Es lo que indican el codo de la gráfica y, casi empatado, la prueba MAP; coincide con los cinco bloques de la matriz de correlaciones (información previa) y con la teoría. Los factores que piden los demás criterios existen en los datos, pero son artefactos del cuestionario (forma de redactar y preguntas repetidas), no rasgos nuevos.]

== ¿Esos rasgos son los del Big Five?

=== Cargas con ejes principales y promax

El algoritmo de ejes principales convergió en #d.iter iteraciones, sin casos Heywood. La @fig-cargas muestra las cargas rotadas con promax, y la @tab-cargas-b5 las da completas. La figura se lee de un vistazo: cada fila (factor) tiene puntos grandes en un solo bloque de diez preguntas, y casi nada en los demás.

#figure(image("../figures/fig_cargas.pdf", width: 100%),
  caption: [Cargas factoriales en Open Psychometrics (ejes principales, promax). Cada columna es una pregunta, ordenadas por rasgo; tamaño: $|"carga"|$; relleno: positiva; aro: negativa]) <fig-cargas>

#figure(tabla-cargas(d.cargas_b5, d.marcas_b5),
  caption: [Cargas factoriales en Open Psychometrics (ejes principales, promax) y comunalidad $h^2$. En negritas, las cargas mayores que 0.40 en valor absoluto]) <tab-cargas-b5>

Los resultados son muy claros:

- *#d.ok de las 50 preguntas* cargan al menos 0.40 en el factor de su rasgo, y *ninguna* tiene una carga de 0.30 o más en otro factor.
- Las otras tres también cargan más en su propio rasgo, pero se quedan debajo de 0.40: #d.no_ok.map(f => f.at(0) + " («" + f.at(1).trim(".") + "», " + f.at(2) + ")").join(", ", last: " y "). N4 es una de las preguntas redactadas al revés y tiene la comunalidad más baja; A10 también carga 0.28 en la extraversión (hacer sentir a gusto a otros es en parte sociabilidad), y O9 carga −0.17 en la extraversión, porque reflexionar es también algo introvertido.
- La carga más alta es la de #d.carga_max_item, «#d.carga_max_texto» (#d.carga_max), en la amabilidad.
- La comunalidad promedio es de #d.h2_media: los cinco factores explican el #d.var_comun de la varianza de las preguntas. La más baja es #d.h2_min_item (#d.h2_min). Es un valor normal en cuestionarios de personalidad, donde cada pregunta tiene mucho de propio.
- Las sumas de cargas al cuadrado son #d.ss.at(0), #d.ss.at(1), #d.ss.at(2), #d.ss.at(3) y #d.ss.at(4), así que la extraversión y el neuroticismo son los factores más fuertes.

#rh[Residuos] Calculamos $R - A Phi A^t - Psi$. Fuera de la diagonal, su RMSR es de #d.rmsr, y solo el #d.pct_res de los 1,225 pares tiene un residuo mayor que 0.05. Con cinco factores, el modelo reproduce bien las correlaciones entre las preguntas.

=== Nombre de los factores

Cada factor reúne justo las diez preguntas de un rasgo, así que los nombres son directos: *Extraversión* (E1–E10; las cargas más altas son «hablo con mucha gente distinta en las fiestas» e «inicio conversaciones»), *Neuroticismo* (N1–N10; encabezado por «me molesto con facilidad», «tengo cambios de ánimo frecuentes» y «me irrito con facilidad»), *Amabilidad* (A1–A10; con la empatía al frente), *Responsabilidad* (C1–C10; con «sigo un horario», «hago mis pendientes de inmediato» y «siempre estoy preparado») y *Apertura* (O1–O10; con «estoy lleno de ideas», «tengo un vocabulario amplio» y «tengo ideas excelentes»).

#nota[Sí: los cinco factores son los del Big Five. No le dijimos al modelo qué preguntas iban juntas, y aun así las agrupó exactamente como la teoría.]

== ¿Los rasgos son independientes o van de la mano?

La rotación promax permite que los factores estén correlacionados. La @fig-phi y la @tab-phi muestran su matriz de correlaciones $Phi$.

#figure(image("../figures/fig_phi.pdf", width: 92%),
  caption: [Correlaciones entre los cinco factores en Open Psychometrics (promax). Relleno: positiva; aro: negativa]) <fig-phi>

#figure(
  grid(columns: (1fr, 1fr), column-gutter: 10pt,
    tabla((1.4fr,) + (0.7fr,) * 5, ("BIG5",) + d.abrev, d.phi_b5, alinear: (left,) + (right,) * 5, margen: 5pt),
    tabla((1.4fr,) + (0.7fr,) * 5, ("SAPA",) + d.abrev, d.phi_sp, alinear: (left,) + (right,) * 5, margen: 5pt)),
  caption: [Matriz $Phi$ de correlaciones entre factores (promax) en las dos muestras],
) <tab-phi>

- El *neuroticismo* va en contra de casi todo: correlaciona #d.phi_max con la extraversión y #d.phi_nc con la responsabilidad. Quien tiende a la ansiedad y a los cambios de humor suele ser algo menos sociable y menos ordenado.
- La *amabilidad* va de la mano con la extraversión (#d.phi_ea) y con la responsabilidad (#d.phi_ac).
- La *apertura* es el rasgo más independiente: su correlación con el neuroticismo es de solo #d.phi_no.

Son correlaciones moderadas o pequeñas: los rasgos están relacionados, pero son claramente distintos. Por eso varimax, que los obliga a no estar correlacionados, da casi la misma solución: la congruencia entre las cargas promax y varimax va de #d.congr_pv.at(3) a #d.congr_pv.at(4), y con varimax también cumplen #d.ok_varimax de las 50 preguntas (anexo B). Preferimos promax porque no impone una independencia que los datos no muestran.

== ¿Aparecen los mismos rasgos con otras personas?

=== La matriz de correlaciones de SAPA

Calculamos las 1,225 correlaciones por pares con las #d.n_sapa personas de SAPA. El $n$ efectivo (media armónica de las personas por par) es de *#d.n_ef*. La matriz *no es definida positiva*: tiene #d.negativos valores propios negativos, el menor de #d.vp_min. La suavizamos por valores propios, y ninguna correlación cambió más de #d.cambio, así que el suavizado no altera los resultados. Con la matriz suavizada, las correlaciones de SAPA y las de Open Psychometrics se parecen mucho: la correlación entre las 1,225 parejas es de *#d.r_muestras*.

#rh[El KMO no es confiable en SAPA] El KMO necesita la inversa de $R$, y una matriz casi singular tiene una inversa muy inestable. La @tab-kmo muestra que el KMO cambia por completo según qué tan pequeño sea el valor que ponemos en lugar de los valores propios negativos, aunque la matriz casi no cambia. Por eso no lo usamos en SAPA. La prueba de Bartlett sí es clara ($chi^2 = #d.sp_bart_chi$, #d.sp_bart_gl grados de libertad, p < 0.001), y la correlación de #d.r_muestras con la matriz de Open Psychometrics, donde el KMO es de #d.kmo, indica que las preguntas tienen la misma estructura común.

#figure(
  tabla((1fr, 1fr), ("Valor mínimo de los valores propios", "KMO"), d.kmo_sens, alinear: (center, right), ancho: 55%),
  caption: [KMO de SAPA según el valor que sustituye a los valores propios negativos al suavizar],
) <tab-kmo>

=== Número de factores y cargas

Con menos información por par, los criterios se acercan más: el codo y la prueba MAP indican 5 factores, el análisis paralelo 7 y Kaiser 12 (@tab-criterios). Extrajimos 5 factores con el mismo método. La @tab-cargas-sp (anexo C) da las cargas completas.

#figure(image("../figures/fig_cargas_sapa.pdf", width: 100%),
  caption: [Cargas factoriales en SAPA (ejes principales, promax, matriz por pares suavizada)]) <fig-cargas-sapa>

*#d.sp_ok de las 50 preguntas* cargan al menos 0.40 en su propio rasgo. La única excepción es #d.sp_no_ok.at(0).at(0) («#d.sp_no_ok.at(0).at(1).trim(".")»), con #d.sp_no_ok.at(0).at(2), justo en el límite. La comunalidad promedio es de #d.sp_h2, y la matriz $Phi$ (@tab-phi) repite el patrón: el neuroticismo correlaciona #d.sp_phi_ne con la extraversión y #d.sp_phi_nc con la responsabilidad. El RMSR es de #d.sp_rmsr, más alto que en Open Psychometrics porque cada correlación tiene más error de muestreo.

=== Congruencia de Tucker

La @fig-replicacion compara cada carga de SAPA con la misma carga en Open Psychometrics. Las cargas de cada pregunta en su rasgo (puntos rellenos) caen arriba a la derecha y las demás (aros) cerca del cero, y todas se acomodan sobre la diagonal. La @tab-tucker da la congruencia de Tucker de cada factor: van de *#d.tucker_min a #d.tucker_max*, todas por encima de 0.95.

#figure(image("../figures/fig_replicacion.pdf", width: 100%),
  caption: [Cada punto es una carga (pregunta × factor): Open Psychometrics en el eje horizontal y SAPA en el vertical. La línea punteada es la igualdad]) <fig-replicacion>

#figure(
  tabla((1.5fr, 1fr), ("Factor", "Congruencia de Tucker"), d.tucker, alinear: (left, right), ancho: 50%),
  caption: [Congruencia de Tucker entre las cargas de Open Psychometrics y de SAPA],
) <tab-tucker>

#nota[Sí: con otras #d.n_sapa personas, otra escala y solo una fracción de las preguntas por persona, aparecen los mismos cinco rasgos, con cargas prácticamente iguales.]

// ================================================================== 6. conclusiones
= Conclusiones

+ *Las preguntas se contestan en grupos.* Las preguntas de un mismo rasgo correlacionan en promedio #d.r_mismo y las de rasgos distintos #d.r_distinto. La prueba de Bartlett rechaza que no estén correlacionadas y el KMO de Open Psychometrics es de #d.kmo («#d.kmo_etq»). Tenía sentido buscar factores comunes.
+ *Hacen falta cinco rasgos.* Los criterios automáticos no coinciden: el codo indica #d.codo, la prueba MAP #d.map, el análisis paralelo #d.paralelo y Kaiser #d.kaiser. Pero los factores que sobran no son rasgos: uno junta preguntas redactadas al revés (un factor de método) y otro, dos preguntas casi idénticas sobre el vocabulario. Con casi veinte mil personas, los criterios detectan detalles del cuestionario, y la interpretación es la que decide.
+ *Los cinco factores son los del Big Five.* Con ejes principales y promax, #d.ok de las 50 preguntas cargan al menos 0.40 en su propio rasgo y ninguna carga fuerte en otro. Sin decirle al modelo qué preguntas iban juntas, las agrupó como la teoría: extraversión, neuroticismo, amabilidad, responsabilidad y apertura.
+ *Los rasgos van un poco de la mano.* El neuroticismo correlaciona negativamente con la extraversión y con la responsabilidad (#d.phi_max y #d.phi_nc); la amabilidad, positivamente con la extraversión y la responsabilidad. Son correlaciones moderadas: los rasgos están relacionados, pero son distintos, y por eso promax y varimax dan casi la misma solución.
+ *Los rasgos se replican.* En SAPA, con otras #d.n_sapa personas que contestaron en promedio solo #d.sapa_items_persona preguntas cada una, aparecen los mismos cinco factores: #d.sp_ok de 50 preguntas en su rasgo y congruencias de Tucker de #d.tucker_min a #d.tucker_max. Respondiendo al objetivo: los cinco rasgos del Big Five aparecen, y aparecen igual, en las dos bases.
+ *Limitaciones.* (i) Las dos muestras son voluntarios de internet, sobre todo jóvenes y de países de habla inglesa; los resultados no se pueden generalizar a toda la población. (ii) Usamos solo 50 preguntas, diseñadas precisamente para medir el Big Five, así que era probable encontrarlo; con otras preguntas podrían aparecer otros factores (por ejemplo, el de honestidad del modelo HEXACO). (iii) En SAPA la matriz por pares no es definida positiva: la suavizamos y el KMO no se pudo interpretar. (iv) Las respuestas son ordinales (de 1 a 5 o de 1 a 6) y usamos correlaciones de Pearson; las correlaciones policóricas podrían dar cargas algo más altas. (v) El análisis es exploratorio; para *probar* el modelo de cinco factores haría falta un análisis factorial confirmatorio.

// ================================================================== 7. referencias
= Referencias

#block({
  set par(hanging-indent: 0.5in, justify: false, spacing: 0.75em)
  set text(size: 9.5pt)
  [Bartlett, M. S. (1950). Tests of significance in factor analysis. _British Journal of Statistical Psychology, 3_(2), 77–85. #link("https://doi.org/10.1111/j.2044-8317.1950.tb00285.x")

  Biggs, J. (2024). _factor_analyzer: A Python module for factor analysis_ (Versión #d.versiones.factor_analyzer) [Software]. #link("https://github.com/EducationalTestingService/factor_analyzer")

  Condon, D. M., y Revelle, W. (2015). _Selected personality data from the SAPA-Project: 08Dec2013 to 26Jul2014_ [Base de datos]. Harvard Dataverse. #link("https://doi.org/10.7910/DVN/SD7SVE")

  Goldberg, L. R. (1990). An alternative «description of personality»: The Big-Five factor structure. _Journal of Personality and Social Psychology, 59_(6), 1216–1229. #link("https://doi.org/10.1037/0022-3514.59.6.1216")

  Goldberg, L. R. (1992). The development of markers for the Big-Five factor structure. _Psychological Assessment, 4_(1), 26–42. #link("https://doi.org/10.1037/1040-3590.4.1.26")

  Hendrickson, A. E., y White, P. O. (1964). Promax: A quick method for rotation to oblique simple structure. _British Journal of Statistical Psychology, 17_(1), 65–70. #link("https://doi.org/10.1111/j.2044-8317.1964.tb00244.x")

  Herrera, M. (s. f.). _Análisis factorial_ [Notas de clase ClaseAF01 a ClaseAF09, Análisis Multivariado]. Facultad de Estudios Superiores Acatlán, Universidad Nacional Autónoma de México.

  Horn, J. L. (1965). A rationale and test for the number of factors in factor analysis. _Psychometrika, 30_(2), 179–185. #link("https://doi.org/10.1007/BF02289447")

  John, O. P., y Srivastava, S. (1999). The Big Five trait taxonomy: History, measurement, and theoretical perspectives. En L. A. Pervin y O. P. John (Eds.), _Handbook of personality: Theory and research_ (2.ª ed., pp. 102–138). Guilford Press.

  Johnson, R. A., y Wichern, D. W. (2007). _Applied multivariate statistical analysis_ (6.ª ed.). Pearson Prentice Hall.

  Kaiser, H. F. (1958). The varimax criterion for analytic rotation in factor analysis. _Psychometrika, 23_(3), 187–200. #link("https://doi.org/10.1007/BF02289233")

  Kaiser, H. F. (1974). An index of factorial simplicity. _Psychometrika, 39_(1), 31–36. #link("https://doi.org/10.1007/BF02291575")

  Lorenzo-Seva, U., y ten Berge, J. M. F. (2006). Tucker's congruence coefficient as a meaningful index of factor similarity. _Methodology, 2_(2), 57–64. #link("https://doi.org/10.1027/1614-2241.2.2.57")

  Open Psychometrics. (2018). _Big Five personality test: Raw data_ [Base de datos]. #link("https://openpsychometrics.org/_rawdata/")

  Peña, D. (2002). _Análisis de datos multivariantes_. McGraw-Hill.

  Revelle, W., Wilt, J., y Rosenthal, A. (2010). Individual differences in cognition: New methods for examining the personality-cognition link. En A. Gruszka, G. Matthews y B. Szymura (Eds.), _Handbook of individual differences in cognition_ (pp. 27–49). Springer.

  Velicer, W. F. (1976). Determining the number of components from the matrix of partial correlations. _Psychometrika, 41_(3), 321–327. #link("https://doi.org/10.1007/BF02293557")

  Wothke, W. (1993). Nonpositive definite matrices in structural modeling. En K. A. Bollen y J. S. Long (Eds.), _Testing structural equation models_ (pp. 256–293). Sage.

  Zwick, W. R., y Velicer, W. F. (1986). Comparison of five rules for determining the number of components to retain. _Psychological Bulletin, 99_(3), 432–442. #link("https://doi.org/10.1037/0033-2909.99.3.432")]
})

// ================================================================== 8. anexos
= Anexos

== Anexo A. Líneas de código más importantes

Estas son las líneas que hacen el análisis, simplificadas para leerse. El código completo está en el repositorio #link("https://github.com/leocarpio16/analisis-factorial-personalidad")[github.com/leocarpio16/analisis-factorial-personalidad], en la carpeta `src/`, y se corre con `python -m src.pipeline`.

#block(width: 100%, fill: rgb("#f4f7fb"), stroke: 0.6pt + linea, radius: 4pt, inset: (x: 8pt, y: 8pt), {
  set text(size: 7pt)
  show raw.line: it => {
    box(width: 2.2em, align(right, text(fill: gris, str(it.number))))
    h(0.8em)
    it.body
  }
  raw(read("lineas_clave.py"), lang: "python", block: true)
})

== Anexo B. Solución con rotación varimax

La @tab-varimax es la solución por ejes principales con 5 factores y rotación varimax en Open Psychometrics. La usamos en la sección 5.6 para comparar con promax.

#figure(tabla-cargas(d.cargas_vari, d.marcas_vari, h2: false),
  caption: [Cargas por ejes principales con rotación varimax en Open Psychometrics. En negritas, las mayores que 0.40 en valor absoluto]) <tab-varimax>

== Anexo C. Cargas en SAPA

La @tab-cargas-sp da las cargas de la sección 5.7.

#figure(tabla-cargas(d.cargas_sp, d.marcas_sp),
  caption: [Cargas factoriales en SAPA (ejes principales, promax) y comunalidad $h^2$. En negritas, las mayores que 0.40 en valor absoluto]) <tab-cargas-sp>

== Anexo D. Información de la sesión

#block(width: 100%, fill: rgb("#12304f"), radius: 4pt, inset: 10pt, {
  set text(size: 6.5pt, fill: rgb("#dbe7f3"))
  raw(read("sesion.txt"), block: true)
})
