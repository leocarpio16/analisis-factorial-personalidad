"""Figuras del proyecto en la estética del reel (ver src/estilo.py)."""

import numpy as np

from src import estilo as e
from src.config import ITEMS_BIG5, RASGOS


def _separadores(ax, n, cada=10, horizontal=True, vertical=True):
    for k in range(cada, n, cada):
        if vertical:
            ax.axvline(k - 0.5, color=e.GRIS_CLARO, lw=0.6, zorder=0)
        if horizontal:
            ax.axhline(k - 0.5, color=e.GRIS_CLARO, lw=0.6, zorder=0)


def correlaciones(r, kmo_global, nombre="fig_correlaciones", titulo="correlaciones", etiqueta_n=""):
    fig = e.plt.figure(figsize=e.TAM)
    ax = fig.add_axes([0.13, 0.04, 0.5, 0.9])
    r = np.array(r, dtype=float)
    np.fill_diagonal(r, 0)  # la diagonal (r = 1) no informa nada
    e.matriz_de_puntos(ax, r, ITEMS_BIG5, ITEMS_BIG5)
    _separadores(ax, 50)
    ax.set_xticks([])
    ax.set_yticks([4.5 + 10 * i for i in range(5)])
    ax.set_yticklabels(list(RASGOS.values()), size=12)
    for i, letra in enumerate(RASGOS):
        ax.text(4.5 + 10 * i, -1.6, letra, ha="center", va="bottom", size=13)
    e.titulo(fig, titulo, x=0.66, y=0.9)
    e.numero_grande(fig, f"{kmo_global:.2f}", "KMO", x=0.66, y=0.72, ha="left", tam=72)
    fig.text(0.66, 0.38, "● correlación positiva\n○ correlación negativa\ntamaño = |r|" + etiqueta_n,
             size=13, va="top", linespacing=1.8)
    e.guardar(fig, nombre)


def scree(vp, azar, criterios, k_elegido, nombre="fig_scree", mostrar=15):
    """Scree plot con el análisis paralelo; criterios = {"nombre": k}."""
    fig, ax = e.figura()
    fig.subplots_adjust(left=0.08, right=0.62, top=0.78, bottom=0.12)
    x = np.arange(1, mostrar + 1)
    ax.axhline(1, color=e.GRIS, lw=0.8, ls=(0, (2, 3)))
    ax.text(mostrar, 1.12, "Kaiser = 1", va="bottom", ha="right", size=12, color=e.GRIS)
    ax.plot(x, azar[:mostrar], color=e.GRIS, lw=1, ls=(0, (4, 3)), zorder=1)
    ax.scatter(x, azar[:mostrar], s=46, facecolors="white", edgecolors=e.GRIS, lw=1, zorder=2)
    ax.plot(x, vp[:mostrar], color=e.NEGRO, lw=1.4, zorder=3)
    ax.scatter(x, vp[:mostrar], s=70, color=e.NEGRO, zorder=4)
    ax.scatter([k_elegido], [vp[k_elegido - 1]], s=420, facecolors="none", edgecolors=e.NEGRO, lw=0.8, zorder=5)
    ax.set_xticks(x)
    ax.set_xlabel("factor")
    ax.set_ylabel("valor propio")
    ax.set_ylim(0, max(vp[0] * 1.08, 2))
    e.titulo(fig, "¿cuántos factores?", x=0.08, y=0.93)
    e.numero_grande(fig, str(k_elegido), "factores · el codo", x=0.68, y=0.78, ha="left", tam=96)
    lineas = "\n".join(f"{c:<16}{k:>3}" for c, k in criterios.items())
    fig.text(0.68, 0.44, lineas, size=14, va="top", linespacing=1.9)
    ax.text(mostrar, vp[0] * 0.98, "● datos reales\n○ azar (percentil 95)", ha="right", va="top", size=12,
            linespacing=1.8, color=e.GRIS)
    e.guardar(fig, nombre)


