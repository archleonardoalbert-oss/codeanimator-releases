<p align="center"><img src="media/icono.png" width="96" alt="CodeAnimator"></p>

# CodeAnimator

**Mira cómo se ejecuta tu código de Python.** Elige una función, dale una entrada y CodeAnimator te enseña su ejecución real, paso a paso: las llamadas, tus datos, la línea que se ejecuta, las variables y la salida.

[![Un árbol binario que se construye paso a paso: a la izquierda el código, en el centro el árbol y a la derecha las llamadas](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/portada.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/portada.mp4)

No es una simulación: tu código se ejecuta de verdad, y CodeAnimator lo ejecuta una segunda vez sin observarlo para comprobar que lo que ves es lo que ocurre (**✓ verificado**).

**Te sirve para** entender un algoritmo, encontrar el paso exacto en que algo falla, comparar dos entradas o explicar código a otra persona.

> Los vídeos de esta página se reproducen solos. Pulsa cualquiera para verlo a tamaño completo, con pausa.

---

## Instalar

- **Visual Studio Code:** busca **CodeAnimator** en la vista de Extensiones, o ábrela en el [Marketplace](https://marketplace.visualstudio.com/items?itemName=leonardo-albert.codeanimator).
- **A mano (también en otros editores compatibles):** descarga el `.vsix` de la [última versión](../../releases/latest) y, en Extensiones, pulsa **···** → **Instalar desde VSIX…**

---

## Antes de empezar

1. **Python 3.12, 3.13 o 3.14.** Compruébalo con `python3 --version`. Si usas la extensión de Python, se toma el intérprete que tengas elegido; si no, `python3`.
2. **Abre la carpeta de tu proyecto** en VS Code (*Archivo → Abrir carpeta*), para que CodeAnimator encuentre tus archivos `.py`.

No hay que instalar ninguna biblioteca ni cambiar tu código.

Tu función se ejecuta en la carpeta de su archivo, así que `open("datos.txt")` encuentra lo que tengas al lado.

> ⚠️ **Tu función se ejecuta de verdad.** Si borra archivos, envía correos o escribe en una base de datos, lo hará también al animarla.

---

## 1. Tu primera animación

[![Pulsar el botón de animar, elegir la función, escribir sus argumentos y ver la animación](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/primera-animacion.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/primera-animacion.mp4)

1. Abre un archivo `.py` y pulsa **▶** arriba a la derecha del editor. También puedes usar la paleta (`Ctrl+Shift+P`, en Mac `Cmd+Shift+P`) y escribir **Code Animator: Animar**.
2. Elige la función.
3. Escribe sus argumentos **igual que en Python**: `[3, 1, 2]`, `"hola"`, `{"a": 1}`, `True`.
4. Pulsa **▶ Animar** o Enter.

¿No tienes nada a mano? Pega esto en un archivo nuevo, guárdalo y anímalo:

```python
# Función: ordenar     a = [5, 2, 8, 1, 9, 3]

def ordenar(a):
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a
```

**Truco:** la línea `# Función: …` guarda una llamada de ejemplo. El lanzador la ofrece como **📄 del archivo** y rellena los argumentos con un clic. Entre un argumento y otro deja varios espacios.

### Qué ves en el panel

| Zona | Qué enseña |
|---|---|
| **Código** | La línea que se ejecuta. Pasa el ratón por una variable para ver su valor. |
| **1 · Datos** | Tus listas, diccionarios y objetos, con el nombre de su variable. Se ilumina lo que se lee o se escribe. |
| **2 · Pila** | Las llamadas en espera. En grande, cada una con sus variables. |
| **3 · Locales** | Las variables de la llamada actual y sus cambios. |
| **4 · Llamadas** | Un nodo por cada llamada a una función. La actual brilla en cian; al terminar muestra lo que devolvió. |
| **5 · Salida** y **6 · Operaciones** | Lo que ha impreso el programa y el recuento de operaciones. |

Abajo están los controles, la línea de tiempo y una frase que explica el paso.

### Pon en grande lo que quieras mirar

[![Llevar la pila, las variables y las llamadas al centro, ampliarlas a pantalla completa, minimizar una pieza y cambiar de vista](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/escenario.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/escenario.mp4)

El **escenario** es la zona grande del centro. Empieza con Datos, pero puede ocuparla cualquier pieza:

- **Llevar al escenario:** pulsa su número (`1` a `6`) o el título de su tarjeta. Cambia de sitio con la que había, sin mover la animación.
- **Pantalla completa:** `F` amplía la pieza que tienes bajo el ratón. `Esc` vuelve.
- **Minimizar:** **—** la guarda en la barra de abajo. Un clic la reabre; un doble clic la lleva al escenario. Un punto naranja avisa de que ha cambiado.
- **Vistas:** **Enfoque** deja el código y el escenario, **Estudio** añade tres tarjetas y **Todo** las enseña todas.

Las piezas que aún no tienen nada que enseñar esperan en la barra y aparecen solas. En el menú **⋯** puedes desactivarlo. Los bordes se arrastran para cambiar tamaños, y todo se recuerda para la próxima vez.

La primera vez, una guía de 5 pasos te presenta el panel. Se repite desde **⋯**.

---

## 2. Muévete por la ejecución

[![Reproducir, avanzar y retroceder, arrastrar la línea de tiempo, saltar a una llamada y usar el modo simplificado](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/moverse.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/moverse.mp4)

| Tecla | Qué hace |
|---|---|
| `Espacio` | Detiene o reanuda |
| `→` `←` | Detiene la animación y va un paso adelante o atrás |
| `↑` `↓` | Más rápido o más lento |
| `Shift` + `→` | Salta por encima de la llamada, sin entrar en ella |
| `Shift` + `↑` | Sale de la llamada actual |
| `Inicio` `Fin` | Va al principio o al final |
| `1` a `7` | Lleva esa pieza al escenario |
| `F` · `Esc` | Pantalla completa · volver |
| `E` `S` `T` | Vista enfoque, estudio o todo |
| `C` | Oculta o muestra el código |
| `M` | Cambia entre línea a línea y simplificado |
| `N` | Abre el lanzador para animar otra cosa |
| `B` | Al comparar, alterna entre A y B |

También puedes arrastrar la línea de tiempo, elegir la velocidad (de ×0.25 a ×64) y **pulsar cualquier llamada** para saltar a ella. En **Llamadas** y **Datos**, la rueda acerca o aleja y arrastrando te desplazas.

### Línea a línea o simplificado

- **Línea a línea** pasa por cada línea, como un depurador.
- **Simplificado** solo se detiene donde pasa algo que se ve. Tiene tres niveles: **cambios en datos**, **solo `__viz__`** y **solo puntos de interés**.

Un **punto de interés** es una parada que eliges tú: pulsa el número de una línea en el panel, o escribe `# @parada` en tu código.

Para programas muy largos activa **⚡ solo paradas**: graba únicamente esas paradas, ocupa mucha menos memoria y no choca con el límite de pasos.

---

## 3. Dibuja tus datos como lo que son

[![Escribir # @ encima de una variable, elegir grafo y ver el diccionario dibujado como un grafo](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/estructuras.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/estructuras.mp4)

Un diccionario puede ser un grafo, y una lista, un montículo. Díselo con un comentario **encima de la variable**:

```python
# @grafo superponer: dist
amigos = {"Ana": ["Luis", "Eva"], "Luis": ["Ana"], "Eva": ["Ana"]}
```

No hace falta memorizar nada: escribe `# @` y VS Code sugiere las estructuras, primero las que encajan con tus datos.

| Comentario | Dibuja | Opciones |
|---|---|---|
| `# @grafo` | Nodos y aristas | `dirigido` `no_dirigido` · `ponderado` `sin_pesos` · `lista_adyacencia` `matriz_adyacencia` `lista_aristas` `dict_adyacencia` `objetos` · `desde_1` · `atributo=…` |
| `# @arbol` | Un árbol | `bst` · `array_padres` `anidado` `dict_hijos` `objetos` · `hijos=…` `valor=…` |
| `# @monticulo` | Un montículo, como árbol y como lista | `minimo` `maximo` · `desde_1` |
| `# @pila` | Una pila | `tope_al_inicio` |
| `# @cola` | Una cola | `frente_al_final` |
| `# @matriz` | Una rejilla | |
| `# @conjuntos_disjuntos` | Los grupos de un *union-find* | `atributo=…` |
| `# @nodo_actual` | Señala el nodo que se está visitando | |

- **`superponer: dist visitado`** pinta otras variables sobre los nodos. Vale para grafos, árboles, matrices y conjuntos disjuntos.
- **Para un parámetro**, pon el comentario encima del `def` y añade su nombre: `# @grafo adj`.
- **Si algo no encaja, te avisa** y dibuja el dato de la forma normal. Si se rompe una regla (un árbol de búsqueda desordenado, por ejemplo), lo marca en rojo.
- Los árboles hechos con objetos (`izq`/`der`, `left`/`right`, `hijos`…) **se reconocen solos**.
- Los nombres en inglés también valen: `@graph` `@tree` `@heap` `@stack` `@queue` `@grid` `@dsu`.

---

## 4. Programas que preguntan: `input()`

[![El programa pregunta un número, la animación espera, se escribe la respuesta y el programa continúa](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/entrada.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/entrada.mp4)

La animación empieza **mientras el programa corre**. Cuando llega a un `input()`, aparece una caja con la pregunta: escribe y pulsa Enter. `Ctrl+D` envía «fin de la entrada».

- **¿Siempre las mismas respuestas?** Escríbelas de antemano en el lanzador, en **⌨ Respuestas para input()**, una por línea.
- **¿Un bucle infinito?** Se puede mirar sin problema. Pulsa **■ Detener** cuando quieras; lo visto queda grabado.
- **● EN VIVO** indica que ves el presente. Si vuelves atrás, **● volver al directo** te devuelve.

---

## 5. Dibuja tus propias clases: `__viz__`

[![Insertar __viz__ en una clase desde la paleta, convertir la vida en una barra y ver la ficha cambiar](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/tus-clases.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/tus-clases.mp4)

1. Pon el cursor dentro de tu clase.
2. Abre la paleta (`Ctrl+Shift+P`) y elige **Code Animator: Insertar `__viz__` en esta clase**.
3. Quita el `#` de los atributos que quieras dibujar de otra manera, y guarda.
4. Anima. Mientras el panel esté abierto, cada vez que guardes se actualiza en el mismo paso.

O escríbelo tú:

```python
class Personaje:
    def __viz__(self, v):
        return v.tarjeta(
            v.texto(self.nombre, grande=True),
            v.campo("vida", v.barra(self.vida, max=100, color="vida")),
        )
```

Hay piezas listas (tarjetas, filas, barras, medidores, iconos), un lienzo con coordenadas libres y SVG. Lo que se mueve o cambia de color lo hace con suavidad de un paso al siguiente.

### Galería: hasta dónde puedes llegar

Todo lo que ves aquí son clases normales de Python con un método `__viz__`. Cada ejemplo es un solo archivo, sin bibliotecas: descárgalo, ábrelo y pulsa **▶**.

#### Torres de Hanói · [código](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/hanoi.py)

[![Las torres de Hanói resolviéndose: los discos de colores viajan de una torre a otra](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/hanoi.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/hanoi.mp4)

La recursión más famosa, con cada disco viajando por el aire. El truco está en la **clave**: al decir `clave=f"disco{n}"`, CodeAnimator sabe que es el mismo disco y lo mueve en vez de borrarlo y volverlo a dibujar.

```python
def disco(n, torre, y):
    ancho = 34 + n * 20
    return v.rect(90 + torre * 150 - ancho / 2, y, ancho, 20,
                  radio=10, brillo=5, relleno=COLORES[n - 1], clave=f"disco{n}")
```

#### Quicksort · [código](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/barras.py)

[![Quicksort con barras de colores: el pivote en rosa, lo que se compara en ámbar y lo ya colocado en verde](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/barras.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/barras.mp4)

El pivote en rosa, lo que se compara en ámbar y lo que ya está en su sitio en verde. Lo que queda fuera del tramo actual se atenúa: así se ve la idea de «divide y vencerás».

#### Sistema solar · [código](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/solar.py)

[![El Sol, cuatro planetas y un cometa que acelera al acercarse, con sus estelas](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/solar.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/solar.mp4)

Gravedad de Newton calculada de verdad. Fíjate en el cometa: acelera al pasar junto al Sol y su cola siempre apunta hacia fuera.

#### Atasco en una rotonda · [código](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/trafico.py)

[![Coches de colores en una rotonda donde se forma un atasco que viaja hacia atrás](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/trafico.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/trafico.mp4)

Los coches avanzan, pero el atasco viaja hacia atrás. El color indica la velocidad: del rojo, parado, al verde.

#### Incendio forestal · [código](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/incendio.py)

[![Un bosque que se quema empujado por el viento, con lluvia y una gráfica en directo](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/incendio.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/incendio.mp4)

Cada parcela decide según sus vecinas. El viento empuja el fuego, la lluvia lo apaga y una gráfica cuenta los árboles que quedan.

#### Conejos y zorros · [código](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/ecosistema.py)

[![Un ecosistema de conejos y zorros que evoluciona día a día](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/ecosistema.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/ecosistema.mp4)

Presas, depredadores y hierba que vuelve a crecer. Las subidas y bajadas de población aparecen solas.

#### Tres en raya, jugado con el ratón · [código](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/tres_en_raya.py)

[![Una partida de tres en raya contra el programa, pulsando las casillas del dibujo](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/jugar.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/jugar.mp4)

Con **`v.boton`**, un clic en tu dibujo responde al `input()` del programa. Sirve para tableros, menús o mapas.

### Tres ideas para que el tuyo quede así de bien

1. **Da una `clave` a todo lo que se mueve.** Es lo que convierte un salto en un movimiento suave.
2. **Pon `# @un_paso`** encima de la función que avanza un día, un turno o un intercambio: todo se moverá a la vez.
3. **Reproduce en simplificado con el nivel «solo `__viz__`»:** la animación solo se detiene cuando cambia tu dibujo.

**Para profundizar**, en la paleta:

- **Code Animator: Abrir guía de `__viz__`**: todas las piezas, colores, 9 ejemplos y errores habituales.
- **Code Animator: Añadir tipos de `__viz__` al proyecto**: autocompletado al escribir `v.`
- **Code Animator: Copiar guía de `__viz__` para IA**: la guía y tu clase, listas para pegar en un asistente.

---

## 6. Compara dos entradas

[![Comparar dos listas distintas y saltar al paso exacto en que el programa se comporta de otra forma](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/comparar.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/comparar.mp4)

¿Con una entrada funciona y con otra no? Abre **⋯**, elige **⚖ Comparar con otra entrada**, escribe la segunda entrada y Enter.

- Una franja resume en una frase **dónde se separan** las dos ejecuciones. **Ir allí →** te lleva a ese paso.
- `B`, o los botones **A** y **B**, cambian de una a otra en el momento equivalente.
- La pieza **7 · Comparación** muestra las variables de las dos, lado a lado.
- **✕ salir** vuelve a la animación original.

---

## 7. Operaciones y complejidad

[![Ver las operaciones contadas y estimar la complejidad de un algoritmo con una gráfica](https://raw.githubusercontent.com/archleonardoalbert-oss/codeanimator-releases/main/media/0.2.0/complejidad.webp)](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/media/0.2.0/complejidad.mp4)

**Σ ops** cuenta comparaciones, asignaciones, lecturas, escrituras y llamadas, incluido el trabajo interno de funciones como `sorted` o `heapq`. Cada cifra es exacta o lleva su aviso: **≈ referencia** si es aproximada, **⚠ sin contar** si no se puede medir.

Para **estimar la complejidad**:

1. Pulsa **✎ Cambiar** y después **📈**.
2. Di qué es `n` escribiendo la entrada con él. Para una lista de `n` elementos basta un clic en **al azar**, **ordenados** o **al revés**. También puedes escribir la tuya: `[0] * n`, `"a" * n`, `[[1] * n for _ in range(n)]`…
3. Pulsa **📈 Estimar complejidad**.

La función se ejecuta con `n = 4, 8, 16…` (hasta 1024, o lo que quepa en 45 segundos) y el panel busca la curva que encaja: `O(1)`, `O(log n)`, `O(√n)`, `O(n)`, `O(n log n)`, `O(n²)`, `O(n³)`, `O(2ⁿ)`, `O(n!)`… o el exponente que salga de los datos, como `O(n¹·⁶)`.

- **Si no está claro, te lo dice.** Verás «quizá» y cuánto se desvía lo medido, en vez de una respuesta inventada.
- **Es una estimación para la entrada que escribas:** si buscas el peor caso, escribe el peor caso. Insertar en un árbol binario, por ejemplo, da `O(n log n)` al azar y `O(n²)` con la lista ordenada.
- **No la usa con funciones que escriben archivos o usan la red:** habría que ejecutarlas muchas veces.

---

## 8. Si tu código falla

- **Una excepción** no detiene la animación antes de tiempo: llega hasta el fallo, marca la línea en rojo y puedes retroceder para ver qué lo provocó.
- **Un error de sintaxis en otra función** no impide animar las demás. El lanzador te dice en qué línea está.
- **Si falla el código suelto del archivo** al cargarlo, se avisa y se sigue con el resto.

## 9. Guardar y compartir

- **⋯ → ⤓ Exportar** guarda la animación como **un único archivo HTML** que se abre en cualquier navegador, sin VS Code. Sirve para apuntes, clases o para enviarla a alguien.
- Las animaciones verificadas se guardan: la segunda vez se abren al instante (**⟲ desde caché**). **↻ volver a grabar** la repite.
- Los **generadores** y las funciones **`async`** también se animan: verás cuándo ceden un valor, se pausan y se reanudan.

---

# Referencia

## Qué significan las insignias

Los errores y los avisos se ven arriba. Lo que está bien (**✓ verificado**, **⟲ desde caché**, **Σ ops**) está en el menú **⋯**.

| Insignia | Significado |
|---|---|
| **✓ verificado** | La segunda ejecución, sin observar, dio el mismo resultado, la misma salida y las mismas llamadas. |
| **⚠ otro camino** | Mismo resultado, pero las llamadas fueron distintas: ves una de las ejecuciones posibles. |
| **⚠ no determinista** | El resultado cambia de una ejecución a otra (la hora, datos externos, azar…). |
| **⚠ no verificable** | El código escribe archivos, usa la red o lanza programas, y no se repite para no duplicar esos efectos. |
| **⚠ sin verificar** | La segunda ejecución no terminó a tiempo. |
| **✂ cortada** | Se alcanzó un límite o la detuviste tú. |
| **⚠ avisos** | Algo se omitió o no encajó. Pasa el ratón por encima para leerlo. |
| **✖ Error** | Terminó con una excepción; la animación llega hasta ella. |

## Todos los comentarios

| Comentario | Dónde se pone | Qué hace |
|---|---|---|
| `# @grafo`, `# @arbol`… | Encima de la variable o del `def` | Dibuja el dato como esa estructura (apartado 3) |
| `# Función: buscar     a = [1, 3]     x = 3` | En cualquier línea | Llamada de ejemplo para el lanzador |
| `# @parada` | En su propia línea (marca la siguiente) o al final de una línea | Punto de interés del modo simplificado |
| `# @un_paso` | Encima de un `def` | La función entera cuenta como un paso |
| `# @viz label: {lo}–{hi}` | Encima de un `def` | Etiqueta de cada llamada, con los valores de sus parámetros |

## Ajustes

En *Archivo → Preferencias → Configuración*, busca **Code Animator**.

| Ajuste | Por defecto | Para qué |
|---|---|---|
| `codeAnimator.pythonPath` | vacío | Usar un Python concreto |
| `codeAnimator.enVivo` | `true` | Animar mientras el programa corre. Si lo desactivas, primero se graba todo |
| `codeAnimator.maxPasosVivo` | `50000` | Pasos máximos en vivo |
| `codeAnimator.anticipacion` | `20000` | Cuántos pasos puede adelantarse el programa a lo que ves |
| `codeAnimator.maxPasos` | `20000` | Pasos máximos al grabar sin el modo en vivo |
| `codeAnimator.tiempoLimite` | `10` | Segundos máximos al grabar sin el modo en vivo |
| `codeAnimator.maxElementos` | `60` | Elementos que se dibujan por lista o diccionario |
| `codeAnimator.plegarDesde` | `300` | Llamadas a partir de las que se pliegan las ramas terminadas |
| `codeAnimator.recargarAlGuardar` | `true` | Volver a animar al guardar, en el mismo paso |

## Solución de problemas

| Qué pasa | Qué hacer |
|---|---|
| No aparece el botón **▶** | Comprueba que el archivo termina en `.py` y que abajo a la derecha pone *Python*. |
| «CodeAnimator necesita Python 3.12 o superior» | Pulsa **Elegir intérprete**, o escribe la ruta en `codeAnimator.pythonPath`. |
| `ModuleNotFoundError` con una biblioteca que tienes | Se está usando otro Python. Elige el entorno donde la instalaste. |
| Mi archivo no sale en el lanzador | Abre la carpeta que lo contiene. Los entornos virtuales y `node_modules` se omiten. |
| Un argumento sale en rojo | Escríbelo como en Python: los textos entre comillas, las listas entre corchetes. |
| **✂ cortada: tope de pasos** | Prueba una entrada más pequeña, activa **⚡ solo paradas** o sube `codeAnimator.maxPasosVivo`. |
| Va lento o usa mucha memoria | Usa el modo simplificado con **⚡ solo paradas**. Con 50 000 pasos, el panel ronda los 700 MB. |
| Se ve pequeño | Pulsa **⛶** y oculta la barra lateral con `Ctrl+B`. |

## Límites que conviene conocer

- Está pensada para **animar funciones concretas**, no aplicaciones enteras.
- La interfaz está en español.
- Está desarrollada y probada en Linux. En Windows y macOS no se ha probado todavía en un equipo real.

## Ayuda y sugerencias

¿Algo falla o echas algo en falta? [Cuéntalo aquí](https://github.com/archleonardoalbert-oss/codeanimator-releases/issues), a ser posible con la función y los argumentos que usaste.

Licencia MIT.
