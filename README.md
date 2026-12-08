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
