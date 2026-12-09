"""Escenas E07–E14: el proyecto paso a paso y el remate."""

from comun import *

LIM, SUP, NF, EX, SP = (R["limpieza"], R["supuestos_big5"], R["n_factores_big5"], R["extraccion_big5"],
                        R["replicacion_sapa"])


def fmt(x, d=2):
    return f"{x:.{d}f}".replace("-", "−")


class E07(Escena):
    """Los datos: Big Five, dos bases, mismas 50 preguntas."""
    eid = "E07"

    def construct(self):
        self.add(fondo_plano())
        kw = self.clave("Big Five")
        # Cinco esferas con los nombres de los rasgos
        self.hasta(t_frase(self.eid, 1))
        xs = np.linspace(-5.2, 5.2, 5)
        esferas = VGroup(*[VGroup(sombra(0.4).move_to([x, 0.65, 0]), esfera(0.4).move_to([x, 1.05, 0]),
                                  mono(n.lower(), 20).move_to([x, 0.1, 0])) for x, n in zip(xs, RASGOS)])
        self.play(LaggedStart(*[FadeIn(e, shift=0.2 * DOWN) for e in esferas], lag_ratio=0.35), run_time=3.0)

        # Dos bases: BIG5 completa y SAPA con huecos
        self.hasta(t_frase(self.eid, 2))
        self.play(FadeOut(esferas), FadeOut(kw), run_time=0.5)

        def bloque(x, completo, semilla=0):
            rng = np.random.default_rng(semilla)
            filas, cols = 16, 20
            pts = VGroup()
            for i in range(filas):
                for j in range(cols):
                    p = np.array([x + (j - cols / 2) * 0.2, 1.9 - i * 0.2, 0])
                    lleno = completo or rng.random() < 0.14
                    pts.add(Dot(p, radius=0.045, color=NEGRO if lleno else GRIS_CLARO, stroke_width=0))
            return pts

        b1 = bloque(-3.6, True)
        n1 = numero_grande(f"{LIM['big5']['n_final']:,}", "personas\nOpen Psychometrics", 80)
        n1.next_to(b1, DOWN, buff=0.4)
        self.play(FadeIn(b1, lag_ratio=0.002), FadeIn(n1), run_time=1.5)
        self.hasta(t_frase(self.eid, 3))
        b2 = bloque(3.6, False, 4)
        n2 = numero_grande(f"{LIM['sapa']['n_final']:,}", "personas\nSAPA · con huecos", 80)
        n2.next_to(b2, DOWN, buff=0.4)
        self.play(FadeIn(b2, lag_ratio=0.002), FadeIn(n2), run_time=1.5)

        # "SAPA trae exactamente las mismas cincuenta preguntas."
        self.hasta(t_frase(self.eid, 4))
        puente = VGroup(*[Line([-1.4, 1.9 - k * 0.2 * 3, 0], [1.4, 1.9 - k * 0.2 * 3, 0], stroke_width=0.9,
                               color=NEGRO) for k in range(6)])
        etq = mono("las mismas 50 preguntas", 22).next_to(puente, UP, buff=0.25)
        self.play(LaggedStart(*[Create(l) for l in puente], lag_ratio=0.12), FadeIn(etq), run_time=1.4)
        self.hasta(t_frase(self.eid, 5))
        lema = serif("mismas preguntas, otras personas", 60).to_edge(UP, buff=0.35)
        self.play(etq.animate.set_opacity(0), run_time=0.2)
        self.play(FadeIn(lema, shift=0.15 * UP), run_time=0.6)
        self.cerrar()


