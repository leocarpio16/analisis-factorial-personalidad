# CLAUDE.md: análisis factorial de la personalidad

Proyecto final de Análisis Multivariado (Lic. en Ciencia de Datos, FES Acatlán, UNAM; prof. Mahil Herrera Maldonado). Alumno: Leo Yahir Carpio Angeles. **Entrega: 9 de diciembre de 2026 por la mañana.**

## Reglas

- **Idioma:** todo en español (código comentado, commits, documentos y video).
- **Solo Python.** No usar R. El documento se compila con Typst.
- **Un bloque = un commit + push.** Al cerrar cada bloque se corre `pytest`, se hace commit y se sube a GitHub.
- **Commits:** en español, en imperativo, con prefijo de tipo: `datos:`, `limpieza:`, `analisis:`, `figuras:`, `doc:`, `video:`, `chore:`. Ejemplo: `analisis: extrae 5 factores con ejes principales y promax`.
- **Repositorio público:** nunca se suben datos crudos, credenciales ni tokens. Los datos se bajan con `scripts/descargar_datos.sh`.
- Hay que terminar antes que pulir. Si algo falla dos veces, me detengo y le planteo opciones a Leo.
- Paradas con Leo solo tras el PRD, la extracción (Big Five), la replicación (SAPA) y el guion. Los demás bloques se cierran con un resumen.

## Decisiones (entrevista del 2026-12-08)

| Tema | Decisión |
|---|---|
| Objetivo | El de la portada, sin cambios (ver PRD.md) |
| Entregables | Documento PDF (~25 pp., estructura de las prácticas 5/6) + video de 8:00 ± 5 s + este repo |
| Datos | Open Psychometrics BIG5 (50 ítems, ~19,719 personas); SAPA (Condon y Revelle) **solo con ítems IPIP del Big Five** |
| Faltantes SAPA | Correlaciones por pares; si la matriz no es definida positiva, se suaviza y se reporta |
| Método | KMO + Bartlett → scree, Kaiser y análisis paralelo → **ejes principales + promax** (técnica de clase); varimax como comparación → congruencia de Tucker |
| Si no salen 5 factores | Se reportan la solución que sugieren los criterios y la de 5 (teoría), y se comparan |
| Documento | Typst con el diseño de la P5 (Inter + Gelasio). Carátula **FES Acatlán**, índice a 2 niveles, cada sección en hoja nueva. Secciones: Objetivo, Introducción, Problemática, Técnica utilizada, Análisis de la técnica, Conclusiones (con limitaciones), Referencias, Anexos |
| Figuras | Una sola versión en **blanco y negro** con el estilo del reel: fondo blanco, líneas finas, número grande en negritas y etiqueta monoespaciada. Se exportan para el PDF y en 1920×1080 para el video |
| Video | 16:9 (1920×1080); voz sintética (edge-tts, es-MX); música ambiente generada en Python; carátula de 4 s |
| Reparto | 0:30 intro · 2:30 cómo funciona el AF · 4:30 proyecto · 0:30 cierre. La audiencia ya vio AF en clase |
| Remate | Pantalla negra: "No medimos la extraversión. / *La inferimos.*" |
| Ítems | Se traducen al español en tablas y figuras |

## Comandos

```bash
source .venv/bin/activate
bash scripts/descargar_datos.sh                 # datos crudos a data/raw/
pytest -q                                       # pruebas
typst compile --font-path documento/fuentes documento/informe.typ documento/CarpioAngeles_Proyecto_AnalisisFactorial.pdf
```

## Estructura

- `src/`: carga, limpieza, supuestos, extracción y replicación. Escribe `data/processed/resultados.json` y `figures/`.
- `notebooks/`: notebook narrativo.
- `documento/`: `informe.typ` (lee `resultados.json`) y las fuentes tipográficas.
- `video/`: guion, storyboard, escenas, audio y render final.
