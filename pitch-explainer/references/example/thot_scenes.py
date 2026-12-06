"""Thot pitch for teachers: 6 scenes, light theme, product tokens."""
import random

from narrated import *

setup_project(here=Path(__file__).parent, font_dir="fonts", font="Atkinson Hyperlegible",
              theme=dict(bg="#F5F2EC", ink="#1C1815", muted="#6B6460", faint="#C9C2B8",
                         accent="#F0C835", accent_soft="#FAF0C0", danger="#B8455E"))
SURF, TINT, OK, PEND = "#FDFCFA", "#EFEBE4", "#2D7A4A", "#985015"


def box(w, h, fill=SURF, stroke=None):
    return RoundedRectangle(corner_radius=0.06, width=w, height=h, fill_color=fill, fill_opacity=1,
                            stroke_color=stroke or C["faint"], stroke_width=2)


def bars(widths, h=0.1, gap=0.2, color=None):
    g = VGroup(*[Rectangle(width=w, height=h, fill_color=color or C["faint"], fill_opacity=1, stroke_width=0)
                 for w in widths])
    return g.arrange(DOWN, buff=gap, aligned_edge=LEFT)


def sheet(title, w=2.3, h=2.9, widths=(1.7, 1.5, 1.8, 1.2, 1.6)):
    b = box(w, h)
    t = T(title, 22, weight=BOLD).move_to(b.get_corner(UL) + RIGHT * 0.25 + DOWN * 0.35, aligned_edge=LEFT)
    l = bars(widths).next_to(t, DOWN, buff=0.3, aligned_edge=LEFT)
    g = VGroup(b, t, l)
    g.lines = l
    return g


def bubble(text, size=28, fill=TINT, stroke=TINT):
    t = T(text, size, line_spacing=0.9)
    b = box(t.width + 0.7, t.height + 0.55, fill, stroke)
    return VGroup(b, t.move_to(b))


def tick(r=0.2):
    c = Circle(radius=r, fill_color=OK, fill_opacity=1, stroke_width=0)
    m = VMobject(stroke_color=SURF, stroke_width=4).set_points_as_corners(
        [LEFT * 0.45 * r + DOWN * 0.05 * r, LEFT * 0.1 * r + DOWN * 0.4 * r, RIGHT * 0.5 * r + UP * 0.4 * r])
    return VGroup(c, m)


def course_doc():
    b = box(4.4, 5.6)
    t = T("Cours « Art nouveau »", 24, weight=BOLD).move_to(b.get_corner(UL) + RIGHT * 0.35 + DOWN * 0.45, aligned_edge=LEFT)
    s = T("Chapitre 2", 22, C["muted"]).next_to(t, DOWN, buff=0.15, aligned_edge=LEFT)
    l = bars((3.6, 3.3, 3.7, 2.4, 3.5, 3.7, 3.1, 3.6, 2.0), h=0.12, gap=0.28).next_to(s, DOWN, buff=0.4, aligned_edge=LEFT)
    g = VGroup(b, t, s, l).move_to(RIGHT * 4.3 + DOWN * 0.3)
    g.lines = l
    return g


def scan(doc, scene, rt=1.1):
    """A highlight band reads the document from top to bottom."""
    band = Rectangle(width=3.9, height=0.4, fill_color=C["accent_soft"], fill_opacity=1, stroke_width=0)
    band.move_to(doc.lines[0]).set_x(doc[0].get_x()).set_z_index(-1)
    doc[0].set_z_index(-2)
    scene.play(FadeIn(band), run_time=0.2)
    scene.play(band.animate.set_y(doc.lines[-1].get_y()), run_time=rt, rate_func=linear)
    scene.play(FadeOut(band), run_time=0.2)


def heading(text):
    return T(text, 30, C["muted"]).to_corner(UL, buff=0.6)