class E08(Escena):
    """Limpieza: preguntas al revés, escalas alineadas y personas sin variación."""
    eid = "E08"

    def construct(self):
        self.add(fondo_plano())
        self.hasta(t_frase(self.eid, 1))
        preg = mono("«No hablo mucho.»", 40).shift(UP * 0.9 + LEFT * 1.5)
        nums = VGroup(*[sans(str(k), 72) for k in range(1, 6)]).arrange(RIGHT, buff=0.9).shift(DOWN * 0.4 + LEFT * 1.5)
        self.play(FadeIn(preg), FadeIn(nums, lag_ratio=0.1), run_time=0.8)
        n18 = numero_grande("18", "preguntas redactadas al revés", 90).to_corner(UR, buff=0.6)
        self.play(FadeIn(n18), run_time=0.4)

        # "Así que las volteé": 1 <-> 5, 2 <-> 4
        self.hasta(t_frase(self.eid, 2))
        pos = [m.get_center() for m in nums]
        self.play(*[nums[k].animate(path_arc=PI * 0.8).move_to(pos[4 - k]) for k in range(5)], run_time=1.6)
        regla = mono("x → 6 − x", 30, GRIS).next_to(nums, DOWN, buff=0.45)
        self.play(FadeIn(regla), run_time=0.4)

        # SAPA: escala 1–6 y neuroticismo volteado
        self.hasta(t_frase(self.eid, 3))
        sapa = mono("SAPA: escala de 1 a 6 → x → 7 − x\nestabilidad → neuroticismo", 24)
        sapa.next_to(regla, DOWN, buff=0.45)
        self.play(FadeIn(sapa), run_time=0.6)

        # 26 personas que contestaron todo igual
        self.hasta(t_frase(self.eid, 4))
        self.play(FadeOut(VGroup(preg, nums, regla, sapa, n18)), run_time=0.5)
        rng = np.random.default_rng(5)
        filas, cols = 12, 34
        malas = set(rng.choice(filas * cols, 26, replace=False))
        gente = VGroup(*[Dot([(j - cols / 2) * 0.32 + 0.16, 1.9 - i * 0.32, 0], radius=0.06, color=NEGRO,
                             stroke_width=0) for i in range(filas) for j in range(cols)])
        self.play(FadeIn(gente, lag_ratio=0.001), run_time=0.8)
        cruces = VGroup(*[Cross(gente[k], stroke_width=2, stroke_color=NEGRO, scale_factor=1.9) for k in malas])
        n26 = numero_grande(str(LIM["big5"]["sin_variacion"]), "contestaron lo mismo en las 50", 70).to_corner(UL, buff=0.4)
        self.play(*[gente[k].animate.set_color(GRIS_CLARO) for k in malas], FadeIn(cruces), FadeIn(n26), run_time=0.8)
        self.hasta(t_frase(self.eid, 5) + 0.5)
        self.play(FadeOut(cruces), *[FadeOut(gente[k]) for k in malas], run_time=0.8)

        self.hasta(t_frase(self.eid, 6))
        quedan = numero_grande(f"{LIM['big5']['n_final']:,}", "personas en el análisis", 110).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(quedan, shift=0.1 * UP), run_time=0.6)
        self.cerrar()


def matriz_puntos(m, lado, centro, signo=True, tam_max=None):
    """Matriz de puntos: tamaño ∝ |valor|, relleno si es positivo y aro si es negativo."""
    m = np.asarray(m, dtype=float)
    nf, nc = m.shape
    celda = lado / max(nf, nc)
    tam_max = tam_max or celda * 0.5
    grupo = VGroup()
    for i in range(nf):
        for j in range(nc):
            v = m[i, j]
            if abs(v) < 0.03:
                continue
            p = centro + np.array([(j - (nc - 1) / 2) * celda, ((nf - 1) / 2 - i) * celda, 0])
            r = tam_max * min(abs(v), 1) ** 0.8
            if v >= 0 or not signo:
                grupo.add(Circle(radius=r, fill_color=NEGRO, fill_opacity=1, stroke_width=0).move_to(p))
            else:
                grupo.add(Circle(radius=r, stroke_color=NEGRO, stroke_width=0.8, fill_opacity=0).move_to(p))
    return grupo, celda


