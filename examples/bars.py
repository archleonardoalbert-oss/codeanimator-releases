# Function: sort_values     values = [52, 18, 87, 34, 71, 9, 63, 95, 27, 45, 78, 14]


class Bars:
    def __init__(self, values):
        self.values = list(enumerate(values))   # (identity, value): each bar keeps its own when it moves
        self.span = (0, len(values) - 1)
        self.pivot = None
        self.looking = None
        self.done = set()

    # @one_step
    def swap(self, i, j):
        self.values[i], self.values[j] = self.values[j], self.values[i]

    def __viz__(self, v):
        height = 210
        bars = []
        for pos, (who, value) in enumerate(self.values):
            inside = self.span[0] <= pos <= self.span[1]
            color = ("life" if pos in self.done else "pink" if who == self.pivot
                     else "amber" if pos == self.looking else v.mix("#3ef0ff", "#a77bff", value / 100))
            h = v.scale(value, (0, 100), (8, height - 24))
            bars.append(v.group(
                v.rect(0, height - h, 30, h, fill=color, radius=6, glow=7 if who == self.pivot else 0),
                v.label(15, height - h - 7, value, size=11, color="text"),
                x=8 + pos * 38, opacity=1 if inside or pos in self.done else 0.3, key=who))
        a, b = self.span
        frame = v.rect(4 + a * 38, height + 8, max(0, b - a) * 38 + 38, 5, fill="cyan", radius=2, key="span")
        legend = v.row(v.badge("pivot", "pink"), v.badge("comparing", "amber"), v.badge("in place", "life"))
        return v.card(v.canvas(14 + 38 * len(self.values), height + 18, *bars, frame), legend, title="Quicksort")


# @viz label: {a}–{b}
def quicksort(bars, a, b):
    if a > b:
        return
    bars.span = (a, b)
    bars.pivot, value = bars.values[b]
    border = a
    for i in range(a, b):
        bars.looking = i
        if bars.values[i][1] < value:
            bars.swap(i, border)
            border += 1
    bars.looking = None
    bars.swap(b, border)
    bars.done.add(border)
    quicksort(bars, a, border - 1)
    quicksort(bars, border + 1, b)


def sort_values(values):
    bars = Bars(values)
    quicksort(bars, 0, len(values) - 1)
    bars.span, bars.pivot = (0, len(values) - 1), None
    return [value for _, value in bars.values]