class S01(Narrated):
    key = "s01_situation"

    def construct(self):
        self.at_word("Quand un élève")
        head = heading("Un assistant grand public")
        q = bubble("Qui a dessiné les entrées\ndu métro de Paris ?").move_to(RIGHT * 4.1 + UP * 1.9)
        self.play(FadeIn(head), FadeIn(q, shift=UP * 0.2), run_time=0.7)

        self.at_word("les réponses qu'il obtient")
        ans = box(6.2, 2.5).move_to(RIGHT * 2.9 + DOWN * 0.9)
        lines = bars((5.2, 5.4, 4.6, 3.2), h=0.14, gap=0.32).move_to(ans).align_to(ans, LEFT).shift(RIGHT * 0.4)
        self.play(FadeIn(ans), run_time=0.4)
        self.play(LaggedStart(*[GrowFromEdge(l, LEFT) for l in lines], lag_ratio=0.25), run_time=1.2)

        self.at_word("des choses")
        random.seed(4)
        pages = VGroup(*[box(0.62, 0.8).rotate(random.uniform(-0.3, 0.3)).move_to(
            [random.uniform(-6.3, -2.6), random.uniform(-2.9, 1.6), 0]) for _ in range(22)])
        net = T("Internet", 28, C["muted"]).move_to(LEFT * 4.45 + UP * 2.3)
        arrow = Arrow(LEFT * 2.2 + DOWN * 0.9, ans.get_left(), color=C["muted"], stroke_width=4, buff=0.15)
        self.play(FadeOut(head), FadeIn(net), LaggedStart(*[FadeIn(p, scale=0.6) for p in pages], lag_ratio=0.05), run_time=1.4)
        self.play(GrowArrow(arrow), run_time=0.6)

        self.at_word("on ne peut pas savoir")
        marks = VGroup(*[T("?", 30, C["muted"], weight=BOLD).next_to(l, RIGHT, buff=0.2) for l in lines])
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.1) for m in marks], lag_ratio=0.2), run_time=1.0)
        self.at_word("erreurs")
        self.play(lines[2].animate.set_fill(C["danger"]), marks[2].animate.set_color(C["danger"]), run_time=0.6)
        self.finish()


class S02(Narrated):
    key = "s02_thot"

    def construct(self):
        self.at_word("Tote")
        frame = box(8.4, 4.6, fill=C["bg"]).move_to(DOWN * 0.3)
        label = T("Vos documents", 30, weight=BOLD).next_to(frame, UP, buff=0.25, aligned_edge=LEFT)
        self.play(Create(frame), FadeIn(label), run_time=0.9)

        self.at_word("uniquement")
        self.play(frame.animate.set_fill(C["accent_soft"]), run_time=0.6)
        docs = VGroup(sheet("Cours"), sheet("Supports")).arrange(RIGHT, buff=1.0).move_to(frame)
        self.at_word("vos cours")
        self.play(FadeIn(docs[0], shift=UP * 0.4), run_time=0.6)
        self.at_word("supports")
        self.play(FadeIn(docs[1], shift=UP * 0.4), run_time=0.6)
        self.finish()


class S03(Narrated):
    key = "s03_exemple"

    def construct(self):
        self.at("Par exemple")
        doc = course_doc()
        self.play(FadeIn(doc, shift=LEFT * 0.3), run_time=0.8)

        self.at("Un élève demande")
        q = bubble("Qui a dessiné les entrées\ndu métro de Paris ?").move_to(LEFT * 1.7 + UP * 2.6)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=0.6)

        self.at("Tote va chercher")
        scan(doc, self)
        hit = doc.lines[4]
        self.play(hit.animate.set_fill(C["accent"]).stretch_to_fit_height(0.26), run_time=0.4)
        txt = T("Hector Guimard, architecte de\nl'Art nouveau, les dessine\nà partir de 1900 [1].", 28, line_spacing=0.9)
        ans = box(txt.width + 0.8, txt.height + 0.7).move_to(LEFT * 3.2 + UP * 0.1)
        txt.move_to(ans)
        who = T("Thot", 22, C["muted"], weight=BOLD).next_to(ans, UP, buff=0.12, aligned_edge=LEFT)
        self.at_word("puis rédiger")
        self.play(FadeIn(ans), FadeIn(who), run_time=0.4)
        self.play(Write(txt), run_time=1.3)

        self.at("Chaque phrase de la réponse")
        ref = txt[-4:-1]
        hl = SurroundingRectangle(ref, buff=0.07, fill_color=C["accent"], fill_opacity=1, stroke_width=0).set_z_index(-1)
        ans.set_z_index(-2)
        src = T("[1] Cours « Art nouveau », chapitre 2", 24, C["muted"]).next_to(ans, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(FadeIn(hl), run_time=0.4)
        self.play(FadeIn(src, shift=UP * 0.1), run_time=0.5)

        self.at("Une annotation cliquable")
        link = CubicBezier(hl.get_right() + RIGHT * 0.1, hl.get_right() + RIGHT * 1.6, hit.get_left() + LEFT * 1.6,
                           hit.get_left() + LEFT * 0.1, color=C["ink"], stroke_width=3)
        self.play(Indicate(hl, color=C["accent"], scale_factor=1.3), run_time=0.6)
        self.at_word("ouvrir la source")
        self.play(Create(link), run_time=0.7)
        self.play(Indicate(hit, color=C["accent"], scale_factor=1.08), run_time=0.7)
        self.finish()


class S04(Narrated):
    key = "s04_refus"

    def construct(self):
        doc = course_doc()
        self.add(doc)
        self.at("Un autre élève")
        q = bubble("Combien coûte l'entrée\ndu musée d'Orsay ?").move_to(LEFT * 1.9 + UP * 2.6)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=0.6)

        self.at("Vos documents n'en parlent pas")
        scan(doc, self, rt=0.8)
        none = T("Aucun passage ne répond", 24, C["muted"]).next_to(doc, DOWN, buff=0.2)
        self.play(FadeIn(none), run_time=0.3)

        self.at("Tote le fait savoir")
        txt = T("Les documents du cours ne traitent\npas de cette question, je ne peux\ndonc pas y répondre.", 26, line_spacing=0.9)
        ans = box(txt.width + 0.8, txt.height + 0.7).move_to(LEFT * 3.1 + UP * 0.1)
        txt.move_to(ans)
        who = T("Thot, hors du cours", 22, C["muted"], weight=BOLD).next_to(ans, UP, buff=0.12, aligned_edge=LEFT)
        self.play(FadeIn(ans), FadeIn(who), run_time=0.4)
        self.play(Write(txt), run_time=1.2)
        self.finish(tail=1.2)