class E09(Escena):
    """¿Hay algo que buscar? Matriz de correlaciones, Bartlett y KMO."""
    eid = "E09"

    def construct(self):
        self.add(fondo_plano())
        r = RBIG5.to_numpy().copy()
        np.fill_diagonal(r, 0)
        centro = LEFT * 3.4 + DOWN * 0.25
        lado = 6.9
        mat, celda = matriz_puntos(r, lado, centro)
        letras = VGroup(*[mono(l, 20).move_to(centro + np.array([(-lado / 2) + celda * (5 + 10 * k), lado / 2 + 0.25, 0]))
                          for k, l in enumerate("ENACO")])
        self.play(FadeIn(mat, lag_ratio=0.0004), FadeIn(letras), run_time=2.5)

        # "Cinco bloques."
        self.hasta(t_frase(self.eid, 1))
        cajas = VGroup(*[Square(side_length=celda * 10, stroke_width=1.3, color=NEGRO).move_to(
            centro + np.array([-lado / 2 + celda * (5 + 10 * k), lado / 2 - celda * (5 + 10 * k), 0])) for k in range(5)])
        self.play(LaggedStart(*[Create(c) for c in cajas], lag_ratio=0.2), run_time=1.5)

        self.hasta(t_frase(self.eid, 2))
        x_txt = 0.75
        n1 = numero_grande(fmt(SUP["r_media_mismo_rasgo"]), "r promedio · mismo rasgo", 80).move_to([x_txt, 2.4, 0], aligned_edge=UL)
        self.play(FadeIn(n1), run_time=0.4)
        self.hasta(t_frase(self.eid, 2) + 3.2)
        n2 = numero_grande(fmt(SUP["r_media_distinto_rasgo"]), "|r| promedio · distinto rasgo", 80)
        n2.next_to(n1, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(FadeIn(n2), run_time=0.4)

        self.hasta(t_frase(self.eid, 3))
        bart = mono(f"Bartlett: χ² = {SUP['bartlett_chi2']:,.0f}\ngl = 1,225 · p < 0.001", 22)
        bart.next_to(n2, DOWN, buff=0.45, aligned_edge=LEFT)
        self.play(FadeIn(bart), run_time=0.5)

        kw = self.clave("KMO", esquina=UR)
        n3 = numero_grande(fmt(SUP["kmo"]), "KMO · maravilloso", 120).next_to(bart, DOWN, buff=0.45, aligned_edge=LEFT)
        self.play(FadeIn(n3, shift=0.1 * UP), run_time=0.5)
        self.cerrar()


class E10(Escena):
    """¿Cuántos factores? Scree, criterios y los factores de más."""
    eid = "E10"

    def construct(self):
        self.add(fondo_plano())
        vp, azar = np.array(NF["valores_propios"]), np.array(NF["azar_p95"])
        ejes = Axes(x_range=[0, 15.5, 1], y_range=[0, 9, 1], x_length=8.2, y_length=5.4, tips=False,
                    axis_config={"stroke_width": 1.2, "color": NEGRO, "include_ticks": True, "tick_size": 0.05})
        ejes.move_to(LEFT * 2.4 + DOWN * 0.4)
        xl = VGroup(*[mono(str(k), 16).next_to(ejes.c2p(k, 0), DOWN, buff=0.15) for k in range(1, 16)])
        yl = VGroup(*[mono(str(k), 16).next_to(ejes.c2p(0, k), LEFT, buff=0.15) for k in range(0, 9, 2)])
        tit_x = mono("factor", 18, GRIS).next_to(ejes, DOWN, buff=0.55)
        tit_y = mono("valor propio", 18, GRIS).rotate(PI / 2).next_to(ejes, LEFT, buff=0.55)
        kaiser = DashedLine(ejes.c2p(0, 1), ejes.c2p(15.3, 1), stroke_width=1, color=GRIS, dash_length=0.06)
        reales = VGroup(*[bolita(ejes.c2p(k + 1, v), 0.075) for k, v in enumerate(vp)])
        curva = VMobject(stroke_width=1.6, color=NEGRO).set_points_as_corners([ejes.c2p(k + 1, v) for k, v in enumerate(vp)])
        sim = VGroup(*[Circle(radius=0.06, stroke_color=GRIS, stroke_width=1, fill_opacity=0).move_to(ejes.c2p(k + 1, v))
                       for k, v in enumerate(azar)])
        self.play(Create(ejes), FadeIn(xl), FadeIn(yl), FadeIn(tit_x), FadeIn(tit_y), run_time=0.8)
        self.play(Create(curva), LaggedStart(*[GrowFromCenter(p) for p in reales], lag_ratio=0.1),
                  FadeIn(kaiser), FadeIn(sim, lag_ratio=0.05), run_time=2.0)

        # Los cuatro criterios
        self.hasta(t_frase(self.eid, 1))
        crit = [("codo", NF["codo"]), ("MAP", NF["map"]), ("paralelo", NF["paralelo_componentes"]),
                ("Kaiser", NF["kaiser"])]
        filas = VGroup(*[VGroup(mono(f"{c:<10}", 26), sans(str(k), 56)).arrange(RIGHT, buff=0.3) for c, k in crit])
        filas.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 4.9 + UP * 0.6)
        marcas = VGroup(*[Line(ejes.c2p(k + 0.5, 0), ejes.c2p(k + 0.5, 8.5), stroke_width=0.8, color=GRIS)
                          for _, k in crit])
        dur = (t_frase(self.eid, 2) - t_frase(self.eid, 1)) / 4.5
        for f, m in zip(filas, marcas):
            self.play(FadeIn(f, shift=0.1 * LEFT), Create(m), run_time=min(0.6, dur))
            self.wait(max(dur - 0.6, 0))

        # Paralelo: con 20 mil personas, hasta un detalle le gana al azar
        self.hasta(t_frase(self.eid, 2))
        self.play(FadeOut(marcas), *[Indicate(reales[k], color=NEGRO, scale_factor=1.8) for k in (5, 6)], run_time=1.2)
        lupa = VGroup(*[Circle(radius=0.22, stroke_color=NEGRO, stroke_width=1).move_to(reales[k]) for k in (5, 6)])
        self.play(Create(lupa), run_time=0.5)

        extra = EX["soluciones_extra"]
        self.hasta(t_frase(self.eid, 4))
        f6 = mono("factor 6:  " + " · ".join(d["item"] for d in extra["6"]["factores_extra"]["Factor 6"][:3]) +
                  "\nredactadas al revés", 22).move_to(RIGHT * 4.6 + DOWN * 2.3)
        self.play(FadeIn(f6), run_time=0.5)
        self.hasta(t_frase(self.eid, 5))
        f7 = mono("factor 7:  O1 · O8\nvocabulario (doblete)", 22).next_to(f6, DOWN, buff=0.35, aligned_edge=LEFT)
        self.play(FadeIn(f7), run_time=0.5)

        kw = self.clave("artefactos")
        anillo = Circle(radius=0.3, stroke_color=NEGRO, stroke_width=1.6).move_to(reales[4])
        cinco = numero_grande("5", "factores", 110).next_to(anillo, UR, buff=0.1)
        self.play(FadeOut(lupa), Create(anillo), FadeIn(cinco), run_time=0.8)
        self.cerrar()


