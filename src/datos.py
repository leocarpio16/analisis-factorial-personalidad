"""Bloque 1: lectura de las dos bases y mapeo de los ítems de SAPA a los de BIG5."""

import re

import pandas as pd
import pyreadr

from src.config import DATOS_CRUDOS, ITEMS_BIG5

BIG5_CSV = DATOS_CRUDOS / "BIG5" / "data.csv"
BIG5_CODEBOOK = DATOS_CRUDOS / "BIG5" / "codebook.txt"
SAPA_DIR = DATOS_CRUDOS / "SAPA"
SAPA_RDATA = SAPA_DIR / "sapaTempData696items08dec2013thru26jul2014.RData"

ESCALAS_IPIP50 = ["IPIP50Extra", "IPIP50EmoSt", "IPIP50Agree", "IPIP50Consc", "IPIP50Intel"]


def cargar_big5() -> pd.DataFrame:
    """Base de Open Psychometrics: 19,719 personas, 7 variables demográficas y 50 ítems."""
    return pd.read_csv(BIG5_CSV, sep="\t")


def textos_codebook() -> dict[str, str]:
    """Código del ítem -> texto en inglés, leído del codebook."""
    textos = {}
    for linea in BIG5_CODEBOOK.read_text().splitlines():
        m = re.match(r"^([ENACO]\d+)\t(.+)$", linea.strip())
        if m:
            textos[m.group(1)] = m.group(2)
    return textos


def _normaliza(texto: str) -> str:
    texto = texto.strip().rstrip(".").strip("[]").lower().replace("’", "'")
    return texto[2:] if texto.startswith("i ") else texto


def mapa_sapa() -> pd.DataFrame:
    """Empata los 50 ítems IPIP50 de SAPA con los códigos de BIG5 comparando el texto.

    Regresa una tabla con: codigo (E1...), q_sapa, escala_sapa, signo_sapa y ambos textos.
    """
    clave = pd.read_csv(SAPA_DIR / "superKey696.csv", index_col=0, encoding="mac_roman")[ESCALAS_IPIP50]
    clave = clave[(clave != 0).any(axis=1)]
    info = pd.read_csv(SAPA_DIR / "ItemInfo696.csv", index_col=0, encoding="mac_roman")

    por_texto = {_normaliza(t): c for c, t in textos_codebook().items()}
    # SAPA abrevia C6 como "[Forget to put things back]".
    por_texto["forget to put things back"] = "C6"

    filas = []
    for q, fila in clave.iterrows():
        escala = fila[fila != 0].index[0]
        texto = info.loc[q, "Item"]
        filas.append({
            "codigo": por_texto[_normaliza(texto)],
            "q_sapa": q,
            "escala_sapa": escala,
            "signo_sapa": int(fila[escala]),
            "texto_sapa": texto,
        })
    mapa = pd.DataFrame(filas)
    assert sorted(mapa.codigo) == sorted(ITEMS_BIG5), "el mapeo no cubre los 50 ítems"
    return mapa.set_index("codigo").loc[ITEMS_BIG5].reset_index()


def cargar_sapa(mapa: pd.DataFrame) -> pd.DataFrame:
    """Base de SAPA con solo los 50 ítems IPIP, renombrados con los códigos de BIG5."""
    df = next(iter(pyreadr.read_r(SAPA_RDATA).values()))
    renombre = dict(zip(mapa.q_sapa, mapa.codigo))
    demograficas = ["RID", "gender", "age", "country"]
    return df[demograficas + list(mapa.q_sapa)].rename(columns=renombre)
