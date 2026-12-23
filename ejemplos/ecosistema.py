# Un ecosistema de conejos y zorros, dibujado con __viz__
#
# Función: simular     dias = 60

import random

ANCHO, ALTO, CELDA = 16, 10, 24      # la pradera: 16 × 10 parcelas de 24 px
VISTA = 3                            # un zorro ve conejos a 3 parcelas como mucho


class Animal:
    def __init__(self, ident, especie, x, y, energia):
        self.ident = ident
        self.especie = especie          # "conejo" o "zorro"
        self.x, self.y = x, y
        self.energia = energia
        self.presa = None               # para un zorro: el conejo al que persigue


class Ecosistema:
    def __init__(self, semilla):
        self.azar = random.Random(semilla)
        self.dia = 0
        self.hierba = [[self.azar.randint(1, 3) for _ in range(ANCHO)] for _ in range(ALTO)]
        self.animales = []
        self.siguiente_id = 0
        self.eventos = []               # (id, icono, x, y): lo que pasó hoy (nacimientos y cazas)
        self.historia = []              # (conejos, zorros) al final de cada día
        self.poblar(conejos=14, zorros=3)

    # @un_paso
    def poblar(self, conejos, zorros):
        for _ in range(conejos):
            self.nacer("conejo", self.azar.randrange(ANCHO), self.azar.randrange(ALTO), 6)
        for _ in range(zorros):
            self.nacer("zorro", self.azar.randrange(ANCHO), self.azar.randrange(ALTO), 12)

    # ───────── reglas del mundo ─────────
    def nacer(self, especie, x, y, energia):
        self.animales.append(Animal(self.siguiente_id, especie, x, y, energia))
        self.siguiente_id += 1

    def vecina(self, x, y):
        dx, dy = self.azar.choice([(1, 0), (-1, 0), (0, 1), (0, -1), (0, 0)])
        return min(ANCHO - 1, max(0, x + dx)), min(ALTO - 1, max(0, y + dy))

    def acercarse(self, a, objetivo):
        a.x += (objetivo.x > a.x) - (objetivo.x < a.x)
        a.y += (objetivo.y > a.y) - (objetivo.y < a.y)

    def conejo_actua(self, c):
        c.x, c.y = self.vecina(c.x, c.y)
        if self.hierba[c.y][c.x] > 0:
            self.hierba[c.y][c.x] -= 1
            c.energia += 2
        c.energia -= 1
        if c.energia >= 7:
            c.energia //= 2
            self.nacer("conejo", c.x, c.y, c.energia)
            self.eventos.append((self.siguiente_id, "✨", c.x, c.y))

    def zorro_actua(self, z, conejos):
        a_la_vista = [c for c in conejos if c.energia > 0 and abs(c.x - z.x) + abs(c.y - z.y) <= VISTA]
        z.presa = min(a_la_vista, key=lambda c: abs(c.x - z.x) + abs(c.y - z.y), default=None)
        if z.presa is None:
            z.x, z.y = self.vecina(z.x, z.y)       # sin presas a la vista: deambula
        else:
            self.acercarse(z, z.presa)
            if (z.x, z.y) == (z.presa.x, z.presa.y):
                z.presa.energia = 0
                z.energia += 4
                self.eventos.append((self.siguiente_id + 1000 * self.dia, "💀", z.x, z.y))
                z.presa = None
        z.energia -= 1
        if z.energia >= 24:
            z.energia //= 2
            self.nacer("zorro", z.x, z.y, z.energia)

    def inmigrar(self):
        """Un ecosistema abierto: si quedan muy pocos de una especie, a veces llega alguien del bosque vecino."""
        for especie, minimo, prob, energia in (("conejo", 4, 0.5, 6), ("zorro", 1, 0.15, 14)):
            if sum(a.especie == especie for a in self.animales) < minimo and self.azar.random() < prob:
                x, y = self.azar.choice([(0, self.azar.randrange(ALTO)), (ANCHO - 1, self.azar.randrange(ALTO))])
                self.nacer(especie, x, y, energia)
                self.eventos.append((self.siguiente_id + 5000, "🌿", x, y))

    # @un_paso
    def vivir_un_dia(self):
        self.dia += 1
        self.eventos = []
        conejos = [a for a in self.animales if a.especie == "conejo"]
        for c in conejos:
            self.conejo_actua(c)
        for z in [a for a in self.animales if a.especie == "zorro"]:
            self.zorro_actua(z, conejos)
        self.animales = [a for a in self.animales if a.energia > 0]
        self.inmigrar()
        self.hierba = [[min(3, h + (self.azar.random() < 0.4)) for h in fila] for fila in self.hierba]
        n_conejos = sum(a.especie == "conejo" for a in self.animales)
        self.historia.append((n_conejos, len(self.animales) - n_conejos))

    # ───────── cómo se dibuja ─────────
    def __viz__(self, v):
        W, H = ANCHO * CELDA, ALTO * CELDA
        verdes = ["#3a2a1a", "#3f5a2a", "#2f8a45", "#3fd46a"]          # tierra → hierba alta
        parcelas = [v.rect(x * CELDA, y * CELDA, CELDA - 1, CELDA - 1, relleno=verdes[h], radio=3, clave=f"p{x},{y}")
                    for y, fila in enumerate(self.hierba) for x, h in enumerate(fila)]
        centro = lambda a: (a.x * CELDA + CELDA / 2, a.y * CELDA + CELDA / 2)

        def animal(a):
            cx, cy = centro(a)
            zorro = a.especie == "zorro"
            tope = 24 if zorro else 7
            return v.grupo(
                v.circulo(0, 0, 10, relleno="#0b0614", opacidad=0.55),
                v.rotulo(0, 6, "🦊" if zorro else "🐇", tam=17 if zorro else 14),
                v.rect(-9, 11, 18, 3, relleno="linea", radio=1.5),
                v.rect(-9, 11, 18 * min(1, a.energia / tope), 3, relleno="rosa" if zorro else "lima", radio=1.5),
                x=cx, y=cy, clave=f"a{a.ident}")

        persecuciones = [v.linea(*centro(z), *centro(z.presa), color="peligro", grosor=1.5, discontinua=True,
                                 opacidad=0.8, clave=f"caza{z.ident}")
                         for z in self.animales if z.especie == "zorro" and z.presa is not None]
        eventos = [v.rotulo(x * CELDA + CELDA / 2, y * CELDA + 4, icono, tam=14, clave=f"e{self.dia}-{n}")
                   for n, (_, icono, x, y) in enumerate(self.eventos)]

        # gráfica de poblaciones: siempre 30 puntos (los días que faltan repiten el último) → la línea se estira suave
        hist = (self.historia or [(0, 0)])[-30:]
        hist = hist + [hist[-1]] * (30 - len(hist))
        tope = max(4, max(max(c, z) for c, z in hist))
        linea = lambda i: "M" + " L".join(f"{k * (W - 8) / 29 + 4:.1f},{78 - p[i] * 70 / tope:.1f}" for k, p in enumerate(hist))
        conejos = sum(a.especie == "conejo" for a in self.animales)
        zorros = len(self.animales) - conejos
        estado, color = (("sin conejos: los zorros pasan hambre", "peligro") if not conejos else
                         ("sin zorros: los conejos se disparan", "aviso") if not zorros else
                         ("plaga de zorros", "rosa") if zorros > conejos else ("conviven", "vida"))
        grafica = v.lienzo(W, 86,
            v.rect(0, 0, W, 86, relleno="#0b0614", borde="linea", radio=8),
            v.camino(linea(0), borde="lima", grosor=2, brillo=3, clave="g-conejos"),
            v.camino(linea(1), borde="rosa", grosor=2, brillo=3, clave="g-zorros"),
            v.rotulo(8, 14, f"🐇 {conejos}", color="lima", tam=11, ancla="inicio"),
            v.rotulo(70, 14, f"🦊 {len(self.animales) - conejos}", color="rosa", tam=11, ancla="inicio"),
            v.rotulo(W - 8, 14, "poblaciones", color="tenue", tam=9, ancla="fin"))

        return v.tarjeta(
            v.fila(v.texto(f"Día {self.dia}", grande=True),
                   v.etiqueta(estado, color)),
            v.campo("hierba", v.lienzo(W, H, v.grupo(*parcelas, clave="pradera"),
                                       v.campo("animales", v.grupo(*persecuciones, *map(animal, self.animales), clave="fauna")),
                                       v.campo("eventos", v.grupo(*eventos, clave="eventos")))),
            v.campo("historia", grafica),
            titulo="Ecosistema · presas y depredadores",
        )


def simular(dias):
    mundo = Ecosistema(semilla=7)
    for _ in range(dias):
        mundo.vivir_un_dia()
    return mundo.historia
