# Función: resolver     discos = 4

COLORES = ["#ff3ea5", "#ff9a3c", "#ffd166", "#5cff9d", "#3ef0ff", "#a77bff"]


class Hanoi:
    def __init__(self, discos):
        self.torres = [list(range(discos, 0, -1)), [], []]
        self.en_alto = None          # (disco, torre): el que viaja por el aire
        self.movimientos = 0

    # @un_paso
    def levantar(self, torre):
        self.en_alto = (self.torres[torre].pop(), torre)

    # @un_paso
    def llevar(self, torre):
        self.en_alto = (self.en_alto[0], torre)

    # @un_paso
    def soltar(self):
        disco, torre = self.en_alto
        self.torres[torre].append(disco)
        self.en_alto = None
        self.movimientos += 1

    def __viz__(self, v):
        def disco(n, torre, y):
            ancho = 34 + n * 20
            color = COLORES[(n - 1) % len(COLORES)]
            return v.rect(90 + torre * 150 - ancho / 2, y, ancho, 20, radio=10, brillo=5, clave=f"disco{n}",
                          relleno=v.degradado(color, v.mezcla(color, "#12091a", 0.45), angulo=90))

        postes = [v.rect(87 + t * 150, 70, 6, 140, relleno="#3a2564", radio=3, clave=f"poste{t}") for t in range(3)]
        piezas = [disco(n, t, 190 - 22 * i) for t, torre in enumerate(self.torres) for i, n in enumerate(torre)]
        if self.en_alto:
            piezas.append(disco(*self.en_alto, 28))
        base = v.rect(10, 212, 460, 8, relleno=v.degradado("magia", "rosa"), radio=4)
        return v.tarjeta(
            v.lienzo(480, 230, *postes, base, v.grupo(*piezas, clave="discos")),
            v.fila(v.texto("Movimientos", color="tenue"), v.texto(self.movimientos, grande=True, color="cian")),
            titulo="Torres de Hanói")


# @viz label: {n}: {a}→{b}
def mover(juego, n, a, b, libre):
    if n == 0:
        return
    mover(juego, n - 1, a, libre, b)
    juego.levantar(a)
    juego.llevar(b)
    juego.soltar()
    mover(juego, n - 1, libre, b, a)


def resolver(discos):
    juego = Hanoi(discos)
    mover(juego, discos, 0, 2, 1)
    return juego.movimientos
