"""Video de repaso 10J Biologia. Cada escena dura lo mismo que su narracion (audio/N.mp3)."""
import subprocess
from pathlib import Path
from manim import *

config.background_color = "#0F1620"
AZ, VE, AM, RO, LA, NA, TX, MU = "#6AB0F3", "#5CC07A", "#E0A24A", "#F0788F", "#B49BE0", "#FFB060", "#E6EDF5", "#9AA8B8"
Text.set_default(font="Segoe UI", color=TX)
AUDIO = Path(__file__).with_name("audio")


def dur(n):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", str(AUDIO / f"{n}.mp3")])
    return float(out)


def txt(s, size=30, color=TX, **kw):
    return Text(s, font_size=size, color=color, **kw)


def card(title, sub="", color=AZ, w=3.6, h=1.3):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.18, color=color, fill_color=color, fill_opacity=0.14)
    g = VGroup(txt(title, 28, weight=BOLD))
    if sub:
        g.add(txt(sub, 21, MU))
    g.arrange(DOWN, buff=0.12)
    if g.width > w - 0.3:
        g.scale_to_fit_width(w - 0.3)
    return VGroup(box, g)


def punnett(top, left, cells, colors, size=1.0):
    grid = VGroup()
    for r, row in enumerate(cells):
        for c, val in enumerate(row):
            sq = Square(size, color=MU, stroke_width=2, fill_color=colors[r][c], fill_opacity=0.35)
            sq.move_to(RIGHT * c * size + DOWN * r * size)
            grid.add(VGroup(sq, txt(val, int(28 * size), weight=BOLD).move_to(sq)))
    for c, a in enumerate(top):
        grid.add(txt(a, 28, AZ).move_to(RIGHT * c * size + UP * size * 0.8))
    for r, a in enumerate(left):
        grid.add(txt(a, 28, AZ).move_to(LEFT * size * 0.8 + DOWN * r * size))
    return grid


class Base(Scene):
    n = 1
    titulo = ""

    def beats(self):
        return []

    def construct(self):
        total = dur(self.n)
        head = txt(self.titulo, 40, weight=BOLD).to_edge(UP, buff=0.45)
        rule = Line(LEFT * 3, RIGHT * 3, color=AZ, stroke_width=5).next_to(head, DOWN, buff=0.15)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(rule), run_time=0.8)
        # beats: (fraccion del audio en la que empieza, objeto, limpiar_antes)
        shown = Group()
        beats = self.beats()
        for i, (start, mob, clear) in enumerate(beats):
            self.wait_until_t(start * total)
            if clear and len(shown):
                self.play(*[FadeOut(m) for m in shown], run_time=0.4)
                shown = Group()
            self.play(FadeIn(mob, shift=UP * 0.25), run_time=0.7)
            shown.add(mob)
        self.wait_until_t(total + 0.4)

    def wait_until_t(self, t):
        left = t - self.renderer.time
        if left > 1 / config.frame_rate:
            self.wait(left)


class Escena1Base(Base):
    n, titulo = 1, "Trimestral de Biología"

    def beats(self):
        intro = VGroup(txt("Viernes 4 de diciembre", 40, NA),
                       txt("Mendel · Excepciones · Origen · Diversidad · Taxonomía", 28, MU)).arrange(DOWN, buff=0.5)
        geno = card("Genotipo: la receta", "los genes que tienes (Vv)", AZ, 5, 1.6).move_to(LEFT * 3 + UP * 0.8)
        feno = card("Fenotipo: el plato", "lo que se ve + ambiente", VE, 5, 1.6).move_to(RIGHT * 3 + UP * 0.8)
        dom = card("V dominante", "se expresa con una copia", VE, 5, 1.4).move_to(LEFT * 3 + DOWN * 1.6)
        rec = card("v recesivo", "oculto, no borrado", RO, 5, 1.4).move_to(RIGHT * 3 + DOWN * 1.6)
        return [(0.02, intro, False), (0.34, geno, True), (0.45, feno, False), (0.64, dom, False), (0.78, rec, False)]