class E11(Escena):
    """Las cargas: cada factor toma las diez preguntas de su rasgo."""
    eid = "E11"

    def construct(self):
        self.add(fondo_plano())
        m = CARGAS[RASGOS].to_numpy().T  # 5 × 50
        ancho = 11.0
        celda = ancho / 50
        centro = DOWN * 0.6
        filas = VGroup()
        for i in range(5):
            fila = VGroup()
            for j in range(50):
                v = m[i, j]
                p = centro + np.array([(j - 24.5) * celda + 1.35, (2 - i) * 0.95, 0])
                r = 0.12 * min(abs(v), 1) ** 0.8 + 0.008
                fila.add(Circle(radius=r, fill_color=NEGRO, fill_opacity=1 if v >= 0 else 0,
                                stroke_color=NEGRO, stroke_width=0 if v >= 0 else 0.7).move_to(p))
            filas.add(fila)
        nombres = VGroup(*[mono(n.lower(), 18).next_to(filas[i][0], LEFT, buff=0.3) for i, n in enumerate(RASGOS)])
        self.wait(0.3)
        self.hasta(t_frase(self.eid, 1))
        for i in range(5):
            self.play(FadeIn(nombres[i]), FadeIn(filas[i], lag_ratio=0.01), run_time=0.85)

        self.hasta(t_frase(self.eid, 3))
        cuenta = ValueTracker(0)
        num = always_redraw(lambda: numero_grande(f"{int(cuenta.get_value())}/50", "en su rasgo (≥ 0.40)", 100)
                            .move_to([2.2, 3.6, 0], aligned_edge=UL))
        self.add(num)
        self.play(cuenta.animate.set_value(EX["n_items_ok"]), run_time=2.2, rate_func=linear)

        # La carga más alta: A4
        self.hasta(t_frase(self.eid, 4))
        j = ITEMS.index(EX["carga_max"]["item"])
        anillo = Circle(radius=0.24, stroke_color=NEGRO, stroke_width=1.5).move_to(filas[2][j])
        etq = numero_grande(fmt(EX["carga_max"]["valor"]), "A4 · me identifico con\nlo que sienten los demás", 70)
        etq.move_to([-6.6, 3.6, 0], aligned_edge=UL)
        self.play(Create(anillo), FadeIn(etq), run_time=0.7)

        # Las tres más débiles
        self.hasta(t_frase(self.eid, 5))
        debiles = VGroup()
        for it, d in EX["items_no_ok"].items():
            jj = ITEMS.index(it)
            ii = RASGOS.index(d["factor_principal"])
            debiles.add(VGroup(DashedVMobject(Circle(radius=0.2, stroke_color=GRIS, stroke_width=1.2), num_dashes=12)
                               .move_to(filas[ii][jj]), mono(it, 16, GRIS).next_to(filas[ii][jj], DOWN, buff=0.22)))
        self.play(FadeOut(anillo), FadeOut(etq), FadeIn(debiles), run_time=0.7)
        self.cerrar()


