"""
Peeling the layers: position -> velocity -> acceleration
Week 1 (Kinematics), Lesson 1 of MIT 8.01SC.

The idea: a position formula like x = (1/2) b t^2 is BUILT from a constant acceleration b.
Taking a derivative doesn't add anything; it peels off one layer, until only b is left.

Run:  manim -pqh peeling_derivatives.py PeelingDerivatives
"""
from manim import *

BG = "#0B0B0F"
INK = "#F5F5F7"
MUTE = "#8E8E93"
POS = "#F5F5F7"       # position: white
VEL = "#8FB0E8"       # velocity: indigo-blue
ACC = "#FF5468"       # acceleration: red (the site's accent)

B = 2  # the constant b in x = (1/2) b t^2, so x = t^2


def caption(text, size=30):
    return Text(text, font_size=size, color=INK).to_edge(UP, buff=0.5)


class PeelingDerivatives(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.intro()
        self.runner()
        self.table()
        self.graphs()
        self.formulas()

    # ------------------------------------------------------------------ 1
    def intro(self):
        title = Text("Peeling the layers", font_size=56, color=INK, weight=BOLD)
        sub = Text("position  →  velocity  →  acceleration", font_size=30, color=MUTE)
        sub.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(title, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(sub))

    # ------------------------------------------------------------------ 2
    def runner(self):
        cap = caption("A runner speeding up at a steady rate (b = 2)")
        line = NumberLine(x_range=[0, 16, 1], length=11, color=MUTE, include_numbers=False).shift(DOWN * 0.3 + LEFT * 0.4)
        nums = VGroup(*[Text(str(n), font_size=20, color=MUTE).next_to(line.n2p(n), DOWN, buff=0.25)
                        for n in (0, 4, 8, 12, 16)])
        meters = Text("meters", font_size=20, color=MUTE).next_to(line, RIGHT, buff=0.3).shift(DOWN * 0.45)
        self.play(FadeIn(cap), Create(line), FadeIn(nums), FadeIn(meters))

        t = ValueTracker(0)
        dot = always_redraw(lambda: Dot(line.n2p(t.get_value() ** 2), radius=0.13, color=ACC))
        clock = always_redraw(lambda: Text(f"t = {t.get_value():.1f} s", font_size=26, color=INK)
                              .next_to(line, UP, buff=1.4).to_edge(LEFT, buff=1.0))
        self.add(dot, clock)

        marks = VGroup()
        gaps = VGroup()
        for sec in range(1, 5):
            self.play(t.animate.set_value(sec), run_time=1.1, rate_func=linear)
            m = Dot(line.n2p(sec ** 2), radius=0.07, color=INK)
            lab = Text(f"{sec}s", font_size=18, color=MUTE).next_to(m, UP, buff=0.15)
            marks.add(VGroup(m, lab))
            brace = BraceBetweenPoints(line.n2p((sec - 1) ** 2), line.n2p(sec ** 2), direction=DOWN, color=VEL)
            brace.shift(DOWN * 0.55)
            moved = Text(f"{2*sec-1} m", font_size=22, color=VEL).next_to(brace, DOWN, buff=0.1)
            gaps.add(VGroup(brace, moved))
            self.play(FadeIn(marks[-1]), GrowFromCenter(brace), FadeIn(moved), run_time=0.5)

        note = Text("Each second it covers MORE ground than the last: 1, 3, 5, 7",
                    font_size=26, color=VEL).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(note))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in (cap, line, nums, meters, dot, clock, marks, gaps, note)])

    # ------------------------------------------------------------------ 3
    def table(self):
        cap = caption("Now take differences, twice")
        self.play(FadeIn(cap))

        xs = [0, 1, 4, 9, 16]
        vs = [1, 3, 5, 7]
        as_ = [2, 2, 2]
        col = 1.6

        def row(values, y, color, offset=0.0):
            return VGroup(*[Text(str(v), font_size=40, color=color)
                            .move_to(RIGHT * ((i - 2) * col + offset + 0.6) + UP * y) for i, v in enumerate(values)])

        r_x = row(xs, 1.6, POS)
        r_v = row(vs, 0.0, VEL, offset=col / 2)
        r_a = row(as_, -1.6, ACC, offset=col)

        lx = Text("position (m)", font_size=22, color=POS)
        lv = Text("moved each second", font_size=22, color=VEL)
        la = Text("change in that", font_size=22, color=ACC)
        for lab, r in ((lx, r_x), (lv, r_v), (la, r_a)):
            lab.to_edge(LEFT, buff=0.5).set_y(r.get_y())

        self.play(FadeIn(lx), LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in r_x], lag_ratio=0.15))
        self.wait(0.5)

        def links(top, bottom, color):
            g = VGroup()
            for i, m in enumerate(bottom):
                g.add(Line(top[i].get_bottom(), m.get_top(), color=color, stroke_width=2, buff=0.1))
                g.add(Line(top[i + 1].get_bottom(), m.get_top(), color=color, stroke_width=2, buff=0.1))
            return g

        l1 = links(r_x, r_v, VEL)
        self.play(Create(l1), FadeIn(lv), LaggedStart(*[FadeIn(m) for m in r_v], lag_ratio=0.2))
        tag_v = Text("= velocity", font_size=24, color=VEL).next_to(r_v, RIGHT, buff=0.6)
        self.play(FadeIn(tag_v))
        self.wait(0.8)

        l2 = links(r_v, r_a, ACC)
        self.play(Create(l2), FadeIn(la), LaggedStart(*[FadeIn(m) for m in r_a], lag_ratio=0.2))
        tag_a = Text("= acceleration = b", font_size=24, color=ACC).next_to(r_a, RIGHT, buff=0.6)
        self.play(FadeIn(tag_a))
        box = SurroundingRectangle(r_a, color=ACC, buff=0.2, corner_radius=0.15)
        self.play(Create(box))

        note = Text("The 2 was there all along. Subtracting just uncovers it.",
                    font_size=26, color=INK).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(note))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ 4
    def graphs(self):
        cap = caption("Same idea with graphs: the slope of one is the height of the next", size=26)
        self.play(FadeIn(cap))

        def ax(y_max, y_step):
            return Axes(x_range=[0, 4, 1], y_range=[0, y_max, y_step], x_length=5.2, y_length=1.7,
                        axis_config={"color": MUTE, "stroke_width": 2, "include_ticks": False},
                        tips=False)

        ax_x, ax_v, ax_a = ax(16, 4), ax(8, 2), ax(4, 2)
        stack = VGroup(ax_x, ax_v, ax_a).arrange(DOWN, buff=0.55).shift(LEFT * 2.2 + DOWN * 0.35)
        names = VGroup(
            Text("position x", font_size=22, color=POS).next_to(ax_x, LEFT, buff=0.25),
            Text("velocity v", font_size=22, color=VEL).next_to(ax_v, LEFT, buff=0.25),
            Text("accel. a", font_size=22, color=ACC).next_to(ax_a, LEFT, buff=0.25),
        )
        gx = ax_x.plot(lambda t: t ** 2, x_range=[0, 4], color=POS, stroke_width=4)
        gv = ax_v.plot(lambda t: B * t, x_range=[0, 4], color=VEL, stroke_width=4)
        ga = ax_a.plot(lambda t: B, x_range=[0, 4], color=ACC, stroke_width=4)
        self.play(Create(stack), FadeIn(names))
        self.play(Create(gx), Create(gv), Create(ga), run_time=2)

        t = ValueTracker(0.5)

        def tangent(axes, f, slope, color):
            def make():
                tv = t.get_value()
                p0 = axes.c2p(tv - 0.6, f(tv) - 0.6 * slope(tv))
                p1 = axes.c2p(tv + 0.6, f(tv) + 0.6 * slope(tv))
                return Line(p0, p1, color=color, stroke_width=5)
            return always_redraw(make)

        tan_x = tangent(ax_x, lambda s: s ** 2, lambda s: 2 * s, VEL)
        dot_x = always_redraw(lambda: Dot(ax_x.c2p(t.get_value(), t.get_value() ** 2), color=POS))
        dot_v = always_redraw(lambda: Dot(ax_v.c2p(t.get_value(), B * t.get_value()), color=VEL, radius=0.1))
        drop = always_redraw(lambda: DashedLine(dot_x.get_center(), dot_v.get_center(), color=MUTE, stroke_width=1.5))

        read1 = always_redraw(lambda: VGroup(
            Text(f"t = {t.get_value():.1f} s", font_size=24, color=INK),
            Text(f"slope of x  = {2*t.get_value():.1f}", font_size=24, color=VEL),
            Text(f"height of v = {B*t.get_value():.1f}", font_size=24, color=VEL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.6).shift(UP * 1.2))

        self.play(Create(tan_x), FadeIn(dot_x), FadeIn(dot_v), FadeIn(drop), FadeIn(read1))
        self.play(t.animate.set_value(3.6), run_time=5, rate_func=smooth)
        self.wait(0.5)

        msg1 = Text("Steeper x graph → taller v graph", font_size=24, color=VEL)\
            .to_edge(RIGHT, buff=0.6).shift(DOWN * 0.2)
        self.play(FadeIn(msg1))
        self.wait(1.2)

        tan_v = tangent(ax_v, lambda s: B * s, lambda s: B, ACC)
        dot_a = always_redraw(lambda: Dot(ax_a.c2p(t.get_value(), B), color=ACC, radius=0.1))
        drop2 = always_redraw(lambda: DashedLine(dot_v.get_center(), dot_a.get_center(), color=MUTE, stroke_width=1.5))
        read2 = VGroup(
            Text("slope of v  = 2, always", font_size=24, color=ACC),
            Text("height of a = 2, always", font_size=24, color=ACC),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.6).shift(DOWN * 1.4)
        self.play(Create(tan_v), FadeIn(dot_a), FadeIn(drop2), FadeIn(read2))
        self.play(t.animate.set_value(0.6), run_time=4, rate_func=smooth)
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ 5
    def formulas(self):
        cap = caption("In symbols: each derivative peels off one layer")
        self.play(FadeIn(cap))

        x_eq = MathTex(r"x(t)", r"=", r"\tfrac{1}{2}", r"b", r"t^2", font_size=64)
        v_eq = MathTex(r"v(t)", r"=", r"b", r"t", font_size=64)
        a_eq = MathTex(r"a(t)", r"=", r"b", font_size=64)
        for eq, c in ((x_eq, POS), (v_eq, VEL), (a_eq, ACC)):
            eq[0].set_color(c)
        x_eq[3].set_color(ACC); v_eq[2].set_color(ACC); a_eq[2].set_color(ACC)
        col = VGroup(x_eq, v_eq, a_eq).arrange(DOWN, buff=0.9, aligned_edge=LEFT).shift(LEFT * 2.6)

        # LEARN: grab the b positions now; Transform animations reshuffle submobject lists afterward.
        b_spots = [x_eq[3].get_center(), v_eq[2].get_center(), a_eq[2].get_center()]
        arr1 = Arrow(x_eq.get_bottom() + LEFT * 1.2, v_eq.get_top() + LEFT * 1.2, buff=0.1, color=MUTE, stroke_width=3)
        arr2 = Arrow(v_eq.get_bottom() + LEFT * 1.2, a_eq.get_top() + LEFT * 1.2, buff=0.1, color=MUTE, stroke_width=3)
        n1 = Text("derivative: the 2 comes down, cancels the ½", font_size=22, color=MUTE)
        n2 = Text("derivative: t becomes 1", font_size=22, color=MUTE)
        for n, a in ((n1, arr1), (n2, arr2)):
            n.next_to(col, RIGHT, buff=0.6).set_y(a.get_center()[1])

        self.play(Write(x_eq))
        self.wait(0.6)
        self.play(GrowArrow(arr1), FadeIn(n1))
        self.play(TransformFromCopy(x_eq, v_eq))
        self.wait(0.6)
        self.play(GrowArrow(arr2), FadeIn(n2))
        self.play(TransformFromCopy(v_eq, a_eq))
        self.wait(0.5)

        rings = VGroup(*[Circle(radius=0.3, color=ACC, stroke_width=3).move_to(p) for p in b_spots])
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3))
        end = Text("b was packed into the position formula from the start.",
                   font_size=28, color=INK).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(end))
        self.wait(3.5)
        self.play(*[FadeOut(m) for m in self.mobjects])
