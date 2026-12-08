# PRD: Análisis factorial exploratorio de la personalidad

**Autor:** Leo Yahir Carpio Angeles · **Materia:** Análisis Multivariado (FES Acatlán, UNAM) · **Profesor:** Mahil Herrera Maldonado
**Fecha:** 8 de diciembre de 2026 · **Entrega:** 9 de diciembre de 2026, por la mañana

## 1. Objetivo

> Aplicar el análisis factorial a las respuestas de cuestionarios de personalidad para encontrar los rasgos ocultos (factores) que explican por qué ciertas preguntas se contestan de forma parecida, y comprobar si aparecen los cinco rasgos del modelo Big Five tanto en los datos de Open Psychometrics como en los del SAPA-Project.

### Preguntas de investigación

1. **¿Las preguntas se contestan en grupos?** Si alguien dice que es "el alma de la fiesta", ¿también tiende a decir que "inicia conversaciones"? ¿Esas coincidencias son tan fuertes que vale la pena buscar qué hay detrás? (KMO y Bartlett)
2. **¿Cuántos rasgos ocultos hacen falta para explicar las respuestas?** ¿Los datos piden cinco, como dice la teoría, o más o menos? (scree plot, Kaiser y análisis paralelo)
3. **¿Esos rasgos son los del Big Five?** Si leemos qué preguntas se juntan en cada factor, ¿reconocemos la Extraversión, el Neuroticismo, la Amabilidad, la Responsabilidad y la Apertura? (cargas con ejes principales y promax)
4. **¿Los rasgos son independientes o van de la mano?** Por ejemplo, ¿quien es más responsable también tiende a ser más amable? (correlaciones entre factores)
5. **¿Aparecen los mismos rasgos con otras personas?** Si otras ~24,000 personas contestan las mismas preguntas, aunque cada una solo responda una parte (SAPA), ¿encontramos los mismos cinco rasgos? (congruencia de Tucker)

## 2. Datos

| | Open Psychometrics (BIG5) | SAPA-Project (Condon y Revelle, 2015) |
|---|---|---|
| Personas | 19,719 | 23,679 |
| Ítems usados | 50 (IPIP, marcadores de Goldberg) | **Los mismos 50 ítems** (clave `IPIP50` de `superKey696.csv`), verificados texto por texto |
| Escala | 1–5 (0 = sin respuesta) | **1–6** |
| Faltantes | Pocos (0 = omitido) | Por diseño (MCAR): cada ítem lo contestan entre 2,503 y 4,466 personas, y cada par entre 289 y 961 (mediana 555) |
| Licencia | Pública, con atribución | CC0 1.0 |
| En el repo | No; se baja con `scripts/descargar_datos.sh` | No; se baja con el mismo script |

**Diferencias que se resuelven al limpiar:**
- Los inversos se recodifican como `6 − x` en BIG5 y `7 − x` en SAPA.
- SAPA puntúa la escala de *estabilidad emocional*. Se alinea para que, en las dos bases, el factor apunte hacia el *neuroticismo*.

## 3. Alcance

**Dentro**
- Limpieza, recodificación y descriptivos de las dos bases.
- KMO (global y por ítem), Bartlett, scree plot, Kaiser y análisis paralelo.
- Extracción por **ejes principales**, rotación **promax** y comparación con varimax. Tabla y heatmap de cargas, comunalidades, correlaciones entre factores y nombres de los factores.
- Replicación en SAPA con correlaciones por pares, revisión y suavizado de la matriz si no es definida positiva, y congruencia de Tucker factor por factor.
- Documento PDF (~25 pp.) y video de 8:00.

**Fuera**
- Análisis factorial confirmatorio (SEM), invarianza de medición y modelos de ítem-respuesta.
- Los otros 646 ítems de SAPA (SPI, HEXACO, etc.).
- Comparaciones por sexo, edad o país, salvo como descriptivos de la muestra.
- Puntuaciones factoriales individuales (como mucho, un descriptivo en el anexo).
- Desarrollo web.

## 4. Entregables

1. **Repositorio público:** github.com/leocarpio16/analisis-factorial-personalidad, con código, pruebas, figuras, guion y documento.
2. **Resultados:** `data/processed/resultados.json` con todas las cifras que citan el documento y el video.
3. **Figuras en B/N** (`figures/`), cada una en PDF para el documento y en PNG de 1920×1080 para el video:
   - heatmap de correlaciones;
   - scree plot con análisis paralelo;
   - heatmap y tabla de cargas;
   - correlaciones entre factores;
   - comparación de cargas BIG5 vs. SAPA con la congruencia de Tucker.