class E12(Escena):
    """¿Van de la mano? Correlaciones entre factores."""
    eid = "E12"

    def construct(self):
        self.add(fondo_plano())
        centros = centros_grupos(2.5, LEFT * 2.6 + DOWN * 0.55)
        phi = EX["phi"]
        lineas = {}
        for a in range(5):
            for b in range(a + 1, 5):
                v = phi[RASGOS[a]][RASGOS[b]]
                cls = Line if v >= 0 else DashedLine
                kw = {} if v >= 0 else {"dash_length": 0.12}
                lineas[(a, b)] = cls(centros[a], centros[b], stroke_width=1 + 14 * abs(v), color=NEGRO,
                                     stroke_opacity=0.9, **kw)
        nodos = VGroup(*[VGroup(esfera(0.42).move_to(c), mono(RASGOS[k].lower(), 20).next_to(c, DOWN if k else UP,
                                                                                         buff=0.55))
                         for k, c in enumerate(centros)])
        self.play(LaggedStart(*[Create(l) for l in lineas.values()], lag_ratio=0.05), FadeIn(nodos), run_time=2.0)
        leyenda = mono("grosor = |correlación|\ncontinua = positiva\npunteada = negativa", 18, GRIS).to_corner(DR, buff=0.5)
        self.play(FadeIn(leyenda), run_time=0.4)

        self.hasta(t_frase(self.eid, 1))
        resto = [l for k, l in lineas.items() if k not in ((0, 1), (1, 3))]
        n = numero_grande(fmt(EX["phi_max"]["valor"]), "neuroticismo con\nextraversión y responsabilidad", 100)
        n.move_to([1.0, 2.6, 0], aligned_edge=UL)
        self.play(*[l.animate.set_stroke(opacity=0.12) for l in resto], FadeIn(n), run_time=0.8)

        self.hasta(t_frase(self.eid, 2))
        self.play(*[l.animate.set_stroke(opacity=0.9) for l in lineas.values()], run_time=0.5)
        self.play(*[l.animate.set_stroke(opacity=0.12) for k, l in lineas.items() if k not in ((0, 2), (2, 3))],
                  run_time=0.6)

        self.hasta(t_frase(self.eid, 3))
        cp = EX["congruencia_promax_varimax"]
        nota = mono(f"promax ≈ varimax\ncongruencia {min(cp.values()):.2f}–{max(cp.values()):.2f}", 22)
        nota.move_to([1.0, -0.4, 0], aligned_edge=LEFT)
        self.play(*[l.animate.set_stroke(opacity=0.9) for l in lineas.values()], FadeIn(nota), run_time=0.6)
        self.cerrar()


