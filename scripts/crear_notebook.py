"""Genera notebooks/analisis.ipynb (notebook narrativo) a partir de celdas definidas aquí."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
nb.cells = [
    md("# Análisis factorial exploratorio de la personalidad\n"
       "**Open Psychometrics y SAPA-Project** · Leo Yahir Carpio Angeles · Análisis Multivariado, FES Acatlán · diciembre 2026\n\n"
       "> **Objetivo.** Aplicar el análisis factorial a las respuestas de cuestionarios de personalidad para encontrar los rasgos ocultos "
       "(factores) que explican por qué ciertas preguntas se contestan de forma parecida, y comprobar si aparecen los cinco rasgos del "
       "modelo Big Five tanto en los datos de Open Psychometrics como en los del SAPA-Project.\n\n"
       "Este notebook corre el análisis completo (`src/pipeline.py`) y muestra los resultados bloque por bloque."),
    code("import os, sys, json\nfrom pathlib import Path\n"
         "RAIZ = Path.cwd().parent if Path.cwd().name == 'notebooks' else Path.cwd()\nos.chdir(RAIZ); sys.path.insert(0, str(RAIZ))\n"
         "import warnings; warnings.filterwarnings('ignore')\nimport pandas as pd\nfrom IPython.display import Image, display\n"
         "from src import pipeline\npd.set_option('display.width', 160)"),
    md("## 1. Datos\nLas dos bases usan **las mismas 50 preguntas** (marcadores IPIP de Goldberg). En SAPA las encontramos con la clave `IPIP50` "
       "y las empatamos por texto con las de Open Psychometrics."),
    code("pipeline.bloque1()\npd.read_csv('data/processed/mapa_items.csv')[['codigo','rasgo','inverso','q_sapa','texto_es']].head(12)"),
    md("## 2. Limpieza\nEl 0 significa \"sin respuesta\". Quitamos a quien contestó lo mismo en las 50 preguntas (hay preguntas invertidas, así que eso "
       "indica que no leyó) y recodificamos las preguntas inversas para que todas apunten en la dirección de su rasgo. "
       "SAPA usa una escala de 1 a 6 y puntúa *estabilidad*: la alineamos para que el factor apunte a *neuroticismo*."),
    code("pipeline.bloque2()\nR = json.load(open('data/processed/resultados.json'))\npd.DataFrame(R['limpieza'])"),
    md("## 3. ¿Las preguntas se contestan en grupos?"),
    code("pipeline.bloque3()\ndisplay(Image('figures/fig_correlaciones.png', width=900))"),
    md("## 4. ¿Cuántos rasgos ocultos hacen falta?"),
    code("pipeline.bloque4()\ndisplay(Image('figures/fig_scree.png', width=900))"),
    md("## 5. ¿Esos rasgos son los del Big Five? ¿Van de la mano?"),
    code("pipeline.bloque5()\ndisplay(Image('figures/fig_cargas.png', width=900))\ndisplay(Image('figures/fig_phi.png', width=900))\n"
         "pd.read_csv('data/processed/cargas_big5_promax.csv', index_col=0).iloc[:, :7]"),
    md("## 6. ¿Aparecen los mismos rasgos con otras personas? (SAPA)"),
    code("pipeline.bloque6()\ndisplay(Image('figures/fig_replicacion.png', width=900))\ndisplay(Image('figures/fig_cargas_sapa.png', width=900))"),
    md("## 7. Conclusiones\n"
       "1. **Sí, las preguntas se contestan en grupos.** Las del mismo rasgo correlacionan en promedio 0.35 y las de rasgos distintos 0.09; "
       "el KMO de 0.91 es \"maravilloso\". Vale la pena buscar qué hay detrás.\n"
       "2. **Hacen falta cinco rasgos.** Los criterios automáticos no coinciden (codo 5, MAP 6, paralelo 7, Kaiser 8), pero los factores "
       "que sobran no son rasgos nuevos: uno junta preguntas redactadas al revés y otro dos preguntas casi idénticas sobre vocabulario.\n"
       "3. **Son los del Big Five.** Con ejes principales y promax, 47 de las 50 preguntas cargan al menos 0.40 en su propio rasgo y "
       "ninguna carga fuerte en otro. Las tres más débiles son N4, A10 y O9.\n"
       "4. **Los rasgos van un poco de la mano.** El neuroticismo va en contra de la extraversión y de la responsabilidad (−0.31); el resto "
       "de las correlaciones es pequeña y positiva. Por eso conviene una rotación oblicua, aunque promax y varimax den casi lo mismo.\n"
       "5. **Se replican con otras personas.** En SAPA, con solo unas 6 respuestas por persona, aparecen los mismos cinco factores "
       "(Tucker 0.98–0.99, 49 de 50 preguntas en su rasgo).\n\n"
       "**Limitaciones:** las dos muestras son voluntarios en internet (sobre todo jóvenes y de países angloparlantes); el KMO no es "
       "confiable con correlaciones por pares; el análisis es exploratorio, no confirmatorio."),
]
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "notebooks/analisis.ipynb")
