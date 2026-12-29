"""Tic-tac-toe against the machine, played FROM THE ANIMATION (live engine).

Animate `play()`: the program asks for your move with input() and you answer by clicking a square of the board (each
square is a v.button) or by typing “row,column” in the box that appears. The machine thinks with minimax (2 moves
ahead): in the call tree you will see how it explores the moves before answering.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from codeanimator_viz import Viz

LINES = [[(r, c) for c in range(3)] for r in range(3)] + [[(r, c) for r in range(3)] for c in range(3)] \
    + [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]


class Board:
    def __init__(self):
        self.squares = [[" "] * 3 for _ in range(3)]
        self.turn = "X"
        self.message = "Your turn: click a square"

    def winner(self):
        for line in LINES:
            a, b, c = (self.squares[r][col] for r, col in line)
            if a != " " and a == b == c:
                return a
        return "draw" if all(x != " " for row in self.squares for x in row) else None

    def free(self):
        return [(r, c) for r in range(3) for c in range(3) if self.squares[r][c] == " "]

    def __viz__(self, v: Viz):
        L = 64
        pieces = [v.rect(0, 0, 3 * L + 16, 3 * L + 16, fill=v.gradient("#160c22", "#0b0614", angle=90), radius=14, stroke="line")]
        for r in range(3):
            for c in range(3):
                x, y = 8 + c * L, 8 + r * L
                mark = self.squares[r][c]
                square = v.rect(x + 3, y + 3, L - 6, L - 6, fill="#1c1030" if mark == " " else "#120a1e", stroke="line", radius=9,
                                key=f"c{r}{c}")
                pieces.append(v.button(square, f"{r},{c}") if mark == " " else square)
                if mark == "X":
                    pieces.append(v.line(x + 16, y + 16, x + L - 16, y + L - 16, color="cyan", thickness=5, key=f"x1{r}{c}"))
                    pieces.append(v.line(x + L - 16, y + 16, x + 16, y + L - 16, color="cyan", thickness=5, key=f"x2{r}{c}"))
                elif mark == "O":
                    pieces.append(v.circle(x + L / 2, y + L / 2, L / 2 - 15, stroke="pink", thickness=5, glow=6, key=f"o{r}{c}"))
        return v.card(v.canvas(3 * L + 16, 3 * L + 16, *pieces), v.text(self.message, color="warning"), title="Tic-tac-toe")


def minimax(t: Board, player: str, depth: int = 0) -> int:
    """Value of the position for the machine (O), looking 2 moves ahead at most: it sees its immediate wins
    and your threats, and the whole call tree can be read."""
    g = t.winner()
    if g == "O":
        return 10 - depth
    if g == "X":
        return depth - 10
    if g == "draw" or depth >= 2:
        return 0
    values = []
    for r, c in t.free():
        t.squares[r][c] = player
        values.append(minimax(t, "X" if player == "O" else "O", depth + 1))
        t.squares[r][c] = " "
    return max(values) if player == "O" else min(values)


def machine_move(t: Board) -> tuple[int, int]:
    # with equal values, the center and the corners first
    preference = [(1, 1), (0, 0), (0, 2), (2, 0), (2, 2), (0, 1), (1, 0), (1, 2), (2, 1)]
    best, value = None, -99
    for r, c in sorted(t.free(), key=preference.index):
        t.squares[r][c] = "O"
        v = minimax(t, "X", 1)
        t.squares[r][c] = " "
        if v > value:
            best, value = (r, c), v
    return best


def play():
    t = Board()
    while t.winner() is None:
        text = input("Your move (row,column): ")
        try:
            r, c = (int(x) for x in text.split(","))
        except ValueError:
            t.message = f"“{text}” is not row,column"
            continue
        if not (0 <= r < 3 and 0 <= c < 3) or t.squares[r][c] != " ":
            t.message = "That square is taken"
            continue
        t.squares[r][c] = "X"
        if t.winner() is None:
            t.message = "The machine is thinking…"
            r, c = machine_move(t)
            t.squares[r][c] = "O"
        t.message = "Your turn: click a square"
    g = t.winner()
    t.message = "A draw!" if g == "draw" else ("You won!" if g == "X" else "The machine wins")
    print(t.message)
    return g
