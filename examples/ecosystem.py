# An ecosystem of rabbits and foxes, drawn with __viz__
#
# Function: simulate     days = 60

import random

WIDTH, HEIGHT, CELL = 16, 10, 24      # the meadow: 16 × 10 plots of 24 px
SIGHT = 3                            # a fox sees rabbits up to 3 plots away


class Animal:
    def __init__(self, ident, species, x, y, energy):
        self.ident = ident
        self.species = species          # "rabbit" or "fox"
        self.x, self.y = x, y
        self.energy = energy
        self.prey = None               # for a fox: the rabbit it is chasing


class Ecosystem:
    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.day = 0
        self.grass = [[self.rng.randint(1, 3) for _ in range(WIDTH)] for _ in range(HEIGHT)]
        self.animals = []
        self.next_id = 0
        self.events = []               # (id, icon, x, y): what happened today (births and hunts)
        self.history = []              # (rabbits, foxes) at the end of each day
        self.populate(rabbits=14, foxes=3)

    # @one_step
    def populate(self, rabbits, foxes):
        for _ in range(rabbits):
            self.be_born("rabbit", self.rng.randrange(WIDTH), self.rng.randrange(HEIGHT), 6)
        for _ in range(foxes):
            self.be_born("fox", self.rng.randrange(WIDTH), self.rng.randrange(HEIGHT), 12)

    # ───────── rules of the world ─────────
    def be_born(self, species, x, y, energy):
        self.animals.append(Animal(self.next_id, species, x, y, energy))
        self.next_id += 1

    def neighbor(self, x, y):
        dx, dy = self.rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1), (0, 0)])
        return min(WIDTH - 1, max(0, x + dx)), min(HEIGHT - 1, max(0, y + dy))

    def approach(self, a, target):
        a.x += (target.x > a.x) - (target.x < a.x)
        a.y += (target.y > a.y) - (target.y < a.y)

    def rabbit_acts(self, c):
        c.x, c.y = self.neighbor(c.x, c.y)
        if self.grass[c.y][c.x] > 0:
            self.grass[c.y][c.x] -= 1
            c.energy += 2
        c.energy -= 1
        if c.energy >= 7:
            c.energy //= 2
            self.be_born("rabbit", c.x, c.y, c.energy)
            self.events.append((self.next_id, "✨", c.x, c.y))

    def fox_acts(self, z, rabbits):
        in_sight = [c for c in rabbits if c.energy > 0 and abs(c.x - z.x) + abs(c.y - z.y) <= SIGHT]
        z.prey = min(in_sight, key=lambda c: abs(c.x - z.x) + abs(c.y - z.y), default=None)
        if z.prey is None:
            z.x, z.y = self.neighbor(z.x, z.y)       # no prey in sight: it wanders
        else:
            self.approach(z, z.prey)
            if (z.x, z.y) == (z.prey.x, z.prey.y):
                z.prey.energy = 0
                z.energy += 4
                self.events.append((self.next_id + 1000 * self.day, "💀", z.x, z.y))
                z.prey = None
        z.energy -= 1
        if z.energy >= 24:
            z.energy //= 2
            self.be_born("fox", z.x, z.y, z.energy)

    def immigrate(self):
        """An open ecosystem: if very few of a species are left, sometimes one arrives from the forest next door."""
        for species, minimum, prob, energy in (("rabbit", 4, 0.5, 6), ("fox", 1, 0.15, 14)):
            if sum(a.species == species for a in self.animals) < minimum and self.rng.random() < prob:
                x, y = self.rng.choice([(0, self.rng.randrange(HEIGHT)), (WIDTH - 1, self.rng.randrange(HEIGHT))])
                self.be_born(species, x, y, energy)
                self.events.append((self.next_id + 5000, "🌿", x, y))

    # @one_step
    def live_one_day(self):
        self.day += 1
        self.events = []
        rabbits = [a for a in self.animals if a.species == "rabbit"]
        for c in rabbits:
            self.rabbit_acts(c)
        for z in [a for a in self.animals if a.species == "fox"]:
            self.fox_acts(z, rabbits)
        self.animals = [a for a in self.animals if a.energy > 0]
        self.immigrate()
        self.grass = [[min(3, h + (self.rng.random() < 0.4)) for h in row] for row in self.grass]
        n_rabbits = sum(a.species == "rabbit" for a in self.animals)
        self.history.append((n_rabbits, len(self.animals) - n_rabbits))

    # ───────── how it is drawn ─────────
    def __viz__(self, v):
        W, H = WIDTH * CELL, HEIGHT * CELL
        greens = ["#3a2a1a", "#3f5a2a", "#2f8a45", "#3fd46a"]          # soil → tall grass
        plots = [v.rect(x * CELL, y * CELL, CELL - 1, CELL - 1, fill=greens[h], radius=3, key=f"p{x},{y}")
                 for y, row in enumerate(self.grass) for x, h in enumerate(row)]
        center = lambda a: (a.x * CELL + CELL / 2, a.y * CELL + CELL / 2)

        def animal(a):
            cx, cy = center(a)
            fox = a.species == "fox"
            top = 24 if fox else 7
            return v.group(
                v.circle(0, 0, 10, fill="#0b0614", opacity=0.55),
                v.label(0, 6, "🦊" if fox else "🐇", size=17 if fox else 14),
                v.rect(-9, 11, 18, 3, fill="line", radius=1.5),
                v.rect(-9, 11, 18 * min(1, a.energy / top), 3, fill="pink" if fox else "lime", radius=1.5),
                x=cx, y=cy, key=f"a{a.ident}")

        chases = [v.line(*center(z), *center(z.prey), color="danger", thickness=1.5, dashed=True,
                         opacity=0.8, key=f"hunt{z.ident}")
                  for z in self.animals if z.species == "fox" and z.prey is not None]
        events = [v.label(x * CELL + CELL / 2, y * CELL + 4, icon, size=14, key=f"e{self.day}-{n}")
                  for n, (_, icon, x, y) in enumerate(self.events)]

        # chart of the populations: always 30 points (missing days repeat the last one) → the line stretches smoothly
        hist = (self.history or [(0, 0)])[-30:]
        hist = hist + [hist[-1]] * (30 - len(hist))
        top = max(4, max(max(c, z) for c, z in hist))
        line = lambda i: "M" + " L".join(f"{k * (W - 8) / 29 + 4:.1f},{78 - p[i] * 70 / top:.1f}" for k, p in enumerate(hist))
        rabbits = sum(a.species == "rabbit" for a in self.animals)
        foxes = len(self.animals) - rabbits
        state, color = (("no rabbits: the foxes go hungry", "danger") if not rabbits else
                        ("no foxes: the rabbits soar", "warning") if not foxes else
                        ("plague of foxes", "pink") if foxes > rabbits else ("living together", "life"))
        chart = v.canvas(W, 86,
            v.rect(0, 0, W, 86, fill="#0b0614", stroke="line", radius=8),
            v.path(line(0), stroke="lime", thickness=2, glow=3, key="g-rabbits"),
            v.path(line(1), stroke="pink", thickness=2, glow=3, key="g-foxes"),
            v.label(8, 14, f"🐇 {rabbits}", color="lime", size=11, anchor="start"),
            v.label(70, 14, f"🦊 {len(self.animals) - rabbits}", color="pink", size=11, anchor="start"),
            v.label(W - 8, 14, "populations", color="dim", size=9, anchor="end"))

        return v.card(
            v.row(v.text(f"Day {self.day}", big=True),
                  v.badge(state, color)),
            v.field("grass", v.canvas(W, H, v.group(*plots, key="meadow"),
                                      v.field("animals", v.group(*chases, *map(animal, self.animals), key="fauna")),
                                      v.field("events", v.group(*events, key="events")))),
            v.field("history", chart),
            title="Ecosystem · prey and predators",
        )


def simulate(days):
    world = Ecosystem(seed=7)
    for _ in range(days):
        world.live_one_day()
    return world.history
