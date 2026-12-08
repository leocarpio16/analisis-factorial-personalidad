"""Estilo visual compartido por el documento y el video (estética del reel).

Fondo blanco, solo negro y grises, líneas finas. Tres tipografías:
- serif itálica (EB Garamond) para títulos y palabras clave;
- sans negrita (Inter) para los números grandes;
- monoespaciada (IBM Plex Mono) para etiquetas y ejes.
Cada figura se guarda en PDF (documento) y en PNG de 1920×1080 (video).
"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

from src.config import FIGURAS, RAIZ

FUENTES = RAIZ / "documento" / "fuentes"
for f in ["EBGaramond-Italic.ttf", "Inter-Bold.ttf", "Inter-Regular.ttf",
          "IBMPlexMono-Regular.ttf", "IBMPlexMono-Medium.ttf"]:
    font_manager.fontManager.addfont(str(FUENTES / f))

SERIF = "EB Garamond"
SANS = "Inter"
MONO = "IBM Plex Mono"

NEGRO = "#111111"
GRIS = "#8c8c8c"
GRIS_CLARO = "#d4d4d4"
GRIS_TENUE = "#ececec"

TAM = (12.8, 7.2)  # pulgadas; a 150 dpi = 1920×1080
DPI = 150

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "font.family": [MONO, "DejaVu Sans"],
    "font.size": 15,
    "text.color": NEGRO,
    "axes.edgecolor": NEGRO,
    "axes.labelcolor": NEGRO,
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": NEGRO,
    "ytick.color": NEGRO,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "lines.linewidth": 1.4,
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
})


def figura(**kw):
    """Figura 16:9 lista para el video y el documento."""
    return plt.subplots(figsize=TAM, **kw)


def titulo(fig, texto, x=0.05, y=0.93, tam=34):
    """Título en serif itálica, como las palabras clave del reel."""
    fig.text(x, y, texto, family=SERIF, style="italic", size=tam, ha="left", va="top")


def numero_grande(fig, valor, etiqueta, x=0.93, y=0.93, tam=60, ha="right"):
    """Número grande en negritas con su etiqueta monoespaciada debajo."""
    fig.text(x, y, valor, family=SANS, weight="bold", size=tam, ha=ha, va="top")
    fig.text(x, y - tam / 72 / TAM[1] * 1.15, etiqueta, family=MONO, size=15, ha=ha, va="top", color=NEGRO)


def guardar(fig, nombre):
    """Guarda en figures/<nombre>.pdf y figures/<nombre>.png (1920×1080)."""
    FIGURAS.mkdir(exist_ok=True)
    fig.savefig(FIGURAS / f"{nombre}.pdf")
    fig.savefig(FIGURAS / f"{nombre}.png", dpi=DPI)
    plt.close(fig)


def matriz_de_puntos(ax, m, filas, columnas, escala=1.0, max_tam=None):
    """Matriz de puntos: tamaño ∝ |valor|; relleno si es positivo y aro hueco si es negativo."""
    import numpy as np

    m = np.asarray(m, dtype=float)
    nf, nc = m.shape
    if max_tam is None:
        max_tam = (min(TAM[0] * 0.62 / nc, TAM[1] * 0.78 / nf) * 72 * 0.95) ** 2
    yy, xx = np.mgrid[0:nf, 0:nc]
    tam = (np.clip(np.abs(m), 0, 1) / escala) ** 1 * max_tam
    pos = m >= 0
    ax.scatter(xx[pos], yy[pos], s=tam[pos], c=NEGRO, linewidths=0)
    ax.scatter(xx[~pos], yy[~pos], s=tam[~pos], facecolors="white", edgecolors=NEGRO, linewidths=0.8)
    ax.set_xlim(-0.7, nc - 0.3)
    ax.set_ylim(nf - 0.3, -0.7)
    ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    return ax
