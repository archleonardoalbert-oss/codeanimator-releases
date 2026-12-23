# QUÉ MIRAR: gravedad de verdad (Newton, integrador de Verlet) dibujada con __viz__. El Sol,
# cuatro planetas y un cometa en órbita muy excéntrica: fíjate en que el cometa ACELERA al
# pasar cerca del Sol (su flecha de velocidad se estira y su cola apunta siempre lejos del
# Sol), en las estelas de cada órbita y en el reloj de años. Cada cuerpo es un grupo con su
# clave: entre paso y paso se desplaza suave por su órbita.
#
# Función: orbitar     quincenas = 36
# Prueba también:        quincenas = 80   (el cometa vuelve a pasar junto al Sol)

import math

G = 4 * math.pi ** 2          # unidades: UA, años, masas solares → un planeta a 1 UA da una vuelta por año
ESCALA = 52                   # px por UA
CENTRO = 190


class Cuerpo:
    def __init__(self, nombre, masa, x, y, vx, vy, radio, color):
        self.nombre, self.masa, self.radio, self.color = nombre, masa, radio, color
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.estela = []


class SistemaSolar:
    @staticmethod
    def planeta(nombre, distancia, radio, color, masa=3e-6, fase=0.0):
        """Un planeta en órbita circular a `distancia` UA (velocidad orbital = sqrt(G·M/r))."""
        v = math.sqrt(G / distancia)
        return Cuerpo(nombre, masa, distancia * math.cos(fase), distancia * math.sin(fase),
                      -v * math.sin(fase), v * math.cos(fase), radio, color)

    # @un_paso
    def __init__(self):
        self.t = 0.0
        self.cuerpos = [
            Cuerpo("Sol", 1.0, 0, 0, 0, 0, 16, "#ffb84d"),
            self.planeta("Mercurio", 0.55, 4, "#c6f25e", fase=1.0),
            self.planeta("Venus", 1.0, 6, "#ffd38f", fase=2.6),
            self.planeta("Tierra", 1.55, 6.5, "#3ef0ff", fase=4.4),
            self.planeta("Marte", 2.4, 5, "#ff3e6c", fase=0.3),
            Cuerpo("Cometa", 1e-9, 3.3, 0.0, 0.0, 1.55, 3, "#ffffff"),
        ]

    def aceleraciones(self):
        acc = []
        for a in self.cuerpos:
            ax = ay = 0.0
            for b in self.cuerpos:
                if a is b:
                    continue
                dx, dy = b.x - a.x, b.y - a.y
                d3 = (dx * dx + dy * dy) ** 1.5 + 1e-9
                ax += G * b.masa * dx / d3
                ay += G * b.masa * dy / d3
            acc.append((ax, ay))
        return acc

    # @un_paso
    def avanzar_una_quincena(self):
        dt = 1 / 26 / 16                     # 16 subpasos por quincena (Verlet de velocidades)
        for _ in range(16):
            a0 = self.aceleraciones()
            for c, (ax, ay) in zip(self.cuerpos, a0):
                c.x += c.vx * dt + 0.5 * ax * dt * dt
                c.y += c.vy * dt + 0.5 * ay * dt * dt
            a1 = self.aceleraciones()
            for c, (ax0, ay0), (ax1, ay1) in zip(self.cuerpos, a0, a1):
                c.vx += 0.5 * (ax0 + ax1) * dt
                c.vy += 0.5 * (ay0 + ay1) * dt
        self.t += 1 / 26
        for c in self.cuerpos[1:]:
            c.estela = (c.estela + [(c.x, c.y)])[-26:]

    # ───────── cómo se dibuja ─────────
    def __viz__(self, v):
        px = lambda x, y: (CENTRO + x * ESCALA, CENTRO - y * ESCALA)
        estrellas = [v.circulo((i * 97) % 380, (i * 53 + i * i) % 380, 0.6 + (i % 3) * 0.4, relleno="#ffffff",
                               opacidad=0.25 + (i % 4) * 0.12, clave=f"s{i}") for i in range(70)]

        def estela(c):
            puntos = c.estela or [(c.x, c.y)]
            puntos = [puntos[0]] * (26 - len(puntos)) + puntos          # siempre 26 puntos: la estela se desliza suave
            d = "M" + " L".join("{:.1f},{:.1f}".format(*px(x, y)) for x, y in puntos)
            return v.camino(d, borde=c.color, grosor=1.6, opacidad=0.45, clave=f"estela-{c.nombre}")

        def cuerpo(c):
            x, y = px(c.x, c.y)
            vel = math.hypot(c.vx, c.vy)
            partes = [v.circulo(0, 0, c.radio, relleno=c.color, brillo=c.radio * 0.9)]
            if c.nombre == "Cometa":                                   # la cola apunta lejos del Sol
                dist = math.hypot(c.x, c.y) or 1
                largo = 10 + 60 / dist
                partes.insert(0, v.linea(0, 0, c.x / dist * largo, -c.y / dist * largo, color="activo", grosor=3, opacidad=0.6))
            if c.nombre != "Sol":
                partes.append(v.linea(0, 0, c.vx * 3.2, -c.vy * 3.2, color="rosa", grosor=1.3, flecha=True, opacidad=0.85))
                partes.append(v.rotulo(0, -c.radio - 6, c.nombre if c.nombre != "Cometa" else f"Cometa · {vel:.1f} UA/año",
                                       color="tenue", tam=9))
            return v.grupo(*partes, x=x, y=y, clave=c.nombre)

        cometa = self.cuerpos[-1]
        return v.tarjeta(
            v.fila(v.texto(f"Año {self.t:.2f}", grande=True),
                   v.etiqueta(f"cometa a {math.hypot(cometa.x, cometa.y):.2f} UA del Sol", "activo")),
            v.campo("cuerpos", v.lienzo(380, 380,
                v.rect(0, 0, 380, 380, relleno="#05030b", radio=12),
                v.grupo(*estrellas, clave="cielo"),
                v.grupo(*map(estela, self.cuerpos[1:]), clave="estelas"),
                v.grupo(*map(cuerpo, self.cuerpos), clave="cuerpos"))),
            v.campo("t", v.barra(self.t % 1, max=1, color="activo", ancho=380, alto=4)),
            titulo="Sistema solar · gravedad de Newton",
        )


def orbitar(quincenas):
    sistema = SistemaSolar()
    for _ in range(quincenas):
        sistema.avanzar_una_quincena()
    return round(sistema.t, 2)
