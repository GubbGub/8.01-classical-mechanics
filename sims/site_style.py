"""
Shared look for the 8.01 sims, so every video matches the tracker site.

LEARN: the site's dark mode uses these exact colors (see index.html :root).
The site's text font is Apple's San Francisco; Inter is the closest open font, so the
videos use Inter for words and LaTeX (the same Computer Modern look as KaTeX) for math.
"""
from manim import *

BG = "#000000"        # --bg (dark)
CARD = "#1C1C1E"      # --card (dark)
INK = "#F5F5F7"       # --ink
INK2 = "#A1A1A6"      # --ink-2
INK3 = "#78787E"      # --ink-3
SEP = "#38383A"       # --sep
ACC = "#FF5468"       # --accent (dark mode red)
BLUE = "#8FB0E8"      # the notes pages' blue

BODY = "Inter"
DISPLAY = "Inter Display"

# LEARN: subtitles are typeset with XeLaTeX so words come out in Inter (like the site's text)
# and anything between $...$ comes out as real math (like KaTeX on the site), on one baseline.
SANS = TexTemplate(
    tex_compiler="xelatex",
    output_format=".xdv",
    documentclass=r"\documentclass[preview,varwidth=80cm]{standalone}",
    # Inter has tall lowercase letters, so math is set ~15% larger to sit evenly beside it.
    preamble=r"\usepackage{amsmath}\usepackage{amssymb}\usepackage{fontspec}\setmainfont{Inter}"
             r"\DeclareMathSizes{10}{11.6}{8.5}{7}",
)


def line_of(text, size=30, color=INK):
    """One line of words with inline $math$, typeset together."""
    return Tex(text, tex_template=SANS, font_size=size, color=color)


W = config.frame_width
H = config.frame_height


def words(text, size=26, color=INK, weight=NORMAL, font=BODY):
    return Text(text, font=font, font_size=size, color=color, weight=weight)


def header(eyebrow, title):
    """Top-left label, like the eyebrow + heading on the site."""
    e = words(eyebrow.upper(), 18, ACC, weight=SEMIBOLD)
    t = words(title, 34, INK, weight=BOLD, font=DISPLAY)
    g = VGroup(e, t).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    return g.to_corner(UL, buff=0.55)


class Narrated(Scene):
    """A scene with one subtitle line at the bottom that changes smoothly."""

    def setup(self):
        self.camera.background_color = BG
        self._sub = None
        self._head = None

    def say(self, text, hold=None, color=INK):
        new = line_of(text, 30, color).to_edge(DOWN, buff=0.45)
        if new.width > W - 1.2:
            new.scale_to_fit_width(W - 1.2)
        if self._sub is None:
            self.play(FadeIn(new, shift=UP * 0.1), run_time=0.5)
        else:
            self.play(FadeOut(self._sub, shift=UP * 0.1), FadeIn(new, shift=UP * 0.1), run_time=0.5)
        self._sub = new
        # reading time: about 3.3 words per second, never under 1.6 s
        self.wait(hold if hold is not None else max(1.6, len(text.split()) / 3.3))

    def head(self, eyebrow, title):
        new = header(eyebrow, title)
        if self._head is None:
            self.play(FadeIn(new, shift=RIGHT * 0.15), run_time=0.6)
        else:
            self.play(FadeOut(self._head), FadeIn(new, shift=RIGHT * 0.15), run_time=0.6)
        self._head = new

    def clear_all(self, keep_head=False):
        keep = [self._head] if keep_head else []
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=0.6)
        self._sub = None
        if not keep_head:
            self._head = None

    def title_card(self, eyebrow, title, sub):
        e = words(eyebrow.upper(), 20, ACC, weight=SEMIBOLD)
        t = words(title, 60, INK, weight=BOLD, font=DISPLAY)
        s = line_of(sub, 34, INK2)
        g = VGroup(e, t, s).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(ORIGIN).to_edge(LEFT, buff=1.2)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in g], lag_ratio=0.2), run_time=1.4)
        self.wait(2.2)
        self.play(FadeOut(g), run_time=0.6)

    def end_card(self, line):
        t = words(line, 34, INK, weight=SEMIBOLD, font=DISPLAY)
        mark = words("Φ  8.01 notes · gubbgub.github.io", 20, INK3)
        g = VGroup(t, mark).arrange(DOWN, buff=0.4)
        self.play(FadeIn(t, shift=UP * 0.1), run_time=0.8)
        self.play(FadeIn(mark), run_time=0.5)
        self.wait(2.5)
        self.play(FadeOut(g), run_time=0.8)


def axes(x_max, y_max, x_len, y_len, x_step=1, y_step=1):
    return Axes(x_range=[0, x_max, x_step], y_range=[0, y_max, y_step], x_length=x_len, y_length=y_len,
                tips=False, axis_config={"color": INK3, "stroke_width": 2, "include_ticks": False})


def tex(s, size=44, color=INK):
    return MathTex(s, font_size=size, color=color)
