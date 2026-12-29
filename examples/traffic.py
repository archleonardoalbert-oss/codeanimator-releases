# WHAT TO WATCH: a traffic jam that appears out of nowhere (the Nagel–Schreckenberg model) on
# a roundabout, drawn with __viz__. Each car is a group that ROTATES around the center (rotate
# = the distance it has travelled): that is why it moves smoothly along the arc. The color is its
# speed (red, stopped → green, flat out), the traffic light stops the cars every few seconds, and
# the “braking waves” travel backwards even though the cars go forward.
#
# Function: drive     seconds = 40
# Try this too:        seconds = 80   (with the random braking, the jam is born and dissolves)

import random

CELLS = 48                  # the roundabout has 48 cells
VMAX = 4


class Car:
    def __init__(self, ident, cell):
        self.ident = ident
        self.travelled = cell   # cells travelled in total (it always grows: the rotation never “jumps” from 359° to 0°)
        self.speed = 0

    @property
    def cell(self):
        return self.travelled % CELLS


class Roundabout:
    def __init__(self, cars, seed):
        self.rng = random.Random(seed)
        self.second = 0
        self.cars = [Car(i, t) for i, t in enumerate(sorted(self.rng.sample(range(CELLS), cars)))]
        self.green_light = True

    # @one_step
    def advance(self):
        self.second += 1
        if self.second % 7 == 0:
            self.green_light = not self.green_light
        taken = {c.cell for c in self.cars}
        for c in self.cars:
            gap = 1
            while (c.cell + gap) % CELLS not in taken and gap <= VMAX:
                gap += 1
            to_light = (CELLS - c.cell) % CELLS or CELLS
            limit = gap - 1 if self.green_light else min(gap - 1, to_light - 1)
            c.speed = min(c.speed + 1, VMAX, limit)               # speed up without crashing
            if c.speed > 0 and self.rng.random() < 0.2:
                c.speed -= 1                                           # the distracted driver who brakes
        for c in self.cars:
            c.travelled += c.speed

    def __viz__(self, v):
        R, C = 130, 160
        colors = ["danger", "warning", "yellow", "lime", "life"]

        def car(c):
            angle = c.travelled * 360 / CELLS
            return v.group(
                v.rect(R - 9, -6, 18, 12, fill=colors[c.speed], radius=3, glow=3 if c.speed else 0),
                v.rect(R + 3, -4, 4, 8, fill="#0b0614", opacity=0.6),
                x=C, y=C, rotate=angle, key=f"c{c.ident}")

        marks = [v.group(v.line(R - 22, 0, R - 16, 0, color="line", thickness=2), x=C, y=C, rotate=i * 360 / CELLS, key=f"m{i}")
                 for i in range(0, CELLS, 2)]
        lamp = "life" if self.green_light else "danger"
        speeds = [sum(c.speed == k for c in self.cars) for k in range(VMAX + 1)]
        histogram = v.row(*[v.column(v.bar(n, max=max(1, len(self.cars)), color=colors[k], width=40, height=8),
                                     v.text(f"v={k}: {n}", color="dim"), key=f"h{k}")
                            for k, n in enumerate(speeds)], gap=6)
        return v.card(
            v.row(v.text(f"t = {self.second} s", big=True),
                  v.field("green_light", v.badge("light is green" if self.green_light else "light is red", lamp))),
            v.field("cars", v.canvas(320, 320,
                v.circle(C, C, R + 16, fill="#1a1230", stroke="line", thickness=2),
                v.circle(C, C, R - 16, fill="#0b0614", stroke="line", thickness=2),
                v.group(*marks, key="marks"),
                v.rect(C + R + 20, C - 18, 10, 24, fill="#0b0614", stroke="line", radius=3),
                v.circle(C + R + 25, C - 8, 4, fill=lamp, glow=10, key="lamp"),
                v.group(*map(car, self.cars), key="cars"),
                v.label(C, C - 4, f"{sum(c.speed for c in self.cars) / len(self.cars):.1f}", color="text", size=22, bold=True),
                v.label(C, C + 14, "average speed", color="dim", size=9))),
            histogram,
            title="Roundabout · jam waves",
        )


def drive(seconds):
    roundabout = Roundabout(cars=18, seed=3)
    for _ in range(seconds):
        roundabout.advance()
    return [c.speed for c in roundabout.cars]
