"""Piezas comunes de las escenas: estilo del reel, cámara en perspectiva y sincronía con la voz."""

import json
from pathlib import Path

import manimpango
import numpy as np
from manim import *

VIDEO = Path(__file__).resolve().parent
RAIZ = VIDEO.parent
FUENTES = RAIZ / "documento" / "fuentes"
for f in ["EBGaramond-Italic.ttf", "Inter-Bold.ttf", "Inter-Regular.ttf", "IBMPlexMono-Regular.ttf",
          "IBMPlexMono-Medium.ttf"]:
    manimpango.register_font(str(FUENTES / f))

SERIF, SANS, MONO = "EB Garamond", "Inter", "IBM Plex Mono"
NEGRO, GRIS, GRIS_CLARO, GRIS_TENUE = "#111111", "#8c8c8c", "#cfcfcf", "#ececec"

config.background_color = WHITE
import os
if os.environ.get("PREVIEW"):
    config.pixel_width, config.pixel_height, config.frame_rate = 854, 480, 15
else:
    config.pixel_width, config.pixel_height, config.frame_rate = 1920, 1080, 30

R = json.loads((RAIZ / "data" / "processed" / "resultados.json").read_text())
TIEMPOS = json.loads((VIDEO / "audio" / "tiempos.json").read_text())

# ------------------------------------------------------------------ línea de tiempo
TOTAL, CARATULA, ENTRADA = 480.0, 4.0, 0.45
ESCENAS = [e for e in TIEMPOS if e != "E00"]
_holgura = (TOTAL - CARATULA - sum(TIEMPOS[e]["voz"] for e in ESCENAS) - ENTRADA * len(ESCENAS)) / len(ESCENAS)
DURACION = {"E00": CARATULA, **{e: round(ENTRADA + TIEMPOS[e]["voz"] + _holgura, 3) for e in ESCENAS}}


def t_clave(eid, clave):
    return ENTRADA + TIEMPOS[eid]["claves"][clave]


def t_frase(eid, i):
    return ENTRADA + TIEMPOS[eid]["frases"][i]["t"]


# ------------------------------------------------------------------ textos
def mono(texto, tam=26, color=NEGRO, **kw):
    return Text(texto, font=MONO, font_size=tam, color=color, **kw)


def serif(texto, tam=72, color=NEGRO, **kw):
    return Text(texto, font=SERIF, slant=ITALIC, font_size=tam, color=color, **kw)


def sans(texto, tam=110, color=NEGRO, **kw):
    return Text(texto, font=SANS, weight=BOLD, font_size=tam, color=color, **kw)


def numero_grande(valor, etiqueta, tam=120):
    """Número en negritas con su etiqueta monoespaciada debajo (como «3,1 / pérdida» del reel)."""
    n = sans(valor, tam)
    e = mono(etiqueta, 26).next_to(n, DOWN, buff=0.12, aligned_edge=LEFT)
    return VGroup(n, e)


def palabra_clave(texto, tam=84):
    return serif(texto, tam).to_edge(UP, buff=0.55)


# ------------------------------------------------------------------ cámara en perspectiva
class Camara:
    """Proyección de un mundo 3D (z hacia arriba) a la pantalla de Manim.

    theta: giro alrededor del eje z; phi: inclinación (0 = a ras del suelo, π/2 = desde arriba);
    dist: distancia de la cámara; foco: punto del mundo que queda en el centro; zoom: escala.
    """

    def __init__(self, theta=-0.35, phi=0.42, dist=14.0, zoom=1.0, foco=(0, 0, 0), alto=-0.6):
        self.theta, self.phi, self.dist, self.zoom = ValueTracker(theta), ValueTracker(phi), dist, ValueTracker(zoom)
        self.foco = np.array(foco, dtype=float)
        self.alto = alto  # desplazamiento vertical del centro en pantalla

    def proyecta(self, p):
        p = np.atleast_2d(np.asarray(p, dtype=float)) - self.foco
        th, ph, z = self.theta.get_value(), self.phi.get_value(), self.zoom.get_value()
        x = p[:, 0] * np.cos(th) - p[:, 1] * np.sin(th)
        y = p[:, 0] * np.sin(th) + p[:, 1] * np.cos(th)
        prof = y * np.cos(ph) - p[:, 2] * np.sin(ph) + self.dist
        alto = y * np.sin(ph) + p[:, 2] * np.cos(ph)
        s = self.dist / np.clip(prof, 0.5, None) * z
        return np.c_[x * s, alto * s + self.alto, np.zeros(len(x))], s


def rejilla(paso=0.7, medio=11.0):
    v = np.arange(-medio, medio + 1e-9, paso)
    return np.array([[x, y, 0.0] for x in v for y in v])


def nube_de_puntos(cam, puntos, radio=0.022, color=GRIS, opacidad=1.0):
    """Puntos del suelo proyectados; se redibujan cuando la cámara se mueve."""
    def dibuja():
        q, s = cam.proyecta(puntos)
        visibles = (np.abs(q[:, 0]) < 8.6) & (np.abs(q[:, 1]) < 4.9) & (s > 0.25)
        return VGroup(*[Dot(p, radius=radio * k, color=color, fill_opacity=opacidad, stroke_width=0)
                        for p, k in zip(q[visibles], s[visibles])])
    return always_redraw(dibuja)