class E13(Escena):
    """La prueba de fuego: SAPA."""
    eid = "E13"

    def construct(self):
        self.add(fondo_plano())
        titulo = mono("SAPA-Project", 30).to_corner(UL, buff=0.6)
        self.play(FadeIn(titulo), run_time=0.4)

        # Cada persona contestó ~6 preguntas: rejilla personas × preguntas con huecos
        self.hasta(t_frase(self.eid, 1))
        rng = np.random.default_rng(9)
        filas, cols = 14, 50
        rejilla_sapa = VGroup()
        for i in range(filas):
            elegidas = set(rng.choice(cols, 6, replace=False))
            for j in range(cols):
                rejilla_sapa.add(Dot([(j - 24.5) * 0.2, 1.4 - i * 0.2, 0], radius=0.035,
                                     color=NEGRO if j in elegidas else GRIS_TENUE, stroke_width=0))
        n500 = numero_grande(f"~{SP['n_efectivo_armonica']:.0f}", "personas por cada pareja de preguntas", 90)
        n500.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(rejilla_sapa, lag_ratio=0.0008), FadeIn(n500), run_time=1.6)

        # Valores propios negativos -> suavizado
        self.hasta(t_frase(self.eid, 2))
        self.play(FadeOut(rejilla_sapa), FadeOut(n500), run_time=0.5)
        vals = np.sort(np.linalg.eigvalsh(pd.read_csv(PROC / "r_sapa.csv", index_col=0).to_numpy()))
        crudos = np.r_[SP["valor_propio_min"], -0.004, vals[2:12]]
        base_y = -1.2
        barras = VGroup()
        for k, v in enumerate(crudos):
            h = v * 8
            barras.add(Rectangle(width=0.42, height=max(abs(h), 0.02), fill_color=NEGRO if v > 0 else WHITE,
                                 fill_opacity=1, stroke_color=NEGRO, stroke_width=1)
                       .move_to([-6.0 + k * 0.48, base_y + h / 2, 0]))
        cero = Line([-6.4, base_y, 0], [-0.2, base_y, 0], stroke_width=1, color=GRIS)
        etq0 = mono("0", 18, GRIS).next_to(cero, LEFT, buff=0.15)
        tv = mono("los 12 valores propios más chicos", 20, GRIS).next_to(cero, UP, buff=3.4).align_to(cero, LEFT)
        nneg = numero_grande(fmt(SP["valor_propio_min"], 3), "valor propio · imposible", 90).move_to([1.4, 2.0, 0], aligned_edge=UL)
        self.play(Create(cero), FadeIn(etq0), FadeIn(tv), LaggedStart(*[GrowFromEdge(b, DOWN) for b in barras], lag_ratio=0.05),
                  FadeIn(nneg), run_time=1.6)

        self.hasta(t_frase(self.eid, 3))
        nuevas = VGroup(*[Rectangle(width=0.42, height=0.03, fill_color=NEGRO, fill_opacity=1, stroke_width=0)
                          .move_to([-6.0 + k * 0.48, base_y + 0.015, 0]) for k in range(2)])
        ncambio = numero_grande(fmt(SP["cambio_max_por_suavizado"], 3), "cambio máximo en una correlación", 90)
        ncambio.move_to(nneg, aligned_edge=UR)
        self.play(*[Transform(barras[k], nuevas[k]) for k in range(2)], ReplacementTransform(nneg, ncambio), run_time=1.4)

        self.hasta(t_frase(self.eid, 4))
        kmo = mono(f"KMO: no confiable\nr con la otra base = {SP['r_entre_muestras']:.2f}", 24).move_to([1.2, -1.0, 0], aligned_edge=UL)
        self.play(FadeIn(kmo), run_time=0.5)

        # Repetí todo: 49/50
        self.hasta(t_frase(self.eid, 5))
        self.play(FadeOut(VGroup(barras, cero, etq0, tv, ncambio, kmo)), run_time=0.5)
        n49 = numero_grande(f"{SP['n_items_ok']}/50", "en su rasgo\ncodo y MAP = 5", 90).move_to([1.6, 3.4, 0], aligned_edge=UL)
        self.play(FadeIn(n49), run_time=0.5)

        # Tucker: dispersión BIG5 vs SAPA
        kw = self.clave("Tucker", esquina=UL)
        ejes = Axes(x_range=[-0.4, 0.9, 0.2], y_range=[-0.4, 0.9, 0.2], x_length=5.4, y_length=5.4, tips=False,
                    axis_config={"stroke_width": 1.1, "color": NEGRO, "include_ticks": False})
        ejes.move_to(LEFT * 3.3 + DOWN * 0.6)
        diag = DashedLine(ejes.c2p(-0.4, -0.4), ejes.c2p(0.9, 0.9), stroke_width=1, color=GRIS, dash_length=0.06)
        lx = mono("Open Psychometrics", 18, GRIS).next_to(ejes, DOWN, buff=0.2)
        ly = mono("SAPA", 18, GRIS).rotate(PI / 2).next_to(ejes, LEFT, buff=0.2)
        pts = VGroup()
        for it in ITEMS:
            for k, rasgo in enumerate(RASGOS):
                propio = it[0] == "ENACO"[k]
                p = ejes.c2p(CARGAS.loc[it, rasgo], CARGAS_SAPA.loc[it, rasgo])
                pts.add(bolita(p, 0.05, NEGRO) if propio else
                        Circle(radius=0.035, stroke_color=GRIS, stroke_width=0.8).move_to(p))
        self.play(FadeOut(titulo), Create(ejes), Create(diag), FadeIn(lx), FadeIn(ly), run_time=0.7)
        self.play(FadeIn(pts, lag_ratio=0.004), run_time=2.0)

        self.hasta(t_frase(self.eid, 6) + 2.5)
        lista = VGroup(*[VGroup(mono(f"{n.lower():<16}", 22), mono(f"{v:.3f}", 22)).arrange(RIGHT, buff=0.2)
                         for n, v in SP["tucker"].items()]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        lista.move_to([1.6, 0.5, 0], aligned_edge=UL)
        self.play(FadeIn(lista, lag_ratio=0.15), run_time=1.2)
        self.hasta(t_frase(self.eid, 7))
        umbral = mono("≥ 0.95 → mismo factor", 22, GRIS).next_to(lista, DOWN, buff=0.35, aligned_edge=LEFT)
        self.play(FadeIn(umbral), run_time=0.5)
        self.hasta(t_frase(self.eid, 8))
        fin = serif("los mismos cinco rasgos", 60).move_to([1.6, -3.3, 0], aligned_edge=LEFT)
        self.play(FadeIn(fin, shift=0.1 * UP), run_time=0.6)
        self.cerrar()


class E14(Escena):
    """Remate: límites y pantalla negra."""
    eid = "E14"

    def construct(self):
        self.add(fondo_plano())
        limites = VGroup(mono("voluntarios de internet", 30), mono("casi todos jóvenes", 30),
                         mono("preguntas diseñadas para el Big Five", 30)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(LaggedStart(*[FadeIn(l, shift=0.1 * RIGHT) for l in limites], lag_ratio=0.6), run_time=2.4)

        self.hasta(t_frase(self.eid, 1))
        negro = Rectangle(width=16, height=9, fill_color=BLACK, fill_opacity=1, stroke_width=0)
        self.play(FadeIn(negro), FadeOut(limites), run_time=0.8)

        self.hasta(t_frase(self.eid, 2))
        no = sans("No medimos la extraversión.", 56, WHITE).shift(UP * 0.7)
        self.play(FadeIn(no), run_time=0.6)
        self.hasta(t_clave(self.eid, "inferimos") - 0.35)
        si = serif("La inferimos.", 130, WHITE).next_to(no, DOWN, buff=0.4)
        brillo = si.copy().set_stroke(WHITE, width=10, opacity=0.18)
        self.play(FadeIn(brillo), FadeIn(si, scale=1.04), run_time=0.7)
        self.hasta(DURACION[self.eid] - 0.6)
        self.play(FadeOut(VGroup(no, si, brillo)), run_time=0.6)
