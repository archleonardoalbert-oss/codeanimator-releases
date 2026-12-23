# QUÉ MIRAR: un incendio forestal (autómata celular) dibujado con __viz__. Cada parcela
# interpola su color: bosque verde → llamas que brillan → brasas → ceniza, y el bosque
# rebrota poco a poco. El viento (la flecha de la brújula) empuja el fuego hacia el este;
# a mitad del incendio cambia y llega la lluvia 🌧, que apaga las llamas por donde pasa.
# La gráfica de abajo cuenta árboles vivos y parcelas ardiendo día a día.
#
# Función: arder     horas = 34
# Prueba también:        horas = 60   (rebrote: el bosque vuelve)

import random

COLS, FILAS, LADO = 20, 13, 17
BOSQUE, FUEGO, BRASA, CENIZA = 0, 1, 2, 3


class Bosque:
    def __init__(self, semilla):
        self.azar = random.Random(semilla)
        self.hora = 0
        self.celdas = [[BOSQUE if self.azar.random() < 0.93 else CENIZA for _ in range(COLS)] for _ in range(FILAS)]
        self.celdas[FILAS // 2][2] = FUEGO                        # el rayo
        self.viento = (1, 0)                                      # sopla hacia el este
        self.lluvia = None                                        # columna por la que pasa la lluvia
        self.historia = []

    # @un_paso
    def pasar_una_hora(self):
        self.hora += 1
        if self.hora == 14:
            self.viento = (0, 1)                                  # rola al sur
        if self.hora >= 22:
            self.lluvia = (self.hora - 22) * 2                    # un frente de lluvia avanza desde el oeste
        nuevo = [fila[:] for fila in self.celdas]
        for y in range(FILAS):
            for x in range(COLS):
                c = self.celdas[y][x]
                if c == FUEGO:
                    nuevo[y][x] = BRASA
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < COLS and 0 <= ny < FILAS and self.celdas[ny][nx] == BOSQUE:
                            prob = 0.97 if (dx, dy) == self.viento else 0.6
                            if self.azar.random() < prob:
                                nuevo[ny][nx] = FUEGO
                elif c == BRASA:
                    nuevo[y][x] = CENIZA
                elif c == CENIZA and self.azar.random() < 0.03:
                    nuevo[y][x] = BOSQUE                          # rebrote
                if self.lluvia is not None and abs(x - self.lluvia) <= 2 and nuevo[y][x] == FUEGO:
                    nuevo[y][x] = BRASA
        self.celdas = nuevo
        vivos = sum(fila.count(BOSQUE) for fila in nuevo)
        ardiendo = sum(fila.count(FUEGO) for fila in nuevo)
        self.historia.append((vivos, ardiendo))

    def __viz__(self, v):
        W, H = COLS * LADO, FILAS * LADO
        estilo = {BOSQUE: ("#2f8a45", 0), FUEGO: ("#ff9a3c", 8), BRASA: ("#ff3e6c", 3), CENIZA: ("#3a3346", 0)}
        parcelas = []
        for y, fila in enumerate(self.celdas):
            for x, c in enumerate(fila):
                color, brillo = estilo[c]
                parcelas.append(v.rect(x * LADO + 1, y * LADO + 1, LADO - 2, LADO - 2, relleno=color, radio=4,
                                       brillo=brillo, clave=f"{x},{y}"))
        dx, dy = self.viento
        brujula = v.grupo(v.circulo(0, 0, 16, relleno="#0b0614", borde="linea"),
                          v.linea(-dx * 10, -dy * 10, dx * 11, dy * 11, color="activo", grosor=2.5, flecha=True, clave="aguja"),
                          x=W - 22, y=22, clave="brujula")
        lluvia = []
        if self.lluvia is not None:
            lluvia = [v.rect((self.lluvia - 2) * LADO, 0, 5 * LADO, H, relleno="#5aa8ff", opacidad=0.18, clave="frente"),
                      v.rotulo((self.lluvia + 0.5) * LADO, 20, "🌧", tam=20, clave="nube")]
        hist = (self.historia or [(0, 0)])[-40:]
        hist = [hist[0]] * (40 - len(hist)) + hist
        total = COLS * FILAS
        curva = lambda i, k: "M" + " L".join(f"{j * (W - 8) / 39 + 4:.1f},{58 - min(1, p[i] * k / total) * 38:.1f}" for j, p in enumerate(hist))
        vivos, ardiendo = hist[-1]
        return v.tarjeta(
            v.fila(v.texto(f"Hora {self.hora}", grande=True),
                   v.etiqueta(f"🔥 {ardiendo}", "naranja" if ardiendo else "tenue"),
                   v.etiqueta(f"🌲 {vivos}", "vida"),
                   self.lluvia is not None and v.etiqueta("lluvia", "azul")),
            v.campo("celdas", v.lienzo(W, H, v.grupo(*parcelas, clave="parcelas"), v.grupo(*lluvia, clave="lluvia"),
                                       v.campo("viento", brujula))),
            v.campo("historia", v.lienzo(W, 62,
                v.rect(0, 0, W, 62, relleno="#0b0614", borde="linea", radio=8),
                v.camino(curva(0, 1), borde="vida", grosor=2, clave="vivos"),
                v.camino(curva(1, 4), borde="naranja", grosor=2, brillo=3, clave="fuego"),
                v.rotulo(W - 6, 12, "árboles · fuego ×4", color="tenue", tam=9, ancla="fin"))),
            titulo="Incendio forestal",
        )


def arder(horas):
    bosque = Bosque(semilla=11)
    for _ in range(horas):
        bosque.pasar_una_hora()
    return bosque.historia[-1]
