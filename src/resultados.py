"""Guardado incremental de resultados.json, que alimenta el documento y el video."""

import json

import numpy as np

from src.config import DATOS_PROCESADOS

RUTA = DATOS_PROCESADOS / "resultados.json"


def _a_json(x):
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, np.ndarray):
        return x.tolist()
    raise TypeError(type(x))


def leer() -> dict:
    return json.loads(RUTA.read_text()) if RUTA.exists() else {}


def guardar(seccion: str, datos: dict) -> None:
    """Reemplaza una sección de resultados.json y conserva las demás."""
    todo = leer()
    todo[seccion] = datos
    RUTA.write_text(json.dumps(todo, ensure_ascii=False, indent=2, default=_a_json))
