# Peeling the layers: position → velocity → acceleration

**Week 1 · Lesson 1** (Kinematics), MIT 8.01SC

A position formula like x = ½bt² is built from a constant acceleration b. Each derivative peels off one layer until only b is left. The animation shows it three ways:

1. A runner on a number line covering 1, 3, 5, 7 m in successive seconds.
2. Differences of the positions (velocity), then differences of those (acceleration = 2 every time).
3. Stacked x, v and a graphs: the slope of each graph is the height of the one below it.

4. The same thing in symbols.

**Watch:** `peeling-derivatives.mp4` (about 2 min), also embedded in the Chapter 4 notes.

Shared colors and fonts live in `../site_style.py` so every sim matches the website.

**Run it yourself** (Manim Community 0.19+):

```
manim -pqh peeling_derivatives.py PeelingDerivatives
```
