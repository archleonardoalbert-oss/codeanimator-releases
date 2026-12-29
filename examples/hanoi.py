# Function: solve     disks = 4

COLORS = ["#ff3ea5", "#ff9a3c", "#ffd166", "#5cff9d", "#3ef0ff", "#a77bff"]


class Hanoi:
    def __init__(self, disks):
        self.towers = [list(range(disks, 0, -1)), [], []]
        self.in_air = None          # (disk, tower): the one travelling through the air
        self.moves = 0

    # @one_step
    def lift(self, tower):
        self.in_air = (self.towers[tower].pop(), tower)

    # @one_step
    def carry(self, tower):
        self.in_air = (self.in_air[0], tower)

    # @one_step
    def drop(self):
        disk, tower = self.in_air
        self.towers[tower].append(disk)
        self.in_air = None
        self.moves += 1

    def __viz__(self, v):
        def disk(n, tower, y):
            width = 34 + n * 20
            color = COLORS[(n - 1) % len(COLORS)]
            return v.rect(90 + tower * 150 - width / 2, y, width, 20, radius=10, glow=5, key=f"disk{n}",
                          fill=v.gradient(color, v.mix(color, "#12091a", 0.45), angle=90))

        posts = [v.rect(87 + t * 150, 70, 6, 140, fill="#3a2564", radius=3, key=f"post{t}") for t in range(3)]
        pieces = [disk(n, t, 190 - 22 * i) for t, tower in enumerate(self.towers) for i, n in enumerate(tower)]
        if self.in_air:
            pieces.append(disk(*self.in_air, 28))
        base = v.rect(10, 212, 460, 8, fill=v.gradient("magic", "pink"), radius=4)
        return v.card(
            v.canvas(480, 230, *posts, base, v.group(*pieces, key="disks")),
            v.row(v.text("Moves", color="dim"), v.text(self.moves, big=True, color="cyan")),
            title="Towers of Hanoi")


# @viz label: {n}: {a}→{b}
def move(game, n, a, b, free):
    if n == 0:
        return
    move(game, n - 1, a, free, b)
    game.lift(a)
    game.carry(b)
    game.drop()
    move(game, n - 1, free, b, a)


def solve(disks):
    game = Hanoi(disks)
    move(game, disks, 0, 2, 1)
    return game.moves