def esfera(radio=0.5, color=NEGRO):
    """Esfera negra mate: disco con un brillo tenue arriba a la izquierda."""
    cuerpo = Circle(radius=radio, fill_color=color, fill_opacity=1, stroke_width=0)
    brillo = VGroup(*[Circle(radius=radio * k, fill_color=WHITE, fill_opacity=0.035, stroke_width=0)
                      .move_to(cuerpo.get_center() + radio * np.array([-0.32, 0.36, 0]) * (1 - k))
                      for k in np.linspace(0.15, 0.65, 6)])
    return VGroup(cuerpo, brillo)


def sombra(radio=0.5):
    """Sombra suave: varias elipses grises superpuestas."""
    return VGroup(*[Ellipse(width=2 * radio * k, height=0.55 * radio * k, fill_color=BLACK,
                            fill_opacity=0.05, stroke_width=0) for k in np.linspace(0.6, 1.6, 6)])


class EsferaMundo(VGroup):
    """Esfera con sombra anclada a un punto del mundo; se proyecta con la cámara en cada fotograma."""

    def __init__(self, cam, pos, radio=0.35, **kw):
        super().__init__(**kw)
        self.cam, self.pos, self.radio = cam, np.array(pos, dtype=float), radio
        self.s = sombra(radio)
        self.e = esfera(radio)
        self.add(self.s, self.e)
        self.add_updater(lambda m: m.actualiza())
        self.actualiza()

    def actualiza(self):
        piso = self.pos * np.array([1, 1, 0])
        (q_piso,), (k_piso,) = self.cam.proyecta(piso)
        (q,), (k,) = self.cam.proyecta(self.pos + np.array([0, 0, self.radio]))
        self.s.become(sombra(self.radio * k_piso).move_to(q_piso))
        self.e.become(esfera(self.radio * k).move_to(q))
        return self


class Escena(Scene):
    """Escena sincronizada con su pista de voz: self.hasta(t) espera hasta el segundo t de la escena."""

    eid = "E00"

    def hasta(self, t):
        falta = t - self.renderer.time
        if falta > 1 / 30:
            self.wait(falta)

    def cerrar(self):
        self.hasta(DURACION[self.eid])

    def clave(self, texto, nombre=None, tam=84, esquina=None):
        """Muestra la palabra clave cuando la voz la dice; devuelve el mobject."""
        self.hasta(t_clave(self.eid, nombre or texto))
        m = palabra_clave(texto, tam)
        if esquina is not None:
            m.to_corner(esquina, buff=0.55)
        self.play(FadeIn(m, shift=0.15 * UP), run_time=0.5)
        return m


# ------------------------------------------------------------------ datos del proyecto
import pandas as pd

PROC = RAIZ / "data" / "processed"
RASGOS = ["Extraversión", "Neuroticismo", "Amabilidad", "Responsabilidad", "Apertura"]
ITEMS = [f"{l}{i}" for l in "ENACO" for i in range(1, 11)]
CARGAS = pd.read_csv(PROC / "cargas_big5_promax.csv", index_col=0)
CARGAS_SAPA = pd.read_csv(PROC / "cargas_sapa_promax.csv", index_col=0)
RBIG5 = pd.read_csv(PROC / "r_big5.csv", index_col=0)


def centros_grupos(radio=2.3, centro=LEFT * 1.9 + DOWN * 0.45):
    angulos = np.pi / 2 + np.arange(5) * 2 * np.pi / 5
    return [centro + radio * np.array([np.cos(a), np.sin(a), 0]) for a in angulos]


def posiciones_grupos(radio=2.3, centro=LEFT * 1.9 + DOWN * 0.45, semilla=3):
    """Lugar de cada pregunta cuando ya formó grupos: cerca del centro de su rasgo, más cerca si carga más."""
    rng = np.random.default_rng(semilla)
    centros = centros_grupos(radio, centro)
    pos = {}
    for k, l in enumerate("ENACO"):
        for i in range(1, 11):
            item = f"{l}{i}"
            carga = abs(CARGAS.loc[item, RASGOS[k]])
            ang = rng.uniform(0, 2 * np.pi)
            dist = 0.25 + (1 - carga) * 0.95
            pos[item] = centros[k] + dist * np.array([np.cos(ang), np.sin(ang), 0])
    return pos


def posiciones_revueltas(semilla=7):
    rng = np.random.default_rng(semilla)
    return {it: np.array([rng.uniform(-6.3, 2.6), rng.uniform(-3.3, 2.4), 0]) for it in ITEMS}


def fondo_plano(paso=0.5, color=GRIS_TENUE):
    """Rejilla de puntos vista desde arriba (la cámara del reel ya subió)."""
    xs, ys = np.arange(-7.5, 7.6, paso), np.arange(-4.25, 4.3, paso)
    return VGroup(*[Dot([x, y, 0], radius=0.018, color=GRIS_CLARO, stroke_width=0) for x in xs for y in ys])


def bolita(p, r=0.11, color=NEGRO):
    return Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0).move_to(p)
