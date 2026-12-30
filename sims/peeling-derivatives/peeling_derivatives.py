"""
Peeling the layers: position -> velocity -> acceleration
MIT 8.01SC, Week 1 (Kinematics), Lesson 1.

A position formula like x = (1/2) b t^2 is BUILT from a constant acceleration b.
Taking a derivative doesn't add anything; it peels off one layer, until only b is left.

Run from this folder:  manim -pqh peeling_derivatives.py PeelingDerivatives
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from site_style import *  # colors, fonts and helpers shared with the website

B = 2          # x = (1/2) b t^2 = t^2
POS = INK      # position: white
VEL = BLUE     # velocity: blue
ACCEL = ACC    # acceleration: red


class PeelingDerivatives(Narrated):
    def construct(self):
        self.title_card("8.01 · Week 1 · Kinematics", "Peeling the layers",
                        r"Why $x=\tfrac12 bt^2$ hands back $b$ after two derivatives")
        marks = self.on_a_track()
        self.differences(marks)
        self.on_graphs()
        self.in_symbols()
        self.end_card("Each derivative peels off one layer.")

    # ------------------------------------------------------------- 1. track
    def on_a_track(self):
        self.head("1 · On a track", "A runner who speeds up steadily")
        line = NumberLine(x_range=[0, 16, 1], length=11, color=INK3, stroke_width=2).shift(DOWN * 0.1)
        nums = VGroup(*[words(str(n), 18, INK3).next_to(line.n2p(n), DOWN, buff=0.22) for n in (0, 4, 8, 12, 16)])
        unit = words("meters", 18, INK3).next_to(line, RIGHT, buff=0.25).shift(DOWN * 0.38)
        self.play(Create(line), FadeIn(nums), FadeIn(unit), run_time=1.2)
        self.say(r"Here’s a runner speeding up at a steady rate. We’ll use $b = 2$.")

        t = ValueTracker(0)
        dot = always_redraw(lambda: Dot(line.n2p(t.get_value() ** 2), radius=0.12, color=ACCEL))
        clock = always_redraw(lambda: words(f"t = {t.get_value():.1f} s", 24, INK)
                              .move_to(line.n2p(0) + UP * 1.55, aligned_edge=LEFT))
        self.play(FadeIn(dot), FadeIn(clock))
        self.say("Every second, we’ll drop a marker where they are.", hold=1.8)

        marks = VGroup()
        for sec in range(1, 5):
            self.play(t.animate.set_value(sec), run_time=1.0, rate_func=linear)
            m = Dot(line.n2p(sec ** 2), radius=0.07, color=INK)
            lab = words(str(sec ** 2), 22, INK).next_to(m, UP, buff=0.18)
            marks.add(VGroup(m, lab))
            self.play(FadeIn(marks[-1], scale=0.8), run_time=0.35)
        start = VGroup(Dot(line.n2p(0), radius=0.07, color=INK), words("0", 22, INK).next_to(line.n2p(0), UP, buff=0.18))
        self.play(FadeIn(start))
        marks.add_to_back(start)
        self.say("Positions at 0, 1, 2, 3 and 4 seconds: 0, 1, 4, 9 and 16 meters.")

        braces = VGroup()
        for sec in range(1, 5):
            br = BraceBetweenPoints(line.n2p((sec - 1) ** 2), line.n2p(sec ** 2), DOWN, color=VEL).shift(DOWN * 0.5)
            lab = words(f"{2*sec-1} m", 20, VEL).next_to(br, DOWN, buff=0.08)
            braces.add(VGroup(br, lab))
        self.say("Now look at how far they went during each second.", hold=1.0)
        self.play(LaggedStart(*[FadeIn(b_, shift=UP * 0.1) for b_ in braces], lag_ratio=0.35), run_time=2.0)
        self.say("1, then 3, then 5, then 7 meters. The gaps keep growing: that’s what speeding up means.")

        keep = VGroup(*[m[1] for m in marks])   # the position numbers carry into the next part
        self.play(*[FadeOut(o) for o in (line, nums, unit, dot, clock, braces)],
                  *[FadeOut(m[0]) for m in marks], run_time=0.7)
        self.remove(dot, clock)
        return keep

    # ------------------------------------------------------- 2. differences
    def differences(self, keep):
        self.head("2 · Take differences", "Subtract, then subtract again")
        col = 1.7
        xs, vs, as_ = [0, 1, 4, 9, 16], [1, 3, 5, 7], [2, 2, 2]

        def row(vals, y, color, off):
            return VGroup(*[words(str(v), 40, color).move_to(RIGHT * (0.9 + (i - 2) * col + off) + UP * y)
                            for i, v in enumerate(vals)])

        rx, rv, ra = row(xs, 1.35, POS, 0), row(vs, 0, VEL, col / 2), row(as_, -1.35, ACCEL, col)
        labels = VGroup(words("position", 22, POS), words("change each second", 22, VEL),
                        words("change of that", 22, ACCEL))
        for lab, r in zip(labels, (rx, rv, ra)):
            lab.to_edge(LEFT, buff=0.7).set_y(r.get_y())

        self.play(*[Transform(keep[i], rx[i]) for i in range(5)], FadeIn(labels[0]), run_time=1.2)
        self.remove(*keep); self.add(rx)
        self.say("Line the positions up in a row.", hold=1.4)
        self.say("Subtract each one from the next: how far the runner moved in that second.", hold=0.4)

        def subtract(top, bottom, color, slow):
            for i, res in enumerate(bottom):
                pair = SurroundingRectangle(VGroup(top[i], top[i + 1]), color=color, buff=0.14, corner_radius=0.12, stroke_width=2)
                wires = VGroup(Line(top[i].get_bottom(), res.get_top(), buff=0.12, color=color, stroke_width=2),
                               Line(top[i + 1].get_bottom(), res.get_top(), buff=0.12, color=color, stroke_width=2))
                rt = 0.7 if (slow and i < 2) else 0.35
                self.play(Create(pair), run_time=rt)
                self.play(Create(wires), FadeIn(res, shift=DOWN * 0.1), FadeOut(pair), run_time=rt)

        self.play(FadeIn(labels[1]), run_time=0.4)
        subtract(rx, rv, VEL, slow=True)
        tag_v = words("= velocity (m/s)", 22, VEL).next_to(rv, RIGHT, buff=0.5)
        self.play(FadeIn(tag_v))
        self.say("Change in position each second: that’s velocity.", hold=2.0)

        self.say("Now do the exact same thing to the velocities.", hold=0.4)
        self.play(FadeIn(labels[2]), run_time=0.4)
        subtract(rv, ra, ACCEL, slow=False)
        tag_a = words("= acceleration (m/s²)", 22, ACCEL).next_to(ra, RIGHT, buff=0.5)
        box = SurroundingRectangle(ra, color=ACCEL, buff=0.18, corner_radius=0.14, stroke_width=2.5)
        self.play(FadeIn(tag_a), Create(box))
        self.say(r"Every gap is 2. That’s $b$, the acceleration we started with.")
        self.say("Nothing new was added. Subtracting just uncovered the 2 that was built in.")
        self.clear_all()

    # ---------------------------------------------------------- 3. graphs
    def on_graphs(self):
        self.head("3 · On graphs", "Steepness of one is height of the next")
        self.say("A derivative is the same idea, with smaller and smaller time steps.", hold=2.4)

        ax_x, ax_v, ax_a = axes(4, 16, 6, 1.45, y_step=4), axes(4, 8, 6, 1.45, y_step=2), axes(4, 3, 6, 1.45)
        VGroup(ax_x, ax_v, ax_a).arrange(DOWN, buff=0.32).move_to(LEFT * 1.1 + DOWN * 0.3)
        names = VGroup(words("position", 20, POS), words("velocity", 20, VEL), words("acceleration", 20, ACCEL))
        for n, a in zip(names, (ax_x, ax_v, ax_a)):
            n.next_to(a, LEFT, buff=0.3).align_to(a, UP)

        gx = ax_x.plot(lambda s: s ** 2, x_range=[0, 4], color=POS, stroke_width=4)
        self.play(Create(ax_x), FadeIn(names[0]), run_time=0.8)
        self.play(Create(gx), run_time=1.4)
        self.say(r"This is the runner’s position over time: $x = t^2$.", hold=2.0)

        t = ValueTracker(1.0)
        def tangent_on(ax, f, df, color, half=0.7):
            return always_redraw(lambda: Line(
                ax.c2p(t.get_value() - half, f(t.get_value()) - half * df(t.get_value())),
                ax.c2p(t.get_value() + half, f(t.get_value()) + half * df(t.get_value())),
                color=color, stroke_width=5))

        dx = always_redraw(lambda: Dot(ax_x.c2p(t.get_value(), t.get_value() ** 2), color=POS, radius=0.08))
        tx_ = tangent_on(ax_x, lambda s: s ** 2, lambda s: 2 * s, VEL, half=0.45)
        self.play(FadeIn(dx), Create(tx_))
        self.say("Its derivative at any moment is how steep it is right there: the slope of this blue line.")

        readout = always_redraw(lambda: VGroup(
            words(f"t = {t.get_value():.1f} s", 22, INK),
            words(f"steepness of x:  {2*t.get_value():.1f}", 22, VEL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_edge(RIGHT, buff=0.6).shift(UP * 1.6))
        self.play(FadeIn(readout))
        self.play(t.animate.set_value(2.8), run_time=2.2)
        self.say("Later in the run, the curve is steeper, so the velocity is bigger.", hold=2.2)

        self.play(Create(ax_v), FadeIn(names[1]), run_time=0.8)
        self.say("Plot that steepness as a height underneath, moment by moment…", hold=0.6)
        self.play(t.animate.set_value(0), run_time=1.0)
        dv = always_redraw(lambda: Dot(ax_v.c2p(t.get_value(), B * t.get_value()), color=VEL, radius=0.09))
        drop = always_redraw(lambda: DashedLine(dx.get_center(), dv.get_center(), color=INK3, stroke_width=1.5, dash_length=0.06))
        trace_v = TracedPath(dv.get_center, stroke_color=VEL, stroke_width=4)
        self.add(trace_v, drop, dv)
        self.play(t.animate.set_value(3.5), run_time=4, rate_func=linear)
        self.say(r"…and the velocity graph draws itself: a straight line, $v = 2t$.", hold=2.4)

        self.play(Create(ax_a), FadeIn(names[2]), run_time=0.8)
        self.say("Do it again. The velocity graph is a straight line, so its steepness never changes.", hold=0.6)
        self.play(t.animate.set_value(0), run_time=1.0)
        tv_ = tangent_on(ax_v, lambda s: B * s, lambda s: B, ACCEL, half=0.55)
        da = always_redraw(lambda: Dot(ax_a.c2p(t.get_value(), B), color=ACCEL, radius=0.09))
        drop2 = always_redraw(lambda: DashedLine(dv.get_center(), da.get_center(), color=INK3, stroke_width=1.5, dash_length=0.06))
        trace_a = TracedPath(da.get_center, stroke_color=ACCEL, stroke_width=4)
        read2 = words("steepness of v:  2, always", 22, ACCEL).next_to(readout, DOWN, aligned_edge=LEFT, buff=0.16)
        self.add(trace_a, drop2, da)
        self.play(Create(tv_), FadeIn(read2), run_time=0.6)
        self.play(t.animate.set_value(3.5), run_time=4, rate_func=linear)
        self.say(r"A flat line at 2. The acceleration is $b$, at every moment.", hold=2.6)
        self.clear_all()

    # --------------------------------------------------------- 4. symbols
    def in_symbols(self):
        self.head("4 · In symbols", "The same thing, written down")
        x_eq = MathTex(r"x(t)", r"=", r"\tfrac12", r"b", r"t^2", font_size=66)
        v_eq = MathTex(r"v(t)", r"=", r"b", r"t", font_size=66)
        a_eq = MathTex(r"a(t)", r"=", r"b", font_size=66)
        for eq, c, bi in ((x_eq, POS, 3), (v_eq, VEL, 2), (a_eq, ACCEL, 2)):
            eq[0].set_color(c); eq[bi].set_color(ACCEL)
        colm = VGroup(x_eq, v_eq, a_eq).arrange(DOWN, buff=0.85, aligned_edge=LEFT).move_to(LEFT * 2.6 + DOWN * 0.2)
        b_spots = [x_eq[3].get_center(), v_eq[2].get_center(), a_eq[2].get_center()]

        def step_note(text, upper, lower):
            n = line_of(text, 28, INK2)
            n.next_to(colm, RIGHT, buff=0.9).set_y((upper.get_bottom()[1] + lower.get_top()[1]) / 2)
            arr = Arrow(UP * 0.3, DOWN * 0.3, buff=0, color=INK3, stroke_width=3,
                        max_tip_length_to_length_ratio=0.3).next_to(colm, LEFT, buff=0.35)
            arr.set_y(n.get_y())
            return n, arr

        self.play(Write(x_eq), run_time=1.2)
        self.say(r"The position formula has $b$ built into it.", hold=1.8)
        n1, a1 = step_note(r"derivative: the 2 cancels the $\tfrac12$", x_eq, v_eq)
        self.play(GrowArrow(a1), FadeIn(n1))
        self.play(FadeIn(v_eq, shift=DOWN * 0.2))
        self.say(r"Take one derivative: the power rule brings the 2 down, and it cancels the $\tfrac12$.")
        n2, a2 = step_note(r"derivative: $t$ becomes 1", v_eq, a_eq)
        self.play(GrowArrow(a2), FadeIn(n2))
        self.play(FadeIn(a_eq, shift=DOWN * 0.2))
        self.say(r"Take another: $t$ becomes 1, and only $b$ is left.", hold=2.2)
        marks = VGroup(*[Line(LEFT * 0.17, RIGHT * 0.17, color=ACCEL, stroke_width=5).move_to(p + DOWN * 0.36) for p in b_spots])
        self.play(LaggedStart(*[Create(m) for m in marks], lag_ratio=0.3), run_time=1.2)
        self.say(r"$b$ was there from the start. The derivatives just unpacked it.", hold=2.8)
        self.clear_all()