class Escena2Leyes(Base):
    n, titulo = 2, "2.ª y 3.ª ley de Mendel"

    def beats(self):
        seg = card("Segregación", "cada gameto lleva un alelo", AZ, 7, 1.3).move_to(UP * 1.4)
        mono = punnett(["V", "v"], ["V", "v"], [["VV", "Vv"], ["Vv", "vv"]], [[VE, VE], [VE, RO]], 1.4)
        mono.move_to(LEFT * 2.6 + DOWN * 1.4)
        r31 = card("3 : 1", "3 amarillas, 1 verde", AM, 4, 1.7).move_to(RIGHT * 3 + DOWN * 1.4)
        ind = card("Distribución independiente", "camisa y zapatos se eligen aparte", LA, 7, 1.3).move_to(UP * 1.4)
        g = ["AR", "Ar", "aR", "ar"]
        cells, cols = [], []
        for a in g:
            row, crow = [], []
            for b in g:
                A = "".join(sorted(a[0] + b[0], key=str.islower))
                R = "".join(sorted(a[1] + b[1], key=str.islower))
                row.append(A + R)
                crow.append(VE if A[0] == "A" and R[0] == "R" else AM if A[0] == "A" else LA if R[0] == "R" else RO)
            cells.append(row)
            cols.append(crow)
        di = punnett(g, g, cells, cols, 0.85).move_to(LEFT * 2.6 + DOWN * 1.5)
        r9 = card("9 : 3 : 3 : 1", "dihíbrido AaRr × AaRr", AM, 4.4, 1.7).move_to(RIGHT * 3.2 + DOWN * 1.4)
        return [(0.0, seg, False), (0.26, mono, False), (0.45, r31, False), (0.58, ind, True), (0.74, di, False), (0.86, r9, False)]


def flor(color, label):
    petals = VGroup(*[Circle(0.35, color=color, fill_color=color, fill_opacity=0.9).shift(rotate_vector(RIGHT * 0.4, a))
                      for a in np.linspace(0, TAU, 6)[:-1]])
    core = Dot(radius=0.2, color=AM)
    f = VGroup(petals, core)
    return VGroup(f, txt(label, 24).next_to(f, DOWN))


class Escena3Excepciones(Base):
    n, titulo = 3, "Excepciones a Mendel"

    def beats(self):
        flores = VGroup(flor(RED, "roja"), txt("×", 44), flor(WHITE, "blanca"), txt("=", 44), flor(PINK, "rosa")).arrange(RIGHT, buff=0.6)
        flores.move_to(UP * 0.5)
        inter = card("Dominancia intermedia", "como café con leche", LA, 6, 1.3).move_to(DOWN * 2)
        co = card("Codominancia", "sangre AB: se ven A y B, un dúo", RO, 8, 1.5).move_to(UP * 0.9)
        mult = card("Alelos múltiples", "ABO: 3 alelos, tú llevas 2", AM, 8, 1.5).move_to(DOWN * 0.9)
        sex = card("Ligada al sexo", "el varón tiene un solo X", AZ, 8, 1.7).move_to(UP * 0.7)
        xy = VGroup(card("XdY", "daltónico", RO, 3.4, 1.3), card("XdX", "portadora", VE, 3.4, 1.3)).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.5)
        return [(0.02, flores, False), (0.16, inter, False), (0.34, co, True), (0.54, mult, False), (0.76, sex, True), (0.88, xy, False)]


def matraz(color, cuello=True):
    bulbo = Circle(0.65, color=color, fill_color=color, fill_opacity=0.25)
    g = VGroup(bulbo)
    if cuello:
        g.add(CubicBezier(bulbo.get_top(), bulbo.get_top() + UP * 1.4, bulbo.get_top() + RIGHT * 0.9 + UP * 0.7, bulbo.get_top() + RIGHT * 0.9),
              CubicBezier(bulbo.get_top() + RIGHT * 0.9, bulbo.get_top() + RIGHT * 0.9 + DOWN * 0.55,
                          bulbo.get_top() + RIGHT * 1.4 + DOWN * 0.3, bulbo.get_top() + RIGHT * 1.6 + UP * 0.3))
    return g


