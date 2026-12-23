"""Tres en raya contra la máquina, jugado DESDE LA ANIMACIÓN (motor en vivo).

Anima `jugar()`: el programa pregunta tu jugada con input() y la respondes pulsando una casilla del tablero (cada
casilla es un v.boton) o escribiendo «fila,columna» en la caja que aparece. La máquina piensa con minimax (2 jugadas por
delante): verás en el árbol de llamadas cómo explora las jugadas antes de responder.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from codeanimator_viz import Viz

LINEAS = [[(f, c) for c in range(3)] for f in range(3)] + [[(f, c) for f in range(3)] for c in range(3)] \
    + [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]


class Tablero:
    def __init__(self):
        self.casillas = [[" "] * 3 for _ in range(3)]
        self.turno = "X"
        self.mensaje = "Tu turno: pulsa una casilla"

    def ganador(self):
        for linea in LINEAS:
            a, b, c = (self.casillas[f][col] for f, col in linea)
            if a != " " and a == b == c:
                return a
        return "empate" if all(x != " " for fila in self.casillas for x in fila) else None

    def libres(self):
        return [(f, c) for f in range(3) for c in range(3) if self.casillas[f][c] == " "]

    def __viz__(self, v: Viz):
        L = 64
        piezas = [v.rect(0, 0, 3 * L + 16, 3 * L + 16, relleno=v.degradado("#160c22", "#0b0614", angulo=90), radio=14, borde="linea")]
        for f in range(3):
            for c in range(3):
                x, y = 8 + c * L, 8 + f * L
                marca = self.casillas[f][c]
                casilla = v.rect(x + 3, y + 3, L - 6, L - 6, relleno="#1c1030" if marca == " " else "#120a1e", borde="linea", radio=9,
                                 clave=f"c{f}{c}")
                piezas.append(v.boton(casilla, f"{f},{c}") if marca == " " else casilla)
                if marca == "X":
                    piezas.append(v.linea(x + 16, y + 16, x + L - 16, y + L - 16, color="cian", grosor=5, clave=f"x1{f}{c}"))
                    piezas.append(v.linea(x + L - 16, y + 16, x + 16, y + L - 16, color="cian", grosor=5, clave=f"x2{f}{c}"))
                elif marca == "O":
                    piezas.append(v.circulo(x + L / 2, y + L / 2, L / 2 - 15, borde="rosa", grosor=5, brillo=6, clave=f"o{f}{c}"))
        return v.tarjeta(v.lienzo(3 * L + 16, 3 * L + 16, *piezas), v.texto(self.mensaje, color="aviso"), titulo="Tres en raya")


def minimax(t: Tablero, jugador: str, profundidad: int = 0) -> int:
    """Valor de la posición para la máquina (O), mirando como mucho 2 jugadas por delante: ve sus victorias
    inmediatas y tus amenazas, y el árbol de llamadas se puede leer entero."""
    g = t.ganador()
    if g == "O":
        return 10 - profundidad
    if g == "X":
        return profundidad - 10
    if g == "empate" or profundidad >= 2:
        return 0
    valores = []
    for f, c in t.libres():
        t.casillas[f][c] = jugador
        valores.append(minimax(t, "X" if jugador == "O" else "O", profundidad + 1))
        t.casillas[f][c] = " "
    return max(valores) if jugador == "O" else min(valores)


def jugada_maquina(t: Tablero) -> tuple[int, int]:
    # a igualdad de valor, el centro y las esquinas primero
    preferencia = [(1, 1), (0, 0), (0, 2), (2, 0), (2, 2), (0, 1), (1, 0), (1, 2), (2, 1)]
    mejor, valor = None, -99
    for f, c in sorted(t.libres(), key=preferencia.index):
        t.casillas[f][c] = "O"
        v = minimax(t, "X", 1)
        t.casillas[f][c] = " "
        if v > valor:
            mejor, valor = (f, c), v
    return mejor


def jugar():
    t = Tablero()
    while t.ganador() is None:
        texto = input("Tu jugada (fila,columna): ")
        try:
            f, c = (int(x) for x in texto.split(","))
        except ValueError:
            t.mensaje = f"«{texto}» no es fila,columna"
            continue
        if not (0 <= f < 3 and 0 <= c < 3) or t.casillas[f][c] != " ":
            t.mensaje = "Esa casilla no vale"
            continue
        t.casillas[f][c] = "X"
        if t.ganador() is None:
            t.mensaje = "La máquina piensa…"
            f, c = jugada_maquina(t)
            t.casillas[f][c] = "O"
        t.mensaje = "Tu turno: pulsa una casilla"
    g = t.ganador()
    t.mensaje = "¡Empate!" if g == "empate" else ("¡Has ganado!" if g == "X" else "Gana la máquina")
    print(t.mensaje)
    return g