4. **Documento** `documento/CarpioAngeles_Proyecto_AnalisisFactorial.pdf`, con la estructura de las prácticas 5 y 6:
   - Carátula (FES Acatlán) e índice.
   - 1 Objetivo · 2 Introducción · 3 Problemática.
   - 4 Técnica utilizada.
   - 5 Análisis de la técnica (5.x en forma de pregunta).
   - 6 Conclusiones con limitaciones · 7 Referencias.
   - 8 Anexos: código clave, solución varimax e información de la sesión.
5. **Notebook narrativo** `notebooks/analisis.ipynb`, ejecutado.
6. **Video:** `video/guion.md`, `video/storyboard.md`, las escenas y `video/final/analisis_factorial.mp4` (1920×1080, 8:00).

## 5. Criterios de aceptación

| # | Criterio | Cómo se verifica |
|---|---|---|
| A1 | `pytest` pasa: ítems dentro de la escala, inversos recodificados y matriz simétrica, en las dos bases | `pytest -q` |
| A2 | KMO global y Bartlett reportados para las dos bases | `resultados.json` |
| A3 | Número de factores justificado con **al menos dos criterios** (Kaiser y análisis paralelo, más el scree plot) | Figura y tabla |
| A4 | Tabla completa de cargas (50 × k) con comunalidades. Se marca qué ítems cargan ≥ 0.40 en su factor teórico (meta: ≥ 45 de 50 en BIG5) | Tabla en el documento |
| A5 | Matriz de correlaciones entre factores (promax) reportada e interpretada | Tabla y texto |
| A6 | Si la matriz de SAPA no es definida positiva, se reporta su menor valor propio y el suavizado aplicado | `resultados.json` |
| A7 | Congruencia de Tucker por factor reportada (referencia: ≥ 0.95 = factores iguales; 0.85–0.94 = parecidos) | Tabla y figura |
| A8 | Cada número del documento y del video viene de `resultados.json`, no se copia a mano | Revisión |
| A9 | El documento tiene carátula, índice, todas las secciones y cada sección de primer nivel en hoja nueva | PDF |
| A10 | El video dura **8:00 ± 5 s**, mide 1920×1080 y su texto se lee en una pantalla de laptop | `ffprobe` y revisión visual |

## 6. Riesgos y respaldo

| Riesgo | Respaldo |
|---|---|
| La matriz por pares de SAPA no es definida positiva | Suavizado por valores propios (los negativos se llevan a ε y se reescala la diagonal a 1) y se reporta. Si falla, se usan solo las personas que contestaron muchos ítems |
| Ejes principales no converge o hay casos Heywood | Más iteraciones; si persiste, residuos mínimos (`minres`) y se reporta |
| No salen 5 factores claros | Se reportan las dos soluciones, como se decidió en la entrevista |
| El análisis paralelo tarda mucho con n = 19,719 | Se reducen las simulaciones (100) o se hace sobre una submuestra de 5,000 |
| Se acaba el tiempo | Orden de prioridad: análisis → documento → video. El video puede usar animaciones más simples en la parte del proyecto (figuras con zoom y paneo) |
| El render del video es lento | Se baja a 1280×720 o a 30 fps y se renderizan escenas en paralelo |
| Licencia de los datos | No se suben datos crudos al repo público |

## 7. Plan por bloques

| Bloque | Contenido | Tiempo | Parada con Leo |
|---|---|---|---|
| 1. Datos | Descarga (ya verificada), lectura de las dos bases, mapeo de ítems SAPA ↔ BIG5 y textos en español | 20 min | No |
| 2. Limpieza | 0 → NaN, recodificación, alineación de neuroticismo, descriptivos, base limpia y pruebas con datos reales | 30 min | No |
| 3. Supuestos | Heatmap de correlaciones, KMO y Bartlett | 20 min | No |
| 4. Número de factores | Scree plot, Kaiser y análisis paralelo | 25 min | No |
| 5. Extracción BIG5 | Ejes principales + promax, cargas, comunalidades, correlaciones entre factores, nombres y varimax en el anexo | 40 min | **Sí** |
| 6. Replicación SAPA | Matriz por pares, revisión PD y suavizado, extracción y congruencia de Tucker | 40 min | **Sí** |
| 7. Conclusiones | Respuesta a las preguntas de investigación en lenguaje simple y notebook narrativo | 20 min | No |
| 8. Documento | `informe.typ` a partir de la plantilla de la P5 y compilación | 1 h 30 min | No |
| 9. Herramientas de video (Fase 4) | Propuesta de ruta principal y de respaldo | 15 min | Breve |
| 10. Guion y storyboard | ~1,150 palabras y escenas | 40 min | **Sí** |
| 11. Escenas y audio | Animaciones, edge-tts, música y commit por escena | 3–4 h | No |
| 12. Ensamblado | ffmpeg, verificación de 8:00 y revisión visual | 30 min | Entrega |

**Total estimado:** ~9.5–10.5 h. Si se arranca a las 13:30, el análisis estaría hacia las 17:00, el documento hacia las 18:30 y el video hacia las 23:30–00:30.
