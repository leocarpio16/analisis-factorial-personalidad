"""Constantes del proyecto: rutas, ítems del Big Five y su dirección."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DATOS_CRUDOS = RAIZ / "data" / "raw"
DATOS_PROCESADOS = RAIZ / "data" / "processed"
FIGURAS = RAIZ / "figures"

RASGOS = {
    "E": "Extraversión",
    "N": "Neuroticismo",
    "A": "Amabilidad",
    "C": "Responsabilidad",
    "O": "Apertura",
}

# Los 50 ítems del IPIP Big Five de Open Psychometrics (E1..E10, N1..N10, ...).
ITEMS_BIG5 = [f"{r}{i}" for r in RASGOS for i in range(1, 11)]

# Ítems redactados en sentido contrario al rasgo (codebook de BIG5.zip).
# Se revisa contra el codebook en el bloque 1.
INVERSOS_BIG5 = [
    "E2", "E4", "E6", "E8", "E10",
    "N2", "N4",
    "A1", "A3", "A5", "A7",
    "C2", "C4", "C6", "C8",
    "O2", "O4", "O6",
]

LIKERT_MIN, LIKERT_MAX = 1, 5