def cargas(patron, n_ok, nombre="fig_cargas", titulo="cargas factoriales", etiqueta="ítems en su rasgo (≥ 0.40)"):
    """Matriz de puntos factores × ítems: tamaño = |carga|, relleno = positiva, aro = negativa."""
    fig = e.plt.figure(figsize=e.TAM)
    ax = fig.add_axes([0.15, 0.12, 0.82, 0.56])
    m = np.asarray(patron, dtype=float).T
    nf, nc = m.shape
    e.matriz_de_puntos(ax, m, None, None, max_tam=(1.0 * 0.82 * e.TAM[0] / nc * 72) ** 2)
    ax.set_aspect("auto")
    _separadores(ax, nc, horizontal=False)
    ax.set_yticks(range(nf))
    ax.set_yticklabels(list(patron.columns), size=13)
    ax.set_xticks([4.5 + 10 * i for i in range(nc // 10)])
    ax.set_xticklabels([f"ítems {l}" for l in RASGOS][: nc // 10], size=12)
    e.titulo(fig, titulo, x=0.05, y=0.93)
    e.numero_grande(fig, n_ok, etiqueta, x=0.95, y=0.93, ha="right", tam=72)
    fig.text(0.05, 0.75, "● carga positiva   ○ carga negativa   tamaño = |carga|", size=12, color=e.GRIS)
    e.guardar(fig, nombre)


def correlaciones_factores(phi, nombre="fig_phi"):
    """Triángulo inferior de Φ con puntos y valores."""
    fig = e.plt.figure(figsize=e.TAM)
    ax = fig.add_axes([0.2, 0.08, 0.42, 0.75])
    m = np.asarray(phi, dtype=float)
    k = m.shape[0]
    tri = np.tril(m, -1)
    e.matriz_de_puntos(ax, tri, None, None, max_tam=(0.62 * 0.42 * e.TAM[0] / k * 72) ** 2 * 1.6)
    for i in range(k):
        for j in range(i):
            ax.text(j, i + 0.38, f"{m[i, j]:+.2f}", ha="center", va="top", size=12)
    ax.set_xticks(range(k))
    ax.set_xticklabels([n[:4] + "." for n in phi.columns], size=12)
    ax.set_yticks(range(k))
    ax.set_yticklabels(list(phi.index), size=13)
    ax.set_xlim(-0.6, k - 1.4)
    ax.set_ylim(k - 0.4, 0.6)
    i, j = np.unravel_index(np.argmax(np.abs(tri)), tri.shape)
    e.titulo(fig, "¿los rasgos van de la mano?", x=0.05, y=0.95)
    e.numero_grande(fig, f"{m[i, j]:+.2f}", f"{phi.index[i]} · {phi.columns[j]}", x=0.68, y=0.62, ha="left", tam=72)
    fig.text(0.68, 0.36, "correlación entre factores\n(rotación promax)", size=13, va="top", linespacing=1.8)
    e.guardar(fig, nombre)


def comparacion(c_big5, c_sapa, tucker, nombre="fig_replicacion"):
    """Cada punto es una carga (ítem × factor): BIG5 en x, SAPA en y. Cerca de la diagonal = se replica."""
    fig = e.plt.figure(figsize=e.TAM)
    ax = fig.add_axes([0.08, 0.1, 0.44, 0.72])
    x = np.asarray(c_big5, dtype=float)
    y = np.asarray(c_sapa, dtype=float)
    letras = np.array([i[0] for i in c_big5.index])
    propio = np.zeros_like(x, dtype=bool)
    for j, l in enumerate(RASGOS):
        propio[letras == l, j] = True
    ax.plot([-0.4, 0.9], [-0.4, 0.9], color=e.GRIS, lw=0.8, ls=(0, (2, 3)), zorder=0)
    ax.scatter(x[~propio], y[~propio], s=22, facecolors="white", edgecolors=e.GRIS, lw=0.8)
    ax.scatter(x[propio], y[propio], s=46, color=e.NEGRO)
    ax.set_xlim(-0.4, 0.9)
    ax.set_ylim(-0.4, 0.9)
    ax.set_aspect("equal")
    ax.set_xlabel("carga en Open Psychometrics")
    ax.set_ylabel("carga en SAPA")
    e.titulo(fig, "¿se repiten los rasgos?", x=0.05, y=0.96)
    e.numero_grande(fig, f"{np.min(tucker):.2f}", "congruencia de Tucker · la más baja", x=0.6, y=0.8, ha="left", tam=72)
    lineas = "\n".join(f"{n:<17}{v:.3f}" for n, v in zip(c_big5.columns, tucker))
    fig.text(0.6, 0.52, lineas, size=14, va="top", linespacing=1.9)
    fig.text(0.6, 0.17, "● carga en su propio rasgo\n○ carga en otro rasgo", size=12, va="top",
             linespacing=1.8, color=e.GRIS)
    e.guardar(fig, nombre)
