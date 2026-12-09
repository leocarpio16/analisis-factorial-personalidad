"""Escenas E00 (carátula), E01 (una respuesta) y E15 (cierre circular)."""

from comun import *


class E00(Escena):
    eid = "E00"

    def construct(self):
        cam = Camara(theta=-0.35, phi=0.42, alto=-1.9)
        self.add(nube_de_puntos(cam, rejilla()))
        arriba = mono("UNIVERSIDAD NACIONAL AUTÓNOMA DE MÉXICO  ·  FES ACATLÁN", 20, GRIS)
        titulo = serif("Análisis factorial exploratorio\nde la personalidad", 78)
        datos = mono("Open Psychometrics  ·  SAPA-Project", 24)
        abajo = mono("Leo Yahir Carpio Angeles   ·   Prof. Mahil Herrera Maldonado   ·   Análisis Multivariado   ·   diciembre 2026", 17, GRIS)
        bloque = VGroup(arriba, titulo, datos).arrange(DOWN, buff=0.38).shift(UP * 1.2)
        abajo.to_edge(DOWN, buff=0.45)
        fondo = BackgroundRectangle(bloque, color=WHITE, fill_opacity=0.85, buff=0.35)
        self.play(FadeIn(fondo), FadeIn(bloque, shift=0.1 * UP), FadeIn(abajo), run_time=0.8)
        self.hasta(3.3)
        self.play(FadeOut(VGroup(fondo, bloque, abajo)), run_time=0.6)
        self.cerrar()


class E01(Escena):
    eid = "E01"

    def construct(self):
        cam = Camara(theta=-0.35, phi=0.42, alto=-1.9)
        self.add(nube_de_puntos(cam, rejilla()))
        self.play(cam.theta.animate.set_value(-0.25), run_time=0.45)

        # Cada pregunta: una esfera cae al suelo y sube a su respuesta en una regla de 1 a 5.
        preguntas = ["¿Eres el alma de la fiesta?", "¿Inicias conversaciones?", "¿Te molesta ser el centro de atención?"]
        valores, xs, UNIDAD = [4, 4, 5], [-4.0, -0.2, 3.4], 0.6
        esferas, reglas, numeros, actual = [], [], [], None
        for i, (preg, val, x) in enumerate(zip(preguntas, valores, xs)):
            self.hasta(t_frase(self.eid, i))
            e = EsferaMundo(cam, [x, 0, 6.0], radio=0.36)
            (base,), _ = cam.proyecta([x, 0, 0])
            (cima,), _ = cam.proyecta([x, 0, 5 * UNIDAD])
            regla = VGroup(Line(base, cima, stroke_width=1.6, color=NEGRO),
                           *[Line(LEFT * 0.07, RIGHT * 0.07, stroke_width=1.4, color=NEGRO)
                             .move_to(base + (cima - base) * k / 5) for k in range(1, 6)])
            etiqueta = mono(f"pregunta {i + 1}", 20, GRIS).next_to(base, DOWN, buff=0.3)
            texto = mono(preg, 34).to_edge(UP, buff=0.7)
            salida = [FadeOut(actual, shift=0.2 * UP)] if actual else []
            self.add(e)
            self.play(FadeIn(regla), FadeIn(etiqueta), FadeIn(texto, shift=0.2 * UP), *salida, run_time=0.45)
            actual = texto
            self.play(UpdateFromAlphaFunc(e, lambda m, a: m.pos.__setitem__(2, 6.0 * (1 - a) ** 2)), run_time=0.6,
                      rate_func=linear)
            altura = val * UNIDAD - 0.36
            self.play(UpdateFromAlphaFunc(e, lambda m, a, h=altura: m.pos.__setitem__(2, h * a)), run_time=1.0,
                      rate_func=smooth)
            n = numero_grande(str(val), "respuesta", 76).next_to(e.e, RIGHT, buff=0.3)
            self.play(FadeIn(n, shift=0.1 * RIGHT), run_time=0.4)
            esferas.append(e)
            reglas.append(VGroup(regla, etiqueta))
            numeros.append(n)

        # "Algo dentro de ti contestó las tres": un círculo punteado arriba, unido a las tres esferas.
        self.hasta(t_frase(self.eid, 4))
        centro = UP * 2.6
        algo = DashedVMobject(Circle(radius=0.5, color=NEGRO, stroke_width=1.6), num_dashes=28).move_to(centro)
        hilos = VGroup(*[DashedLine(centro + (e.e.get_center() - centro) / np.linalg.norm(e.e.get_center() - centro) * 0.5,
                                    e.e.get_center() + UP * 0.38, stroke_width=1.1, color=GRIS, dash_length=0.08)
                         for e in esferas])
        self.play(FadeOut(VGroup(*numeros)), FadeOut(actual), Create(algo), run_time=0.8)
        self.play(LaggedStart(*[Create(h) for h in hilos], lag_ratio=0.25), run_time=1.2)

        # "Más de cuarenta mil personas": las esferas bajan, la cámara se aleja y aparece una multitud.
        self.hasta(t_frase(self.eid, 5))
        self.play(FadeOut(VGroup(algo, hilos, *reglas)),
                  *[UpdateFromAlphaFunc(e, lambda m, a, h=e.pos[2]: m.pos.__setitem__(2, h * (1 - a))) for e in esferas],
                  run_time=0.8)
        rng = np.random.default_rng(1)
        multitud = rng.uniform(-10, 10, size=(170, 2))
        mini = VGroup(*[EsferaMundo(cam, [x, y, 0], radio=0.1) for x, y in multitud])
        self.play(FadeIn(mini, lag_ratio=0.01), cam.zoom.animate.set_value(0.8), cam.theta.animate.set_value(-0.05),
                  run_time=2.3)
        self.play(FadeIn(numero_grande("42,722", "personas", 90).to_corner(UR, buff=0.7)), run_time=0.4)
        self.cerrar()


class E15(Escena):
    eid = "E15"

    def construct(self):
        cam = Camara(theta=-0.25, phi=0.42, alto=-1.9)
        self.add(nube_de_puntos(cam, rejilla()))
        self.hasta(t_frase(self.eid, 1))
        e = EsferaMundo(cam, [0, 0, 6.0], radio=0.42)
        self.add(e)
        self.play(UpdateFromAlphaFunc(e, lambda m, a: m.pos.__setitem__(2, 6.0 * (1 - a) ** 2)), run_time=0.8,
                  rate_func=linear)
        n = numero_grande("4", "una sola respuesta", 90).move_to(RIGHT * 1.6 + UP * 0.6)
        self.play(FadeIn(n), run_time=0.4)
        creditos = mono("Datos: Open Psychometrics · SAPA-Project (Condon y Revelle, 2015)   ·   "
                        "github.com/leocarpio16/analisis-factorial-personalidad", 15, GRIS)
        creditos.scale_to_fit_width(min(creditos.width, 13.2)).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(creditos), run_time=0.6)
        self.hasta(DURACION[self.eid] - 0.8)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