class S05(Narrated):
    key = "s05_produire"

    def construct(self):
        self.at_word("Tote permet")
        src = sheet("Votre cours", 2.6, 3.2, (2.0, 1.8, 2.1, 1.4, 1.9, 1.6)).move_to(LEFT * 5.2 + UP * 0.7)
        self.play(FadeIn(src, shift=UP * 0.2), run_time=0.6)
        outs = VGroup(sheet("Parcours", 2.3, 2.6, (1.7, 1.2, 1.6, 1.0)), sheet("Fiche", 2.3, 2.6, (1.7, 1.5, 1.7, 1.2)),
                      sheet("Quiz", 2.3, 2.6, (1.7, 1.0, 1.7, 1.0)))
        outs.arrange(RIGHT, buff=0.4).move_to(RIGHT * 2.6 + UP * 0.7)
        arrow = Arrow(src.get_right(), outs.get_left(), color=C["muted"], stroke_width=4, buff=0.25)
        self.at_word("des parcours")
        self.play(GrowArrow(arrow), FadeIn(outs[0], shift=UP * 0.3), run_time=0.6)
        self.at_word("des fiches")
        self.play(FadeIn(outs[1], shift=UP * 0.3), run_time=0.5)
        self.at_word("des quiz")
        self.play(FadeIn(outs[2], shift=UP * 0.3), run_time=0.5)

        def row(text, y):
            return VGroup(tick(0.2), T(text, 28)).arrange(RIGHT, buff=0.3).move_to(UP * y).to_edge(LEFT, buff=0.6)

        self.at("Les données restent")
        r1 = row("Données hébergées en Europe", -2.2)
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.6)
        self.at_word("et l'établissement")
        r2 = row("Installation possible sur les serveurs de l'établissement", -3.05)
        self.play(FadeIn(r2, shift=RIGHT * 0.2), run_time=0.6)
        self.finish()


class S06(Narrated):
    key = "s06_fin"

    def construct(self):
        self.at("Tote prolonge")
        doc = sheet("Votre cours", 2.6, 3.2, (2.0, 1.8, 2.1, 1.4, 1.9, 1.6)).move_to(LEFT * 3.4 + UP * 0.4)
        pupil = Circle(radius=0.5, fill_color=TINT, fill_opacity=1, stroke_color=C["faint"], stroke_width=2).move_to(RIGHT * 3.4 + UP * 0.4)
        plabel = T("Votre élève", 28).next_to(pupil, DOWN, buff=0.25)
        self.play(FadeIn(doc, shift=UP * 0.2), run_time=0.7)
        link = Arrow(doc.get_right(), pupil.get_left(), color=C["ink"], stroke_width=4, buff=0.3)

        self.at("Vos élèves retrouvent")
        self.play(GrowArrow(link), FadeIn(pupil), FadeIn(plabel), run_time=0.8)
        when = VGroup(T("Le soir", 30, weight=BOLD), T("La veille d'un contrôle", 30, weight=BOLD)).arrange(RIGHT, buff=1.2).move_to(DOWN * 2.6)
        self.at_word("le soir")
        self.play(FadeIn(when[0], shift=UP * 0.15), run_time=0.5)
        self.at_word("la veille")
        self.play(FadeIn(when[1], shift=UP * 0.15), run_time=0.5)

        self.finish(tail=0.4)
        self.wipe(run_time=0.5)
        name = Text("Thot", font="PP Kyoto", font_size=130, color=C["ink"])
        rule = Rectangle(width=1.4, height=0.1, fill_color=C["accent"], fill_opacity=1, stroke_width=0)
        line = T("Un assistant qui répond à partir de vos documents", 34)
        VGroup(name, rule, line).arrange(DOWN, buff=0.45).move_to(ORIGIN)
        self.play(Write(name), run_time=0.9)
        self.play(GrowFromEdge(rule, LEFT), FadeIn(line, shift=UP * 0.15), run_time=0.7)
        self.wait(2.5)
