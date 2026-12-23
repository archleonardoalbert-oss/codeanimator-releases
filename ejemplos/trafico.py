# QUÉ MIRAR: un atasco que aparece de la nada (modelo de Nagel–Schreckenberg) en una
# rotonda circular, dibujado con __viz__. Cada coche es un grupo que GIRA alrededor del
# centro (rotar = su recorrido): por eso avanza suave por el arco. El color dice su
# velocidad (rojo parado → verde a tope), el semáforo corta el paso cada pocos segundos y
# las «ondas de frenazo» viajan hacia atrás aunque los coches vayan hacia delante.
#
# Función: circular     segundos = 40
# Prueba también:        segundos = 80   (con el azar de frenar, el atasco nace y se disuelve)

import random

CELDAS = 48                  # la rotonda tiene 48 tramos
VMAX = 4


class Coche:
    def __init__(self, ident, tramo):
        self.ident = ident
        self.recorrido = tramo   # tramos recorridos en total (crece siempre: el giro nunca «salta» de 359° a 0°)
        self.velocidad = 0

    @property
    def tramo(self):
        return self.recorrido % CELDAS


class Rotonda:
    def __init__(self, coches, semilla):
        self.azar = random.Random(semilla)
        self.segundo = 0
        self.coches = [Coche(i, t) for i, t in enumerate(sorted(self.azar.sample(range(CELDAS), coches)))]
        self.semaforo_verde = True

    # @un_paso
    def avanzar(self):
        self.segundo += 1
        if self.segundo % 7 == 0:
            self.semaforo_verde = not self.semaforo_verde
        ocupados = {c.tramo for c in self.coches}
        for c in self.coches:
            hueco = 1
            while (c.tramo + hueco) % CELDAS not in ocupados and hueco <= VMAX:
                hueco += 1
            distancia_semaforo = (CELDAS - c.tramo) % CELDAS or CELDAS
            limite = hueco - 1 if self.semaforo_verde else min(hueco - 1, distancia_semaforo - 1)
            c.velocidad = min(c.velocidad + 1, VMAX, limite)               # acelerar sin chocar
            if c.velocidad > 0 and self.azar.random() < 0.2:
                c.velocidad -= 1                                           # el despistado que frena
        for c in self.coches:
            c.recorrido += c.velocidad

    def __viz__(self, v):
        R, C = 130, 160
        colores = ["peligro", "aviso", "amarillo", "lima", "vida"]

        def coche(c):
            angulo = c.recorrido * 360 / CELDAS
            return v.grupo(
                v.rect(R - 9, -6, 18, 12, relleno=colores[c.velocidad], radio=3, brillo=3 if c.velocidad else 0),
                v.rect(R + 3, -4, 4, 8, relleno="#0b0614", opacidad=0.6),
                x=C, y=C, rotar=angulo, clave=f"c{c.ident}")

        marcas = [v.grupo(v.linea(R - 22, 0, R - 16, 0, color="linea", grosor=2), x=C, y=C, rotar=i * 360 / CELDAS, clave=f"m{i}")
                  for i in range(0, CELDAS, 2)]
        luz = "vida" if self.semaforo_verde else "peligro"
        velocidades = [sum(c.velocidad == k for c in self.coches) for k in range(VMAX + 1)]
        histograma = v.fila(*[v.columna(v.barra(n, max=max(1, len(self.coches)), color=colores[k], ancho=40, alto=8),
                                        v.texto(f"v={k}: {n}", color="tenue"), clave=f"h{k}")
                              for k, n in enumerate(velocidades)], hueco=6)
        return v.tarjeta(
            v.fila(v.texto(f"t = {self.segundo} s", grande=True),
                   v.campo("semaforo_verde", v.etiqueta("semáforo en verde" if self.semaforo_verde else "semáforo en rojo", luz))),
            v.campo("coches", v.lienzo(320, 320,
                v.circulo(C, C, R + 16, relleno="#1a1230", borde="linea", grosor=2),
                v.circulo(C, C, R - 16, relleno="#0b0614", borde="linea", grosor=2),
                v.grupo(*marcas, clave="marcas"),
                v.rect(C + R + 20, C - 18, 10, 24, relleno="#0b0614", borde="linea", radio=3),
                v.circulo(C + R + 25, C - 8, 4, relleno=luz, brillo=10, clave="luz"),
                v.grupo(*map(coche, self.coches), clave="coches"),
                v.rotulo(C, C - 4, f"{sum(c.velocidad for c in self.coches) / len(self.coches):.1f}", color="texto", tam=22, negrita=True),
                v.rotulo(C, C + 14, "velocidad media", color="tenue", tam=9))),
            histograma,
            titulo="Rotonda · ondas de atasco",
        )


def circular(segundos):
    rotonda = Rotonda(coches=18, semilla=3)
    for _ in range(segundos):
        rotonda.avanzar()
    return [c.velocidad for c in rotonda.coches]
