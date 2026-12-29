# WHAT TO WATCH: a wildfire (a cellular automaton) drawn with __viz__. Each plot interpolates
# its color: green forest → glowing flames → embers → ash, and the forest grows back little by
# little. The wind (the arrow of the compass) pushes the fire to the east; halfway through it
# changes and the rain 🌧 arrives, putting out the flames wherever it goes.
# The chart below counts living trees and burning plots hour by hour.
#
# Function: burn     hours = 34
# Try this too:       hours = 60   (regrowth: the forest comes back)

import random

COLS, ROWS, SIDE = 20, 13, 17
TREES, FIRE, EMBERS, ASH = 0, 1, 2, 3


class Forest:
    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.hour = 0
        self.cells = [[TREES if self.rng.random() < 0.93 else ASH for _ in range(COLS)] for _ in range(ROWS)]
        self.cells[ROWS // 2][2] = FIRE                        # the lightning
        self.wind = (1, 0)                                      # it blows to the east
        self.rain = None                                        # the column the rain is passing over
        self.history = []

    # @one_step
    def pass_one_hour(self):
        self.hour += 1
        if self.hour == 14:
            self.wind = (0, 1)                                  # it turns south
        if self.hour >= 22:
            self.rain = (self.hour - 22) * 2                    # a rain front advances from the west
        new = [row[:] for row in self.cells]
        for y in range(ROWS):
            for x in range(COLS):
                c = self.cells[y][x]
                if c == FIRE:
                    new[y][x] = EMBERS
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < COLS and 0 <= ny < ROWS and self.cells[ny][nx] == TREES:
                            prob = 0.97 if (dx, dy) == self.wind else 0.6
                            if self.rng.random() < prob:
                                new[ny][nx] = FIRE
                elif c == EMBERS:
                    new[y][x] = ASH
                elif c == ASH and self.rng.random() < 0.03:
                    new[y][x] = TREES                          # regrowth
                if self.rain is not None and abs(x - self.rain) <= 2 and new[y][x] == FIRE:
                    new[y][x] = EMBERS
        self.cells = new
        alive = sum(row.count(TREES) for row in new)
        burning = sum(row.count(FIRE) for row in new)
        self.history.append((alive, burning))

    def __viz__(self, v):
        W, H = COLS * SIDE, ROWS * SIDE
        style = {TREES: ("#2f8a45", 0), FIRE: ("#ff9a3c", 8), EMBERS: ("#ff3e6c", 3), ASH: ("#3a3346", 0)}
        plots = []
        for y, row in enumerate(self.cells):
            for x, c in enumerate(row):
                color, glow = style[c]
                plots.append(v.rect(x * SIDE + 1, y * SIDE + 1, SIDE - 2, SIDE - 2, fill=color, radius=4,
                                    glow=glow, key=f"{x},{y}"))
        dx, dy = self.wind
        compass = v.group(v.circle(0, 0, 16, fill="#0b0614", stroke="line"),
                          v.line(-dx * 10, -dy * 10, dx * 11, dy * 11, color="active", thickness=2.5, arrow=True, key="needle"),
                          x=W - 22, y=22, key="compass")
        rain = []
        if self.rain is not None:
            rain = [v.rect((self.rain - 2) * SIDE, 0, 5 * SIDE, H, fill="#5aa8ff", opacity=0.18, key="front"),
                    v.label((self.rain + 0.5) * SIDE, 20, "🌧", size=20, key="cloud")]
        hist = (self.history or [(0, 0)])[-40:]
        hist = [hist[0]] * (40 - len(hist)) + hist
        total = COLS * ROWS
        curve = lambda i, k: "M" + " L".join(f"{j * (W - 8) / 39 + 4:.1f},{58 - min(1, p[i] * k / total) * 38:.1f}" for j, p in enumerate(hist))
        alive, burning = hist[-1]
        return v.card(
            v.row(v.text(f"Hour {self.hour}", big=True),
                  v.badge(f"🔥 {burning}", "orange" if burning else "dim"),
                  v.badge(f"🌲 {alive}", "life"),
                  self.rain is not None and v.badge("rain", "blue")),
            v.field("cells", v.canvas(W, H, v.group(*plots, key="plots"), v.group(*rain, key="rain"),
                                      v.field("wind", compass))),
            v.field("history", v.canvas(W, 62,
                v.rect(0, 0, W, 62, fill="#0b0614", stroke="line", radius=8),
                v.path(curve(0, 1), stroke="life", thickness=2, key="alive"),
                v.path(curve(1, 4), stroke="orange", thickness=2, glow=3, key="fire"),
                v.label(W - 6, 12, "trees · fire ×4", color="dim", size=9, anchor="end"))),
            title="Wildfire",
        )


def burn(hours):
    forest = Forest(seed=11)
    for _ in range(hours):
        forest.pass_one_hour()
    return forest.history[-1]
