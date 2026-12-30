"""
The mean value theorem (Example 4.2, MIT 8.01SC course notes, Ch. 4)
MIT 8.01SC, Week 1 (Kinematics), Lesson 1.

If your average velocity over a trip was v_ave, then at some moment your
instantaneous velocity was exactly v_ave. For x = x0 + v0 t + (1/2) b t^2,
that moment is exactly halfway through the interval.

Run from this folder:  manim -pqh mean_value_theorem.py MeanValueTheorem
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from site_style import *  # colors, fonts and helpers shared with the website

X0, V0, Bc = 1.0, 1.0, 1.0           # x(t) = 1 + t + t^2/2
TI, TF = 0.6, 3.8
T1 = (TI + TF) / 2                    # 2.2
x = lambda t: X0 + V0 * t + 0.5 * Bc * t * t
v = lambda t: V0 + Bc * t
VAVG = (x(TF) - x(TI)) / (TF - TI)    # 3.2


class MeanValueTheorem(Narrated):
    def construct(self):
        self.title_card("8.01 · Week 1 · Example 4.2", "The mean value theorem",
                        "If you averaged 60, you hit 60 at some moment")
        self.question()
        self.position_graph()
        self.why_halfway()
        self.algebra()
        self.end_card("Average velocity is a real speedometer reading.")

    # ------------------------------------------------------------ 1. question
    def question(self):
        self.head("1 · The question", "Averaged 60 mph. Ever exactly 60?")
        c = DOWN * 0.6
        R = 2.0
        start, end = 210 * DEGREES, -30 * DEGREES
        ang = lambda mph: start + (end - start) * mph / 80
        dial = Arc(radius=R, start_angle=start, angle=end - start, arc_center=c, color=INK3, stroke_width=5)
        ticks = VGroup()
        for mph in range(0, 81, 20):
            a = ang(mph)
            p_out, p_in = c + R * np.array([np.cos(a), np.sin(a), 0]), c + (R - 0.22) * np.array([np.cos(a), np.sin(a), 0])
            ticks.add(Line(p_in, p_out, color=INK3, stroke_width=3))
            ticks.add(words(str(mph), 20, INK2).move_to(c + (R - 0.55) * np.array([np.cos(a), np.sin(a), 0])))
        a60 = ang(60)
        avg_mark = Line(c + (R + 0.05) * np.array([np.cos(a60), np.sin(a60), 0]),
                        c + (R + 0.45) * np.array([np.cos(a60), np.sin(a60), 0]), color=BLUE, stroke_width=6)
        avg_lab = words("average: 60", 20, BLUE).next_to(avg_mark.get_end(), UR, buff=0.08)
        mph = ValueTracker(25)
        needle = always_redraw(lambda: Line(c, c + (R - 0.35) * np.array([np.cos(ang(mph.get_value())), np.sin(ang(mph.get_value())), 0]),
                                            color=ACC, stroke_width=5))
        hub = Dot(c, radius=0.09, color=ACC)
        reading = always_redraw(lambda: words(f"{mph.get_value():.0f} mph", 30, INK, weight=SEMIBOLD).move_to(c + DOWN * 1.45))
        self.play(Create(dial), FadeIn(ticks), run_time=1.0)
        self.play(FadeIn(needle), FadeIn(hub), FadeIn(reading))
        self.say("You drive 180 miles in 3 hours. Your average speed is 60 mph.", hold=0.3)
        self.play(FadeIn(avg_mark), FadeIn(avg_lab))
        self.say("Was the speedometer ever showing exactly 60?", hold=1.2)
        self.play(mph.animate.set_value(48), run_time=1.2)
        self.play(mph.animate.set_value(60), run_time=0.8, rate_func=linear)
        flash = Circle(radius=0.35, color=BLUE, stroke_width=4).move_to(avg_mark.get_end())
        self.play(Create(flash), run_time=0.4)
        self.play(mph.animate.set_value(72), FadeOut(flash), run_time=1.0)
        self.say("Yes. To average 60, you can’t stay below 60 the whole time or above it the whole time.")
        self.say("Speed changes smoothly, so somewhere in between, you pass through exactly 60.", hold=2.6)
        self.say("That’s the mean value theorem. (“Mean” just means average.)", hold=2.2)
        self.clear_all()

    # ------------------------------------------------------ 2. position graph
    def position_graph(self):
        self.head("2 · On the position graph", "Chord slope = tangent slope, somewhere")
        ax = axes(4.4, 16, 7.4, 3.9, y_step=4).move_to(LEFT * 1.9 + UP * 0.2)
        lt = words("t", 20, INK3).next_to(ax.x_axis, RIGHT, buff=0.15)
        lx = words("x", 20, INK3).next_to(ax.y_axis, UP, buff=0.12)
        curve = ax.plot(x, x_range=[0, 4.4], color=INK, stroke_width=4)
        self.play(Create(ax), FadeIn(lt), FadeIn(lx), run_time=0.8)
        self.play(Create(curve), run_time=1.4)
        self.say(r"Here’s the position of an object that speeds up steadily: $x = x_0 + v_0t + \tfrac12 bt^2$.")

        pi, pf = ax.c2p(TI, x(TI)), ax.c2p(TF, x(TF))
        di, df = Dot(pi, color=BLUE, radius=0.08), Dot(pf, color=BLUE, radius=0.08)
        gi = DashedLine(pi, ax.c2p(TI, 0), color=INK3, stroke_width=1.5, dash_length=0.06)
        gf = DashedLine(pf, ax.c2p(TF, 0), color=INK3, stroke_width=1.5, dash_length=0.06)
        li = MathTex(r"t_i", font_size=36, color=INK).next_to(ax.c2p(TI, 0), DOWN, buff=0.15)
        lf = MathTex(r"t_f", font_size=36, color=INK).next_to(ax.c2p(TF, 0), DOWN, buff=0.15)
        self.play(FadeIn(di), FadeIn(df), Create(gi), Create(gf), FadeIn(li), FadeIn(lf))
        self.say(r"Pick a start time $t_i$ and an end time $t_f$.", hold=1.4)

        chord = Line(pi, pf, color=BLUE, stroke_width=4)
        self.play(Create(chord))
        self.say("Average velocity is displacement over time: the slope of this straight line joining them.")

        panel_x = 3.7
        r1 = words(f"chord slope (average):  {VAVG:.1f}", 22, BLUE)
        t = ValueTracker(TI + 0.15)
        r2 = always_redraw(lambda: words(f"tangent slope (now):     {v(t.get_value()):.1f}", 22, ACC)
                           .next_to(r1, DOWN, aligned_edge=LEFT, buff=0.18))
        r1.move_to(RIGHT * panel_x + UP * 1.6, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5)
        half = 1.0
        tan = always_redraw(lambda: Line(ax.c2p(t.get_value() - half, x(t.get_value()) - half * v(t.get_value())),
                                         ax.c2p(t.get_value() + half, x(t.get_value()) + half * v(t.get_value())),
                                         color=ACC, stroke_width=5))
        dt_ = always_redraw(lambda: Dot(ax.c2p(t.get_value(), x(t.get_value())), color=ACC, radius=0.08))
        self.play(FadeIn(r1))
        self.say("The instantaneous velocity is the slope of the tangent. Slide it along the curve.", hold=0.4)
        self.play(Create(tan), FadeIn(dt_), FadeIn(r2))
        self.play(t.animate.set_value(TF - 0.15), run_time=3.2, rate_func=smooth)
        self.say("Early on it’s shallower than the chord. Later it’s steeper. So somewhere they match.", hold=0.4)
        self.play(t.animate.set_value(T1), run_time=2.0, rate_func=smooth)

        match = SurroundingRectangle(VGroup(r1, r2), color=INK2, buff=0.15, corner_radius=0.12, stroke_width=1.5)
        g1 = DashedLine(ax.c2p(T1, x(T1)), ax.c2p(T1, 0), color=INK3, stroke_width=1.5, dash_length=0.06)
        l1 = MathTex(r"t_1", font_size=36, color=ACC).next_to(ax.c2p(T1, 0), DOWN, buff=0.15)
        self.play(Create(match), Create(g1), FadeIn(l1))
        self.say(r"At $t_1$ the tangent is parallel to the chord: the speedometer reads exactly the average.", hold=2.8)

        b1 = BraceBetweenPoints(ax.c2p(TI, 0), ax.c2p(T1, 0), DOWN, color=INK2).shift(DOWN * 0.5)
        b2 = BraceBetweenPoints(ax.c2p(T1, 0), ax.c2p(TF, 0), DOWN, color=INK2).shift(DOWN * 0.5)
        self.play(FadeIn(b1), FadeIn(b2))
        self.say("And for this motion, that moment lands exactly halfway between the start and the end. Why?", hold=2.8)
        self.clear_all()

    # --------------------------------------------------------- 3. why halfway
    def why_halfway(self):
        self.head("3 · Why halfway?", "Look at the velocity graph")
        ax = axes(4.4, 6, 7.4, 3.9, y_step=1).move_to(LEFT * 1.9 + UP * 0.2)
        lt = words("t", 20, INK3).next_to(ax.x_axis, RIGHT, buff=0.15)
        lv = words("v", 20, INK3).next_to(ax.y_axis, UP, buff=0.12)
        line = ax.plot(v, x_range=[0, 4.4], color=BLUE, stroke_width=4)
        self.play(Create(ax), FadeIn(lt), FadeIn(lv), run_time=0.8)
        self.play(Create(line), run_time=1.0)
        self.say(r"Same trip, but now we plot velocity. $v = v_0 + bt$ is a straight line.", hold=2.6)

        A, Bp = ax.c2p(TI, 0), ax.c2p(TF, 0)
        Cp, Dp = ax.c2p(TF, v(TF)), ax.c2p(TI, v(TI))
        E = ax.c2p(TF, v(TI))
        rect = Polygon(A, Bp, E, Dp, color=INK3, fill_color=SEP, fill_opacity=1, stroke_width=0)
        tri = Polygon(Dp, E, Cp, color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=0)
        li = MathTex(r"t_i", font_size=36).next_to(A, DOWN, buff=0.15)
        lf = MathTex(r"t_f", font_size=36).next_to(Bp, DOWN, buff=0.15)
        self.play(FadeIn(rect), FadeIn(tri), FadeIn(li), FadeIn(lf))
        self.say("The area under a velocity graph is the displacement.", hold=2.0)
        rl = words("rectangle", 20, INK).move_to(rect.get_center())
        tl = words("triangle", 20, ACC).move_to(tri.get_center() + RIGHT * 0.55 + DOWN * 0.15)
        self.play(FadeIn(rl), FadeIn(tl))
        self.say(r"A rectangle with a triangle on top. The triangle’s $\tfrac12\times$ base $\times$ height is where the $\tfrac12 b$ comes from.")

        M = ax.c2p(T1, VAVG)
        top_right = Polygon(M, ax.c2p(TF, VAVG), Cp, color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=0)
        low_left = Polygon(M, Dp, ax.c2p(TI, VAVG), color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=0)
        lower_tri = Polygon(Dp, E, ax.c2p(TF, VAVG), M, fill_color=ACC, fill_opacity=0.35, stroke_width=0)
        self.remove(tri); self.add(lower_tri, top_right)
        self.play(FadeOut(rl), FadeOut(tl), run_time=0.4)
        self.say("Now flatten the shape: cut off the top corner and flip it into the gap.", hold=0.4)
        self.play(Rotate(top_right, PI, about_point=M), run_time=1.6)
        level = DashedLine(ax.c2p(0, VAVG), ax.c2p(4.4, VAVG), color=ACC, stroke_width=2, dash_length=0.08)
        lab = words("average velocity", 20, ACC).next_to(level, RIGHT, buff=0.15)
        self.play(Create(level), FadeIn(lab))
        self.say("Same area, now a flat rectangle. Its height is the average velocity.", hold=2.4)
        dot = Dot(M, color=INK, radius=0.09)
        g = DashedLine(M, ax.c2p(T1, 0), color=INK2, stroke_width=1.5, dash_length=0.06)
        l1 = MathTex(r"t_1", font_size=36, color=ACC).next_to(ax.c2p(T1, 0), DOWN, buff=0.15)
        self.play(FadeIn(dot), Create(g), FadeIn(l1))
        self.say("The cut happens where the line crosses that height: exactly in the middle.")
        self.say(r"For a straight line, the average height is the height at the midpoint. That’s why $t_1$ is halfway.", hold=3.0)
        self.clear_all()

    # ------------------------------------------------------------- 4. algebra
    def algebra(self):
        self.head("4 · The algebra", "Example 4.2, line by line")
        H = {"color": ACC}
        steps = [
            MathTex(r"\Delta x", r"=", r"v_0(t_f-t_i)", r"+", r"\tfrac12 b", r"(t_f^2-t_i^2)", font_size=42),
            MathTex(r"t_f^2-t_i^2", r"=", r"(t_f-t_i)(t_f+t_i)", font_size=42),
            MathTex(r"v_{\text{ave}}", r"=", r"\frac{\Delta x}{t_f-t_i}", r"=", r"v_0", r"+", r"\tfrac12 b", r"(t_f+t_i)", font_size=42),
            MathTex(r"v_0+b\,t_1", r"=", r"v_0+", r"\tfrac12 b", r"(t_f+t_i)", r"\;\Rightarrow\;", r"t_1=\frac{t_i+t_f}{2}", font_size=42),
        ]
        steps[0][4].set_color(ACC); steps[2][6].set_color(ACC); steps[3][3].set_color(ACC)
        steps[1][2].set_color(BLUE)
        steps[3][6].set_color(INK)
        VGroup(*steps).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(DOWN * 0.25).to_edge(LEFT, buff=1.2)
        notes = [
            r"Plug both times into $x(t)$ and subtract. $x_0$ cancels; the $\tfrac12 b$ rides along.",
            "The step that looks like magic: difference of squares.",
            r"Divide by the time interval. $(t_f - t_i)$ cancels, and the $\tfrac12 b$ is still there.",
            r"Set the speedometer, $v = v_0 + bt$, equal to the average, and solve.",
        ]
        for i, (s, n) in enumerate(zip(steps, notes)):
            if i > 0:
                self.play(steps[i - 1].animate.set_opacity(0.45), run_time=0.3)
            self.play(Write(s), run_time=1.2)
            self.say(n, hold=max(2.4, len(n.split()) / 3.0))
        box = SurroundingRectangle(steps[3][6], color=ACC, buff=0.15, corner_radius=0.12, stroke_width=2.5)
        self.play(steps[3].animate.set_opacity(1), Create(box))
        self.say(r"$t_1$ is exactly halfway, same as the picture showed.", hold=2.0)
        self.say(r"Careful: this only works because velocity changes at a constant rate. Otherwise, $t_1$ shifts.", hold=3.0)
        self.clear_all()
