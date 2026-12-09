# Storyboard

Lienzo 1920×1080, fondo blanco, solo negro y grises. Tres tipografías: **EB Garamond Italic** (palabras clave), **Inter Bold** (números grandes) e **IBM Plex Mono** (etiquetas).
Recurso base: **cuadrícula de puntos en perspectiva** que se pierde en el horizonte (proyección 3D hecha con numpy y dibujada en Manim 2D). La cámara se mueve con suavidad, sin cortes bruscos: cada escena empieza donde terminó la anterior.

| Escena | Tiempo | Qué se ve | Número grande / etiqueta | Palabra clave | Figura del proyecto |
|---|---|---|---|---|---|
| E00 Carátula | 0:00–0:04 | Pantalla blanca con la cuadrícula de puntos. Texto en mono: UNAM · FES Acatlán · Análisis Multivariado. Título en serif itálica, nombre y profesor | — | — | — |
| E01 Una respuesta | 0:04–0:30 | Una **esfera negra** con sombra suave cae sobre la cuadrícula. Junto a ella, la escala 1–5 y la pregunta en mono. Con cada pregunta nueva aparece otra esfera que sube a la misma altura | `4` / respuesta | — | — |
| E02 Correlación | 0:30–1:00 | La cámara se eleva. Aparecen 50 esferas pequeñas revueltas (las preguntas). Una línea fina une dos que "suben y bajan juntas" y se acercan. Luego todas se reacomodan en **5 grupos** | `0.35` / r promedio | *correlación* | — |
| E03 Factor latente | 1:00–1:35 | Sobre cada grupo aparece un **círculo hueco** grande (el factor, invisible: solo contorno punteado). Flechas finas bajan del factor a cada pregunta | — | *factor latente* | — |
| E04 Carga | 1:35–2:05 | Zoom a un grupo. Una flecha se alarga y junto a ella aparece el número. La esfera se divide en dos partes (rellena = comunalidad, hueca = unicidad) | `0.74` / carga · E7 | *carga* | — |
| E05 Rotación | 2:05–2:40 | Plano 2D de cargas: puntos (preguntas) y dos **ejes** que giran hasta pasar por las nubes. Luego los ejes dejan de ser perpendiculares (oblicua) | ángulo de rotación | *rotación*, *oblicua* | — |
| E06 No es ACP | 2:40–3:00 | Dos columnas: "componentes" (barra llena) vs "factores" (solo la parte compartida, rellena; el resto hueco) | — | — | — |
| E07 Los datos | 3:00–3:40 | Aparecen 5 esferas con los nombres de los rasgos (mono). Dos bloques de puntos: BIG5 (rejilla llena, 19,692) y SAPA (rejilla con huecos, 23,030). Línea que une "las mismas 50 preguntas" | `19,692` y `23,030` / personas | *Big Five* | — |
| E08 Limpieza | 3:40–4:10 | La pregunta "No hablo mucho" en mono; su escala 1–5 se voltea (animación del 5 → 1). 26 puntos se tachan y desaparecen | `18` / preguntas al revés · `26` / sin variación | — | — |
| E09 ¿Hay algo que buscar? | 4:10–4:45 | La **matriz de correlaciones de puntos** se arma punto por punto; se resaltan los 5 bloques | `0.91` / KMO | *KMO* | `fig_correlaciones` |
| E10 ¿Cuántos factores? | 4:45–5:35 | **Scree plot**: la línea se dibuja; aparecen los 4 criterios en columna (5, 6, 7, 8). Zoom a los factores 6 y 7, con las preguntas que juntan | `5` / factores · el codo | *artefactos* | `fig_scree` |
| E11 Las cargas | 5:35–6:15 | **Matriz de cargas de puntos** (5 × 50) que se llena fila por fila: la diagonal de bloques. El contador sube hasta 47/50 | `47/50` / ítems en su rasgo · `0.82` / A4 | — | `fig_cargas` |
| E12 ¿Van de la mano? | 6:15–6:40 | 5 esferas en pentágono unidas por líneas: grosor = \|φ\|, continua = positiva, punteada = negativa | `−0.31` / Neuroticismo · Extraversión | — | `fig_phi` |
| E13 La prueba de fuego | 6:40–7:30 | Rejilla de SAPA con huecos (86 % faltante). Un valor propio cruza debajo de cero y se "suaviza". Luego el **diagrama de dispersión** BIG5 vs SAPA se llena sobre la diagonal. Lista de los 5 Tucker | `0.98` / Tucker · la más baja · `49/50` | *Tucker* | `fig_replicacion`, `fig_cargas_sapa` |
| E14 Remate | 7:30–7:50 | **Pantalla negra**. "No medimos la extraversión." en sans blanca; "La inferimos." en serif itálica brillante | — | *inferimos* | — |
| E15 Cierre circular | 7:50–8:00 | Regreso a la escena inicial: la cuadrícula y **una sola esfera**. Créditos breves en mono: datos (Open Psychometrics, SAPA/Condon y Revelle), repositorio | `4` / respuesta | — | — |

## Audio

- **Voz:** edge-tts, `es-MX-JorgeNeural` (o `es-MX-DaliaNeural`), una pista por escena. La duración de cada escena se ajusta al audio real más unos silencios.
- **Música:** pad ambiental generado en Python (acordes suaves, sin percusión), a −24 dB debajo de la voz, con *fade in* en la carátula y *fade out* al final.
- **Subtítulos:** `.srt` generado a partir del guion y los tiempos reales (no se queman en el video).
