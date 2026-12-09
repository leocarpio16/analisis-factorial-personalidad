"""Escenas E02–E06: cómo funciona el análisis factorial."""

from comun import *


class E02(Escena):
    """Correlación: 50 preguntas revueltas que se acercan cuando suben y bajan juntas, hasta formar grupos."""
    eid = "E02"

    def construct(self):
        # Transición desde la cuadrícula en perspectiva: la cámara sube hasta verla desde arriba.
        cam = Camara(theta=-0.05, phi=0.42, alto=-1.9, zoom=0.8)
        piso = nube_de_puntos(cam, rejilla(paso=0.7, medio=12), color=GRIS_CLARO)
        self.add(piso)
        self.play(cam.phi.animate.set_value(1.5), cam.theta.animate.set_value(0.0),
                  cam.zoom.animate.set_value(1.0), run_time=1.6, rate_func=smooth)
        self.remove(piso)
        fondo = fondo_plano()
        self.add(fondo)

        rev = posiciones_revueltas()
        puntos = {it: bolita(rev[it]) for it in ITEMS}
        self.play(LaggedStart(*[GrowFromCenter(p) for p in puntos.values()], lag_ratio=0.03), run_time=1.6)
        self.hasta(t_frase(self.eid, 1))
        cuenta = numero_grande("50", "preguntas", 90).move_to([4.0, 2.6, 0], aligned_edge=UL)
        self.play(FadeIn(cuenta), run_time=0.4)

        # "Toma dos preguntas": E1 y E7
        self.hasta(t_frase(self.eid, 2))
        a, b = puntos["E1"], puntos["E7"]
        ta = mono("soy el alma de la fiesta", 20).next_to(a, DOWN, buff=0.15)
        tb = mono("hablo con mucha gente en las fiestas", 20).next_to(b, DOWN, buff=0.15)
        otros = VGroup(*[p for it, p in puntos.items() if it not in ("E1", "E7")])
        self.play(otros.animate.set_opacity(0.18), a.animate.scale(1.8), b.animate.scale(1.8),
                  FadeIn(ta), FadeIn(tb), run_time=0.8)
        linea = always_redraw(lambda: Line(a.get_center(), b.get_center(), stroke_width=1.4, color=NEGRO))
        self.play(Create(linea), run_time=0.6)

        # "Acércalas. Eso es una correlación."
        self.hasta(t_frase(self.eid, 3))
        medio = (a.get_center() + b.get_center()) / 2
        self.play(a.animate.move_to(medio + LEFT * 0.7), b.animate.move_to(medio + RIGHT * 0.7),
                  ta.animate.next_to(medio + LEFT * 0.7, UP, buff=0.25),
                  tb.animate.next_to(medio + RIGHT * 0.7, DOWN, buff=0.25), run_time=1.2)
        r = RBIG5.loc["E1", "E7"]
        nr = numero_grande(f"{r:.2f}", "r · E1 con E7", 90).next_to(cuenta, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(FadeIn(nr), run_time=0.4)
        kw = self.clave("correlación")

        # "Haz lo mismo con las 1,225 parejas": líneas tenues entre las parejas con r > 0.3
        self.hasta(t_frase(self.eid, 4))
        self.play(FadeOut(VGroup(ta, tb, linea, kw)), a.animate.scale(1 / 1.8), b.animate.scale(1 / 1.8),
                  otros.animate.set_opacity(1), run_time=0.6)
        pares = [(i, j) for k, i in enumerate(ITEMS) for j in ITEMS[k + 1:] if abs(RBIG5.loc[i, j]) > 0.3]
        lineas = VGroup(*[always_redraw(lambda i=i, j=j: Line(puntos[i].get_center(), puntos[j].get_center(),
                                                               stroke_width=0.6, color=GRIS, stroke_opacity=0.5))
                          for i, j in pares])
        nuevo = numero_grande("1,225", "parejas", 90).move_to(nr, aligned_edge=UL)
        self.play(FadeIn(lineas, lag_ratio=0.01), FadeOut(nr), FadeIn(nuevo), run_time=1.4)

        # "Y los cincuenta puntos ya no están revueltos: forman grupos."
        self.hasta(t_frase(self.eid, 5))
        grupos = posiciones_grupos()
        self.play(*[p.animate.move_to(grupos[it]) for it, p in puntos.items()], run_time=2.4, rate_func=smooth)
        media = numero_grande(f"{R['supuestos_big5']['r_media_mismo_rasgo']:.2f}", "r promedio\nmismo rasgo", 90)
        media.move_to(nuevo, aligned_edge=UL)
        self.play(FadeOut(lineas), FadeOut(nuevo), FadeIn(media), run_time=0.8)
        self.cerrar()


class E03(Escena):
    """Factor latente: detrás de cada grupo hay algo que nadie midió."""
    eid = "E03"

    def construct(self):
        self.add(fondo_plano())
        grupos = posiciones_grupos()
        puntos = {it: bolita(grupos[it]) for it in ITEMS}
        self.add(*puntos.values())
        self.wait(0.3)

        # "Porque detrás de cada grupo hay algo..."
        self.hasta(t_frase(self.eid, 1))
        centros = centros_grupos()
        factores = VGroup(*[DashedVMobject(Circle(radius=1.3, color=NEGRO, stroke_width=1.4), num_dashes=44)
                            .move_to(c) for c in centros])
        self.play(LaggedStart(*[Create(f) for f in factores], lag_ratio=0.2), run_time=2.0)

        # "No lo ves. No lo preguntaste. Nadie lo midió." -> los círculos laten
        self.hasta(t_frase(self.eid, 2))
        self.play(factores.animate.scale(1.06), rate_func=there_and_back, run_time=1.2)
        kw = self.clave("factor latente", esquina=UR)

        # "El modelo lo dice así..."
        self.hasta(t_frase(self.eid, 4))
        modelo = mono("respuesta = carga × factor común + parte propia", 30)
        modelo.scale(0.8).to_corner(DR, buff=0.5)
        fondo_m = BackgroundRectangle(modelo, color=WHITE, fill_opacity=0.9, buff=0.15)
        self.play(FadeIn(fondo_m), Write(modelo), run_time=1.5)

        # "El factor hace a las preguntas": flechas del centro del factor a cada pregunta
        self.hasta(t_frase(self.eid, 5))
        flechas = VGroup()
        for k, l in enumerate("ENACO"):
            for i in range(1, 11):
                it = f"{l}{i}"
                d = grupos[it] - centros[k]
                if np.linalg.norm(d) > 0.2:
                    flechas.add(Arrow(centros[k], grupos[it] - d / np.linalg.norm(d) * 0.12, buff=0,
                                      stroke_width=1.2, color=NEGRO, tip_length=0.09, max_tip_length_to_length_ratio=0.25))
        centro_pts = VGroup(*[Dot(c, radius=0.06, color=NEGRO) for c in centros])
        self.play(FadeIn(centro_pts), LaggedStart(*[GrowArrow(f) for f in flechas], lag_ratio=0.02), run_time=2.0)
        self.cerrar()


class E04(Escena):
    """Carga: la flecha del factor a la pregunta; comunalidad y unicidad."""
    eid = "E04"

    def construct(self):
        self.add(fondo_plano())
        x0 = -5.6
        factor = DashedVMobject(Circle(radius=0.75, color=NEGRO, stroke_width=1.6), num_dashes=30).move_to([x0, 0, 0])
        nombre = mono("Extraversión", 22).next_to(factor, DOWN, buff=0.2)
        items = [f"E{i}" for i in range(1, 11)]
        ys = np.linspace(3.0, -3.3, 10)
        textos_cortos = {"E1": "alma de la fiesta", "E2": "no hablo mucho", "E3": "cómodo con la gente",
                         "E4": "en segundo plano", "E5": "inicio conversaciones", "E6": "poco que decir",
                         "E7": "hablo con mucha gente", "E8": "no llamar la atención", "E9": "centro de atención",
                         "E10": "callado con desconocidos"}
        filas = {}
        for it, y in zip(items, ys):
            c = CARGAS.loc[it, "Extraversión"]
            fin = np.array([x0 + 0.85 + c * 7.0, y, 0])
            fl = Arrow([x0 + 0.75, 0, 0], fin, buff=0, stroke_width=1.3, color=NEGRO, tip_length=0.12)
            p = bolita(fin + RIGHT * 0.14, 0.11)
            et = mono(f"{it} · {textos_cortos[it]}", 18, GRIS).next_to(p, RIGHT, buff=0.18)
            filas[it] = VGroup(fl, p, et)
        self.play(Create(factor), FadeIn(nombre), run_time=0.6)
        self.play(LaggedStart(*[GrowArrow(filas[it][0]) for it in items], lag_ratio=0.08),
                  LaggedStart(*[FadeIn(VGroup(filas[it][1], filas[it][2])) for it in items], lag_ratio=0.08),
                  run_time=2.2)

        # "Hablo con mucha gente en las fiestas": cero punto setenta y cuatro. Eso es una carga.
        self.hasta(t_frase(self.eid, 2))
        e7 = filas["E7"]
        resto = VGroup(*[filas[it] for it in items if it != "E7"])
        c7 = CARGAS.loc["E7", "Extraversión"]
        n = numero_grande(f"{c7:.2f}", "carga · E7", 110).move_to([3.85, 1.35, 0], aligned_edge=UL)
        self.play(resto.animate.set_opacity(0.2), e7[2].animate.set_color(NEGRO), FadeIn(n), run_time=0.8)
        kw = self.clave("carga")

        # Comunalidad: la carga al cuadrado
        self.hasta(t_frase(self.eid, 3))
        h2 = CARGAS.loc["E7", "h2"]
        ancho = 5.0
        barra = Rectangle(width=ancho, height=0.45, stroke_color=NEGRO, stroke_width=1.2).to_corner(DR, buff=0.9)
        lleno = Rectangle(width=ancho * h2, height=0.45, fill_color=NEGRO, fill_opacity=1, stroke_width=0)
        lleno.align_to(barra, LEFT).align_to(barra, DOWN)
        t1 = mono(f"comunalidad h² = {h2:.2f}", 22).next_to(barra, UP, buff=0.2, aligned_edge=LEFT)
        self.play(FadeOut(kw), Create(barra), run_time=0.5)
        self.play(GrowFromEdge(lleno, LEFT), FadeIn(t1), run_time=1.0)

        # Unicidad
        self.hasta(t_frase(self.eid, 4))
        t2 = mono(f"unicidad ψ = {1 - h2:.2f}", 22, GRIS).next_to(barra, DOWN, buff=0.2, aligned_edge=RIGHT)
        self.play(FadeIn(t2), Indicate(barra, color=GRIS, scale_factor=1.03), run_time=0.8)
        self.cerrar()


class E05(Escena):
    """Ejes principales (iteraciones) y rotación: ortogonal y luego oblicua."""
    eid = "E05"

    def construct(self):
        self.add(fondo_plano())
        # Iteraciones reales de ejes principales sobre la matriz de BIG5.
        r = RBIG5.to_numpy()
        h2 = 1 - 1 / np.diag(np.linalg.inv(r))
        historia = [h2.mean()]
        for _ in range(40):
            rr = r.copy()
            np.fill_diagonal(rr, h2)
            val, vec = np.linalg.eigh(rr)
            o = np.argsort(val)[::-1][:5]
            a = vec[:, o] * np.sqrt(val[o])
            nuevo = (a ** 2).sum(1)
            historia.append(nuevo.mean())
            if np.abs(nuevo - h2).max() < 1e-6:
                break
            h2 = nuevo
        it_txt = mono("iteración 0", 26).to_corner(UL, buff=0.7)
        h_txt = numero_grande(f"{historia[0]:.3f}", "h² promedio", 100).to_corner(UR, buff=0.6)
        self.play(FadeIn(it_txt), FadeIn(h_txt), run_time=0.4)
        paso = (t_frase(self.eid, 1) - 1.2) / len(historia)
        for k, v in enumerate(historia[1:], 1):
            nuevo_it = mono(f"iteración {k}", 26).move_to(it_txt, aligned_edge=LEFT)
            nuevo_h = numero_grande(f"{v:.3f}", "h² promedio", 100).move_to(h_txt, aligned_edge=UR)
            self.play(Transform(it_txt, nuevo_it), Transform(h_txt, nuevo_h), run_time=max(paso, 0.15))
        self.hasta(t_frase(self.eid, 1) - 0.5)
        self.play(FadeOut(it_txt), FadeOut(h_txt), run_time=0.4)

        # Plano de cargas: preguntas de extraversión y neuroticismo en ejes oblicuos (108° = arccos(φ)).
        phi_en = R["extraccion_big5"]["phi"]["Extraversión"]["Neuroticismo"]
        ang_n = np.arccos(phi_en)
        giro = -0.6  # cómo salen los ejes del algoritmo, antes de rotar
        u = np.array([np.cos(giro), np.sin(giro), 0])
        v = np.array([np.cos(giro + ang_n), np.sin(giro + ang_n), 0])
        esc = 4.2
        puntos = VGroup()
        for it in ITEMS[:20]:
            p = esc * (CARGAS.loc[it, "Extraversión"] * u + CARGAS.loc[it, "Neuroticismo"] * v)
            puntos.add(bolita(p + DOWN * 0.3, 0.09, NEGRO if it[0] == "E" else GRIS))
        origen = DOWN * 0.3
        eje1 = Line(origen + LEFT * 5.2, origen + RIGHT * 5.2, stroke_width=1.4, color=NEGRO)
        eje2 = Line(origen + DOWN * 3.6, origen + UP * 3.6, stroke_width=1.4, color=NEGRO)
        ejes = VGroup(eje1, eje2)
        etq = VGroup(mono("● extraversión", 20), mono("● neuroticismo", 20, GRIS)).arrange(DOWN, aligned_edge=LEFT)
        etq.to_corner(DL, buff=0.6)
        self.play(Create(ejes), FadeIn(puntos, lag_ratio=0.03), FadeIn(etq), run_time=1.4)

        # "Así que gíralos..." -> rotación ortogonal hasta que el eje 1 pase por la nube de extraversión
        self.hasta(t_frase(self.eid, 2))
        self.play(Rotate(ejes, angle=giro, about_point=origen), run_time=3.0, rate_func=smooth)
        kw = self.clave("rotación")
        self.hasta(t_frase(self.eid, 3) + 2.0)
        nota = mono("misma comunalidad, distinta lectura", 22, GRIS).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(nota), run_time=0.4)

        # Oblicua: el eje 2 se inclina hasta la nube de neuroticismo
        self.hasta(t_frase(self.eid, 4))
        self.play(FadeOut(kw), FadeOut(nota), run_time=0.3)
        self.play(Rotate(eje2, angle=ang_n - np.pi / 2, about_point=origen), run_time=2.2, rate_func=smooth)
        arco = Arc(radius=0.7, start_angle=giro, angle=ang_n, arc_center=origen, stroke_width=1.2, color=NEGRO)
        grados = mono(f"{np.degrees(ang_n):.0f}°", 22).move_to(origen + 1.05 * np.array(
            [np.cos(giro + ang_n / 2), np.sin(giro + ang_n / 2), 0]))
        self.play(Create(arco), FadeIn(grados), run_time=0.6)
        kw2 = self.clave("oblicua")
        self.hasta(t_frase(self.eid, 5) + 1.2)
        self.play(FadeIn(mono("promax", 30).next_to(kw2, DOWN, buff=0.15)), run_time=0.4)
        self.cerrar()


