# Análisis factorial exploratorio de la personalidad

**Datos de Open Psychometrics y SAPA-Project.** Proyecto final de Análisis Multivariado (Lic. en Ciencia de Datos, FES Acatlán, UNAM). Autor: Leo Yahir Carpio Angeles. Profesor: Mahil Herrera Maldonado. Diciembre de 2026.

## Objetivo

Aplicar el análisis factorial a las respuestas de cuestionarios de personalidad para encontrar los rasgos ocultos (factores) que explican por qué ciertas preguntas se contestan de forma parecida, y comprobar si aparecen los cinco rasgos del modelo Big Five tanto en los datos de Open Psychometrics como en los del SAPA-Project.

## Cómo reproducirlo

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
bash scripts/descargar_datos.sh
pytest -q
```

## Datos

- **Open Psychometrics, Big Five (IPIP de 50 ítems):** <https://openpsychometrics.org/_rawdata/>
- **SAPA-Project:** Condon, D. M., y Revelle, W. (2015). *Selected personality data from the SAPA-Project: 08Dec2013 to 26Jul2014*. Harvard Dataverse. doi:10.7910/DVN/SD7SVE

Los datos crudos no se incluyen en el repositorio.

## Resultados principales

| Pregunta | Respuesta |
|---|---|
| ¿Las preguntas se contestan en grupos? | Sí. r promedio 0.35 dentro de cada rasgo vs. 0.09 entre rasgos; KMO = 0.91 |
| ¿Cuántos factores? | 5. Codo 5, MAP 6, paralelo 7, Kaiser 8; los factores extra son artefactos (redacción inversa y un doblete) |
| ¿Son los del Big Five? | Sí. Ejes principales + promax: 47/50 ítems cargan ≥ 0.40 en su rasgo, sin cargas cruzadas ≥ 0.30 |
| ¿Van de la mano? | Un poco. Neuroticismo con extraversión y responsabilidad: −0.31 |
| ¿Se replican en SAPA? | Sí. 49/50 ítems en su rasgo; congruencia de Tucker 0.984–0.992 |

## Estructura

- `src/`: análisis (`python -m src.pipeline`) y datos del documento (`python -m src.documento`).
- `documento/`: informe en Typst → `CarpioAngeles_Proyecto_AnalisisFactorial.pdf`.
- `notebooks/analisis.ipynb`: notebook narrativo ejecutado.
- `video/`: guion, storyboard, escenas en Manim, voz (edge-tts) y ensamblado.

## Video

```bash
python video/audio.py --rate "+7%"      # voz por escena y tiempos de cada palabra
cd video && ./render_final.sh            # escenas a 1080p30 (Manim)
python ensamblar.py                      # une escenas + voz + música, .srt y verificación de 8:00
```
