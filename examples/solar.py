# WHAT TO WATCH: real gravity (Newton, Verlet integrator) drawn with __viz__. The Sun, four
# planets and a comet in a very eccentric orbit: notice how the comet SPEEDS UP as it passes
# near the Sun (its speed arrow stretches and its tail always points away from the Sun), the
# trail of each orbit and the clock of years. Each body is a group with its key: from one step
# to the next it glides along its orbit.
#
# Function: orbit     fortnights = 36
# Try this too:          fortnights = 80   (the comet passes near the Sun again)

import math

G = 4 * math.pi ** 2          # units: AU, years, solar masses → a planet at 1 AU goes round once a year
SCALE = 52                   # px per AU
CENTER = 190


class Body:
    def __init__(self, name, mass, x, y, vx, vy, radius, color):
        self.name, self.mass, self.radius, self.color = name, mass, radius, color
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.trail = []


class SolarSystem:
    @staticmethod
    def planet(name, distance, radius, color, mass=3e-6, phase=0.0):
        """A planet in a circular orbit at `distance` AU (orbital speed = sqrt(G·M/r))."""
        v = math.sqrt(G / distance)
        return Body(name, mass, distance * math.cos(phase), distance * math.sin(phase),
                    -v * math.sin(phase), v * math.cos(phase), radius, color)

    # @one_step
    def __init__(self):
        self.t = 0.0
        self.bodies = [
            Body("Sun", 1.0, 0, 0, 0, 0, 16, "#ffb84d"),
            self.planet("Mercury", 0.55, 4, "#c6f25e", phase=1.0),
            self.planet("Venus", 1.0, 6, "#ffd38f", phase=2.6),
            self.planet("Earth", 1.55, 6.5, "#3ef0ff", phase=4.4),
            self.planet("Mars", 2.4, 5, "#ff3e6c", phase=0.3),
            Body("Comet", 1e-9, 3.3, 0.0, 0.0, 1.55, 3, "#ffffff"),
        ]

    def accelerations(self):
        acc = []
        for a in self.bodies:
            ax = ay = 0.0
            for b in self.bodies:
                if a is b:
                    continue
                dx, dy = b.x - a.x, b.y - a.y
                d3 = (dx * dx + dy * dy) ** 1.5 + 1e-9
                ax += G * b.mass * dx / d3
                ay += G * b.mass * dy / d3
            acc.append((ax, ay))
        return acc

    # @one_step
    def advance_two_weeks(self):
        dt = 1 / 26 / 16                     # 16 substeps per fortnight (velocity Verlet)
        for _ in range(16):
            a0 = self.accelerations()
            for c, (ax, ay) in zip(self.bodies, a0):
                c.x += c.vx * dt + 0.5 * ax * dt * dt
                c.y += c.vy * dt + 0.5 * ay * dt * dt
            a1 = self.accelerations()
            for c, (ax0, ay0), (ax1, ay1) in zip(self.bodies, a0, a1):
                c.vx += 0.5 * (ax0 + ax1) * dt
                c.vy += 0.5 * (ay0 + ay1) * dt
        self.t += 1 / 26
        for c in self.bodies[1:]:
            c.trail = (c.trail + [(c.x, c.y)])[-26:]

    # ───────── how it is drawn ─────────
    def __viz__(self, v):
        px = lambda x, y: (CENTER + x * SCALE, CENTER - y * SCALE)
        stars = [v.circle((i * 97) % 380, (i * 53 + i * i) % 380, 0.6 + (i % 3) * 0.4, fill="#ffffff",
                          opacity=0.25 + (i % 4) * 0.12, key=f"s{i}") for i in range(70)]

        def trail(c):
            points = c.trail or [(c.x, c.y)]
            points = [points[0]] * (26 - len(points)) + points          # always 26 points: the trail glides smoothly
            d = "M" + " L".join("{:.1f},{:.1f}".format(*px(x, y)) for x, y in points)
            return v.path(d, stroke=c.color, thickness=1.6, opacity=0.45, key=f"trail-{c.name}")

        def body(c):
            x, y = px(c.x, c.y)
            speed = math.hypot(c.vx, c.vy)
            parts = [v.circle(0, 0, c.radius, fill=c.color, glow=c.radius * 0.9)]
            if c.name == "Comet":                                   # the tail points away from the Sun
                dist = math.hypot(c.x, c.y) or 1
                length = 10 + 60 / dist
                parts.insert(0, v.line(0, 0, c.x / dist * length, -c.y / dist * length, color="active", thickness=3, opacity=0.6))
            if c.name != "Sun":
                parts.append(v.line(0, 0, c.vx * 3.2, -c.vy * 3.2, color="pink", thickness=1.3, arrow=True, opacity=0.85))
                parts.append(v.label(0, -c.radius - 6, c.name if c.name != "Comet" else f"Comet · {speed:.1f} AU/year",
                                     color="dim", size=9))
            return v.group(*parts, x=x, y=y, key=c.name)

        comet = self.bodies[-1]
        return v.card(
            v.row(v.text(f"Year {self.t:.2f}", big=True),
                  v.badge(f"comet at {math.hypot(comet.x, comet.y):.2f} AU from the Sun", "active")),
            v.field("bodies", v.canvas(380, 380,
                v.rect(0, 0, 380, 380, fill="#05030b", radius=12),
                v.group(*stars, key="sky"),
                v.group(*map(trail, self.bodies[1:]), key="trails"),
                v.group(*map(body, self.bodies), key="bodies"))),
            v.field("t", v.bar(self.t % 1, max=1, color="active", width=380, height=4)),
            title="Solar system · Newton's gravity",
        )


def orbit(fortnights):
    system = SolarSystem()
    for _ in range(fortnights):
        system.advance_two_weeks()
    return round(system.t, 2)