class E06(Escena):
    """No es componentes principales: toda la varianza vs. solo la parte común."""
    eid = "E06"

    def construct(self):
        self.add(fondo_plano())
        alto, ancho = 4.2, 1.6
        h2 = R["extraccion_big5"]["comunalidad_media"]

        def columna(x, titulo, parte, rotulo):
            marco = Rectangle(width=ancho, height=alto, stroke_color=NEGRO, stroke_width=1.3).move_to([x, -0.3, 0])
            lleno = Rectangle(width=ancho, height=alto * parte, fill_color=NEGRO, fill_opacity=1, stroke_width=0)
            lleno.align_to(marco, DOWN).align_to(marco, LEFT)
            t = mono(titulo, 24).next_to(marco, UP, buff=0.3)
            r = mono(rotulo, 20, GRIS).next_to(marco, DOWN, buff=0.25)
            return VGroup(marco, lleno, t, r), lleno

        izq, l1 = columna(-2.6, "componentes", 1.0, "toda la varianza")
        der, l2 = columna(2.6, "análisis factorial", h2, f"solo lo común ({h2:.0%})")
        self.play(FadeIn(izq[0]), FadeIn(izq[2]), run_time=0.5)
        self.hasta(t_frase(self.eid, 1))
        self.play(GrowFromEdge(l1, DOWN), FadeIn(izq[3]), run_time=1.2)
        self.hasta(t_frase(self.eid, 2))
        self.play(FadeIn(der[0]), FadeIn(der[2]), run_time=0.5)
        self.play(GrowFromEdge(l2, DOWN), FadeIn(der[3]), run_time=1.2)
        propia = mono("parte propia\n(no se explica)", 18, GRIS).next_to(der[0], RIGHT, buff=0.3).shift(UP * 0.9)
        self.play(FadeIn(propia), run_time=0.4)
        self.hasta(t_frase(self.eid, 3))
        frase = serif("la causa común, no el resumen", 60).to_edge(UP, buff=0.55)
        self.play(FadeIn(frase, shift=0.15 * UP), run_time=0.6)
        self.cerrar()
