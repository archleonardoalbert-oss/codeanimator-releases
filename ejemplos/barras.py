# Función: ordenar     valores = [52, 18, 87, 34, 71, 9, 63, 95, 27, 45, 78, 14]


class Barras:
    def __init__(self, valores):
        self.valores = list(enumerate(valores))   # (identidad, valor): cada barra conserva la suya al moverse
        self.tramo = (0, len(valores) - 1)
        self.pivote = None
        self.mirando = None
        self.listas = set()

    # @un_paso
    def cambiar(self, i, j):
        self.valores[i], self.valores[j] = self.valores[j], self.valores[i]

    def __viz__(self, v):
        alto = 210
        barras = []
        for pos, (quien, valor) in enumerate(self.valores):
            dentro = self.tramo[0] <= pos <= self.tramo[1]
            color = ("vida" if pos in self.listas else "rosa" if quien == self.pivote
                     else "ambar" if pos == self.mirando else v.mezcla("#3ef0ff", "#a77bff", valor / 100))
            h = v.escala(valor, (0, 100), (8, alto - 24))
            barras.append(v.grupo(
                v.rect(0, alto - h, 30, h, relleno=color, radio=6, brillo=7 if quien == self.pivote else 0),
                v.rotulo(15, alto - h - 7, valor, tam=11, color="texto"),
                x=8 + pos * 38, opacidad=1 if dentro or pos in self.listas else 0.3, clave=quien))
        a, b = self.tramo
        marco = v.rect(4 + a * 38, alto + 8, max(0, b - a) * 38 + 38, 5, relleno="cian", radio=2, clave="tramo")
        leyenda = v.fila(v.etiqueta("pivote", "rosa"), v.etiqueta("comparando", "ambar"), v.etiqueta("en su sitio", "vida"))
        return v.tarjeta(v.lienzo(14 + 38 * len(self.valores), alto + 18, *barras, marco), leyenda, titulo="Quicksort")


# @viz label: {a}–{b}
def quicksort(barras, a, b):
    if a > b:
        return
    barras.tramo = (a, b)
    barras.pivote, valor = barras.valores[b]
    frontera = a
    for i in range(a, b):
        barras.mirando = i
        if barras.valores[i][1] < valor:
            barras.cambiar(i, frontera)
            frontera += 1
    barras.mirando = None
    barras.cambiar(b, frontera)
    barras.listas.add(frontera)
    quicksort(barras, a, frontera - 1)
    quicksort(barras, frontera + 1, b)


def ordenar(valores):
    barras = Barras(valores)
    quicksort(barras, 0, len(valores) - 1)
    barras.tramo, barras.pivote = (0, len(valores) - 1), None
    return [valor for _, valor in barras.valores]