class Escena4Origen(Base):
    n, titulo = 4, "Origen de la vida"

    def beats(self):
        espont = card("Generación espontánea", "vida de materia inerte (refutada)", RO, 7, 1.6)
        redi = card("Redi", "frasco tapado: sin larvas", AZ, 5, 1.5).move_to(LEFT * 3.2 + UP * 0.9)
        pas = VGroup(matraz(VE), txt("Pasteur: entra aire, no microbios", 26)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3 + DOWN * 0.3)
        bio = card("Biogénesis", "la vida viene de vida", VE, 5, 1.4).move_to(LEFT * 3.2 + DOWN * 1.4)
        opa = card("Oparin y Haldane", "sopa primitiva", LA, 5.5, 1.5).move_to(UP * 1.2)
        mil = card("Miller y Urey", "obtuvieron aminoácidos, no células", AM, 7, 1.5).move_to(DOWN * 0.5)
        pan = card("Panspermia", "llegó desde el espacio", NA, 5.5, 1.5).move_to(DOWN * 2.3)
        return [(0.04, espont, False), (0.23, redi, True), (0.40, pas, False), (0.55, bio, False), (0.64, opa, True), (0.76, mil, False), (0.90, pan, False)]


class Escena5Diversidad(Base):
    n, titulo = 5, "Diversidad de la vida"

    def beats(self):
        def fila(nombre, pasos, color, y):
            cs = VGroup(*[card(a, b, color, 3.7, 1.35) for a, b in pasos]).arrange(RIGHT, buff=0.6)
            arrows = VGroup(*[Arrow(cs[i].get_right(), cs[i + 1].get_left(), buff=0.05, color=MU) for i in range(2)])
            g = VGroup(cs, arrows).move_to(UP * y)
            return VGroup(g, txt(nombre, 28, color, weight=BOLD).next_to(g, UP, buff=0.2))
        lam = fila("Lamarck", [("Estira el cuello", "por el uso"), ("Crece", "en su vida"), ("Se hereda", "idea rechazada")], RO, 0.9)
        dar = fila("Darwin y Wallace", [("Variación", "cuellos distintos"), ("Selección", "sobreviven más"), ("Más hijos", "cambia la población")], VE, -1.5)
        alg = card("Como un algoritmo", "se multiplica lo que mejor funciona", LA, 8, 1.5)
        fin = card("Sin variación heredable", "no hay selección natural", AM, 8, 1.8).move_to(DOWN * 1.6)
        return [(0.04, lam, False), (0.40, dar, False), (0.68, alg, True), (0.86, fin, False)]


class Escena6Taxonomia(Base):
    n, titulo = 6, "Taxonomía"

    def beats(self):
        lin = card("Linneo: binomial", "Género especie, en cursiva: Zea mays", AZ, 8, 1.6)
        data = [("Haeckel", "Protista", LA), ("Copeland", "Monera", AM), ("Whittaker", "Fungi", VE),
                ("Woese", "Arqueas", RO), ("Cavalier-Smith", "6 reinos", NA)]
        cs = [card(a, b, c, 3.8, 1.35) for a, b, c in data]
        top = VGroup(*cs[:3]).arrange(RIGHT, buff=0.4).move_to(UP * 0.8)
        bot = VGroup(*cs[3:]).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.1)
        fin = VGroup(txt("Abre tu guía y resuelve el examen de práctica", 32), txt("¡Tú puedes!", 56, VE, weight=BOLD)).arrange(DOWN, buff=0.6)
        return [(0.04, lin, False), (0.32, cs[0], True), (0.42, cs[1], False), (0.50, cs[2], False),
                (0.58, cs[3], False), (0.70, cs[4], False), (0.82, fin, True)]
