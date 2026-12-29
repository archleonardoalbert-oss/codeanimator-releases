<p align="center"><img src="media/icono.png" width="96" alt="CodeAnimator"></p>

# CodeAnimator

*[Read it in English](https://github.com/archleonardoalbert-oss/codeanimator-releases#readme)*

CodeAnimator ejecuta una función de Python y te deja verla por dentro: por qué línea va, cuánto vale cada variable, qué llamadas siguen abiertas y cómo están tus datos. Se maneja como un vídeo. Puedes pararlo, volver atrás y quedarte en el momento que te interese.

[![Un árbol binario que se va construyendo: a la izquierda el código, en el centro el árbol y a la derecha las variables, la pila y las llamadas](media/0.5.0/portada.webp)](media/0.5.0/portada.mp4)

La hice para estudiar algoritmos y para encontrar errores sin llenar el código de `print`. Se parece a un depurador, pero aquí se puede ir hacia atrás y los datos se dibujan: un árbol se ve como un árbol, y no como una lista de atributos que hay que ir abriendo uno a uno.

Cada apartado de esta página cuenta qué hace una parte de la extensión, la enseña en un vídeo con un caso real y explica por qué funciona así. Si tiene inconvenientes, también están. Con los dos primeros ya puedes trabajar; el resto está para cuando te haga falta.

**Empezar:** [Antes de empezar](#antes-de-empezar) · [Animar desde el editor](#animar-desde-el-editor) · [Elegir los valores](#elegir-los-valores) · [Programas enteros](#programas-enteros)

**Leer la animación:** [El panel](#el-panel) · [Moverse por los pasos](#moverse-por-los-pasos) · [Modo simplificado](#modo-simplificado) · [Grafos, colas y otras estructuras](#grafos-colas-y-otras-estructuras) · [Dibujar tus propias clases](#dibujar-tus-propias-clases)

**Buscar problemas:** [Cuando el programa falla](#cuando-el-programa-falla) · [Comparar dos entradas](#comparar-dos-entradas) · [Medir la complejidad](#medir-la-complejidad)

**Casos especiales:** [Programas que usan input](#programas-que-usan-input) · [Generadores y async](#generadores-y-async) · [Exportar a HTML](#exportar-a-html) · [Verificar lo que ves](#verificar-lo-que-ves)

**Consulta:** [Teclas](#teclas) · [Comentarios](#comentarios) · [Avisos](#avisos) · [Ajustes](#ajustes) · [Problemas frecuentes](#problemas-frecuentes) · [Lo que no hace](#lo-que-no-hace)

## Instalar

- **Visual Studio Code:** busca **CodeAnimator** en la vista de Extensiones, o ábrela en el [Marketplace](https://marketplace.visualstudio.com/items?itemName=leonardo-albert.codeanimator).
- **A mano (también en otros editores compatibles):** descarga el `.vsix` de la [última versión](../../releases/latest) y, en Extensiones, pulsa **···** → **Instalar desde VSIX…**

## Antes de empezar

Necesitas Python 3.12, 3.13 o 3.14. La extensión se apoya en una forma de observar programas que Python incorporó en la 3.12, así que con versiones anteriores no funciona. Usa el intérprete que tengas elegido en la extensión de Python y, si no la tienes, `python3`. No instala bibliotecas ni modifica tus archivos.

Abre en VS Code la carpeta de tu proyecto (*Archivo → Abrir carpeta*), para que encuentre también los módulos que importas.

Ten presente que **tu función se ejecuta de verdad**. Si borra archivos, manda correos o escribe en una base de datos, también lo hará al animarla.

Si no tienes nada a mano, guarda esto en un archivo `.py` y pulsa el botón que saldrá encima de `ordenar`:

```python
# Función: ordenar     a = [5, 2, 8, 1, 9, 3]

def ordenar(a):
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a
```

El panel, los mensajes y esta documentación salen en español si tu VS Code está en español, y en inglés con cualquier otro idioma. No hay nada que configurar. **Code Animator: Abrir la documentación** enseña esta página dentro de VS Code.

## Animar desde el editor

Encima de cada función y de cada método hay un botón con la llamada que va a hacer, por ejemplo **▶ Animar buscar([3, 8, 12], 8)**. Al pulsarlo se abre la animación. El de al lado, **Con otros valores…**, sirve para elegirlos tú.

En el vídeo hay una búsqueda binaria recién escrita. La pruebo con un número que está en la lista y después con uno que no está.

[![Una búsqueda binaria animada desde el botón del editor, primero con un número que está en la lista y después con otro que no](media/0.5.0/desde-el-editor.jpg)](media/0.5.0/desde-el-editor.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Lo normal es querer animar la función que estás escribiendo, y varias veces seguidas. Por eso el botón está en el propio código, dice lo que va a ejecutar antes de que lo pulses y recuerda los últimos valores que usaste. Si nunca has animado esa función, toma los que haya apuntados en el archivo con un comentario `# Función:` como el de arriba; si no hay ninguno, propone unos que encajen con lo que la función hace con cada parámetro.

Si dejas la animación abierta y guardas cambios en el archivo, se rehace sola y se queda en el paso donde estaba.

**Inconvenientes.** Los valores propuestos no siempre sirven. Una función que espera algo muy concreto, como un tablero con cierta forma, puede fallar con ellos, y entonces tienes que escribirlos tú. Además, en un archivo con muchas funciones cortas tanto botón puede molestar: con el ajuste `codeAnimator.codeButtons` salen solo en la función donde está el cursor, o no salen.

## Elegir los valores

El lanzador es la ventana donde decides qué se ejecuta y con qué. Se abre con **Con otros valores…**, con el **▶** de arriba a la derecha del editor, con la tecla `N` desde una animación o con **Code Animator: Animar** en la paleta (`Ctrl+Shift+P`, en Mac `Cmd+Shift+P`). A la izquierda están las funciones, en el centro los parámetros y a la derecha el código exacto que se va a ejecutar. Los valores se escriben como en Python: `[3, 1, 2]`, `"hola"`, `{"a": 1}`, `Nodo(5)`. El buscador de arriba encuentra funciones, métodos y archivos de toda la carpeta.

Con números y listas no tiene mucho misterio. Donde más se agradece es con los objetos. Aquí quiero probar `insertar` sobre un árbol que ya tenga cinco nodos, sin escribir un programa aparte para montarlo:

[![Preparar un árbol con cinco valores desde el lanzador, guardar esos valores con un nombre y animar la inserción de uno más](media/0.5.0/valores.jpg)](media/0.5.0/valores.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Normalmente, para probar una función así hay que escribir unas líneas que construyan el árbol, y borrarlas al terminar. De eso se encarga el menú de cada parámetro. Te deja escribir una expresión, llenar el objeto con una función tuya dándole los valores uno a uno, crear uno nuevo rellenando sus campos, usar lo que devuelve otra función o escribir varias líneas de Python. Todo vale también con funciones y clases de otro archivo de la carpeta, sin escribir el `import`.

Lo que ves a la derecha es todo lo que se ejecuta. La línea en rosa es la que se anima y las demás solo preparan los objetos, que aparecen dibujados debajo.

Junto a cada parámetro pone qué se espera de él, aunque no lo hayas anotado: si la función usa `raiz.clave`, busca cuál de tus clases tiene `clave`. Pasa el ratón por encima y verás de qué línea lo saca. Cuando algo no encaja lo dice antes de animar, con una frase como «insertar usa .clave y este Nodo tiene .val».

Tus últimas llamadas quedan abajo para repetirlas, y con **Guardar estos valores** puedes ponerles un nombre.

**Inconvenientes.** Para dibujarte los objetos hay que crearlos, así que tu código se ejecuta un poco mientras escribes. Si para eso tuviera que escribir un archivo o usar la red, no lo hace hasta que pulses **Animar**, y te avisa.

## Programas enteros

También puedes animar un archivo completo, de arriba abajo, como si lo lanzaras en la terminal. Está en el lanzador, en **Todo el archivo**, y en el botón que sale encima de `if __name__ == "__main__":`. En **argumentos** va lo que escribirías detrás del nombre del archivo.

Este programa lee unas notas de la línea de órdenes, les pone una letra y calcula la media:

[![Animar un programa entero con cuatro notas como argumentos y ver su salida y sus llamadas](media/0.5.0/programa.jpg)](media/0.5.0/programa.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Muchos ejercicios no son una función suelta: leen `sys.argv`, preparan cosas y llaman a tres o cuatro funciones. Aquí corren tal cual, sin adaptarlos. El programa se ejecuta en la carpeta de su archivo, de modo que `open("datos.txt")` encuentra lo que tengas al lado.

Con los métodos pasa algo parecido. Salen en el lanzador debajo de su clase; primero eliges el objeto y luego lo que recibe el método.

**Inconvenientes.** Está pensado para programas pequeños. Una aplicación con interfaz gráfica o un servidor dan demasiados pasos para que verlos sirva de algo.

## El panel

La animación tiene el código a la izquierda, una pieza en grande en el centro y otras más pequeñas a la derecha. Abajo están los controles y una frase con lo que hace el paso actual. Hay seis piezas, cada una con su número:

1. **Datos**, con tus listas, diccionarios y objetos. Se ilumina lo que se lee y lo que se escribe.
2. **Pila**, con las llamadas que siguen abiertas. En grande, cada una enseña sus variables.
3. **Locales**, con las variables de la llamada actual y lo que acaba de cambiar.
4. **Llamadas**, un árbol con todas las que ha habido y lo que devolvió cada una.
5. **Salida**, lo que ha impreso el programa.
6. **Operaciones**, el recuento de comparaciones, asignaciones, lecturas y demás.

En el vídeo paro una inserción a medias y la miro desde varias:

[![Llevar la pila, las variables y las llamadas al centro, ampliar una pieza, minimizar otra y cambiar de vista](media/0.5.0/panel.jpg)](media/0.5.0/panel.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

No siempre interesa lo mismo. Con una recursión quieres ver las llamadas, y con una ordenación, la lista. Tenerlo todo a la vista deja cada cosa demasiado pequeña, así que hay una sola zona grande y tú decides quién la ocupa: pulsa el número de la pieza o su título y se cambia por la que estaba. La animación no se mueve del paso.

`F` pone a pantalla completa la pieza que tienes bajo el ratón y `Esc` la devuelve a su sitio. Con **—** se guarda en la barra de abajo, donde esperan también las que todavía no tienen nada que enseñar; un punto naranja avisa de que una ha cambiado, un clic la abre y un doble clic la lleva al centro. Arriba a la derecha hay tres vistas: **Enfoque** deja el código y el centro, **Estudio** añade tres piezas y **Todo** las pone todas. Puedes arrastrar los bordes. Tu disposición se recuerda.

Al pasar el ratón por una variable del código se ve su valor en ese paso. En Datos y en Llamadas, la rueda acerca o aleja, y arrastrando te desplazas. En el menú **⋯** puedes pedir que se vean también las piezas vacías, que no se atenúe lo que no cambia o que se oculte el código. La primera vez que abres el panel sale una guía de cinco pasos, y desde ese mismo menú se repite.

**Inconvenientes.** En una pantalla pequeña va justo. Ayuda ocultar la barra lateral de VS Code con `Ctrl+B` o usar **⋯ → Maximizar en VS Code**.

## Moverse por los pasos

Un paso es una línea ejecutada, el comienzo de una llamada o su final. Puedes reproducirlos seguidos o ir uno a uno en los dos sentidos.

En el vídeo recorro una ordenación por mezcla, que se llama a sí misma y es fácil perderse en ella:

[![Reproducir, retroceder, arrastrar la línea de tiempo, saltar a una llamada, pasar por encima de otra y cambiar la velocidad](media/0.5.0/moverse.jpg)](media/0.5.0/moverse.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Con un depurador, si te pasas de largo hay que empezar otra vez. Aquí cada paso queda grabado, así que volver atrás cuesta lo mismo que avanzar, y por eso puedes arrastrar la línea de tiempo o pulsar cualquier llamada del árbol para ir al momento en que empezó.

Las teclas son las que uno probaría primero: `Espacio` para seguir o parar, `←` y `→` para ir paso a paso, `↑` y `↓` para la velocidad, que va de ×0.25 a ×64. Con `Shift+→` pasas por encima de una llamada sin entrar en ella, y con `Shift+↑` sales de la actual. La lista completa está en [Teclas](#teclas).

**Inconvenientes.** Los pasos ocupan memoria. En vivo se guardan 50 000 como máximo (se cambia en los ajustes), y con tantos el panel ronda los 700 MB. Antes de llegar ahí conviene probar el modo simplificado.

## Modo simplificado

En este modo la animación no se detiene en cada línea, solo donde cambia algo que merece la pena ver. Se activa encima del código o con la tecla `M`.

Este programa busca la salida de un laberinto. Tiene cinco filas y cinco columnas, y ya pasa de 350 pasos:

[![Un laberinto recorrido primero línea a línea, después en modo simplificado y al final deteniéndose solo en una línea elegida](media/0.5.0/simplificado.jpg)](media/0.5.0/simplificado.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Cuando ya sabes lo que hace un `for`, verlo dar vueltas aburre y tapa lo importante. Hay tres niveles para elegir en qué se detiene: los cambios en los datos, los cambios en lo que dibujan tus clases con `__viz__`, o solo los puntos de interés. Un punto de interés es una línea que marcas tú, pulsando su número en el panel o escribiendo `# @parada` en el código.

El interruptor **⚡ solo paradas** va más lejos y ni siquiera graba el resto. Es lo que hay que usar con programas largos: gasta mucha menos memoria y permite llegar bastante más lejos antes del límite.

**Inconvenientes.** Con **⚡** activado, lo que no se grabó no se puede ver después. Si vuelves a línea a línea, el programa se ejecuta otra vez.

## Grafos, colas y otras estructuras

En Python un grafo suele ser un diccionario, y un montículo, una lista. CodeAnimator los dibuja como diccionario y como lista hasta que le digas lo que son, con un comentario encima de la variable:

```python
# @grafo superponer: dist
amigos = {"Ana": ["Luis", "Eva"], "Luis": ["Ana"], "Eva": ["Ana"]}
```

Este programa calcula a cuántas personas está Ana de cada una de las demás. Primero lo animo tal cual y después con el comentario:

[![El mismo recorrido visto como diccionario y, tras escribir un comentario, como un grafo con la distancia sobre cada persona](media/0.5.0/estructuras.jpg)](media/0.5.0/estructuras.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

El programa no cambia, porque para Python es un comentario más. `superponer` pinta sobre los nodos lo que guardan otras variables, que en un recorrido suele ser justo lo que quieres seguir (distancias, visitados).

**Cómo se escribe.** No hay que aprenderse nada:

1. Escribe `# @` encima de la variable. Sale la lista de estructuras, cada una con el tipo de dato que espera (`@matriz list[list] | list[str]`). Las que encajan con tu código van delante.
2. Al recorrer la lista, al lado se ve qué dibuja la fila elegida y por qué encaja: con tus datos si ya has animado esa función, o con un ejemplo si todavía no.
3. Al elegir una, la lista sigue con sus opciones y el dibujo cambia con cada una. **✓ Listo** termina.

Aquí busco los caminos más cortos entre varios sitios. Las calles son un diccionario y los pendientes, un montículo:

[![Escribir un comentario con ayuda de la lista, ver al lado el grafo con las calles del programa, corregir una opción mal escrita y abrir el catálogo de estructuras](media/0.5.0/comentarios.jpg)](media/0.5.0/comentarios.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Si escribes mal una opción, se subraya y la bombilla la corrige: `dirijido` pasa a `dirigido`. Para volver a ver el dibujo de un comentario ya escrito, pasa el ratón por encima.

**El catálogo.** El comando **Code Animator: Ver todo lo que se puede dibujar** (también en el menú **⋯**) abre una página con todas las estructuras en movimiento. Ahí puedes probar sus opciones y escribir el comentario en tu archivo con un botón.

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

`superponer:` funciona en grafos, árboles, matrices y conjuntos disjuntos, con una variable o con varias (`superponer: dist visitado`). Para un parámetro, el comentario va encima del `def` con su nombre: `# @grafo adj`. Todos los nombres existen también en inglés (`@graph`, `@tree`…), y los dos valen en cualquier archivo.

Los árboles hechos con objetos se reconocen sin comentario si los hijos se llaman `izq` y `der`, `left` y `right`, `hijos` u otros nombres habituales.

Si el dato no encaja con lo que dice el comentario, sale un aviso y se dibuja de la forma normal. Y si se rompe una regla, como un árbol de búsqueda que se desordena, la señala en rojo.

## Dibujar tus propias clases

Un objeto tuyo se ve como una ficha con sus atributos. Si le añades un método `__viz__`, se ve como tú quieras: una barra de vida, un tablero, un mapa.

En el vídeo parto de un personaje de juego y dejo que la extensión escriba el primer `__viz__`:

[![Un personaje dibujado como una tabla de atributos que, tras insertar un método, pasa a verse como una ficha con barra de vida](media/0.5.0/tus-clases.jpg)](media/0.5.0/tus-clases.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Al entender un programa ayuda verlo como te lo imaginas, y eso solo lo sabe quien lo ha escrito. `__viz__` es un método corriente que devuelve un dibujo. No importas nada, y si ejecutas el programa fuera de CodeAnimator nadie lo llama, así que puedes dejarlo puesto.

```python
class Personaje:
    def __viz__(self, v):
        return v.tarjeta(
            v.texto(self.nombre, grande=True),
            v.campo("vida", v.barra(self.vida, max=100, color="vida")),
        )
```

En `v` hay tarjetas, filas, barras, medidores e iconos; un lienzo donde colocar formas por coordenadas; y SVG, si hace falta. Lo que cambia de un paso al siguiente se mueve de forma suave. Para eso, cada cosa que se desplaza necesita una `clave` que la identifique: con `clave=f"disco{n}"`, el disco viaja de un sitio a otro en lugar de desaparecer y salir en el nuevo.

En simulaciones hay otra pieza útil, el comentario `# @un_paso` encima de una función. Hace que toda ella cuente como un solo paso, y así un día o un turno se mueve entero a la vez.

En la paleta tienes cuatro órdenes para esto:

- **Code Animator: Insertar `__viz__` en esta clase** escribe un dibujo de partida que ya funciona.
- **Code Animator: Abrir guía de `__viz__`** explica todas las piezas, los colores y los errores habituales, con nueve ejemplos.
- **Code Animator: Añadir tipos de `__viz__` al proyecto** activa el autocompletado al escribir `v.`
- **Code Animator: Copiar guía de `__viz__` para IA** copia la guía y tu clase, por si prefieres pedirle el dibujo a un asistente.

**Inconvenientes.** Un dibujo elaborado hay que trabajarlo, como cualquier otro código. Y `__viz__` se ejecuta en todos los pasos: si hace cálculos pesados, la animación tardará en prepararse.

### Ejemplos hechos con `__viz__`

Son programas normales, cada uno en un archivo y sin bibliotecas. Puedes descargarlos, abrirlos y animarlos.

**Torres de Hanói** ([hanoi.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/hanoi.py)). Cada disco tiene su `clave`, por eso se le ve ir de una torre a otra.

[![Las torres de Hanói resolviéndose con discos de colores](media/0.5.0/hanoi.webp)](media/0.5.0/hanoi.mp4)

**Quicksort** ([barras.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/barras.py)). El pivote va en rosa, lo que se compara en ámbar y lo ya colocado en verde. Lo que queda fuera del tramo actual se apaga.

[![Quicksort con barras de colores](media/0.5.0/barras.webp)](media/0.5.0/barras.mp4)

**Sistema solar** ([solar.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/solar.py)). Las órbitas se calculan con la ley de la gravedad. El cometa acelera al pasar cerca del Sol.

[![El Sol, cuatro planetas y un cometa con sus estelas](media/0.5.0/solar.webp)](media/0.5.0/solar.mp4)

**Rotonda** ([trafico.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/trafico.py)). Cada coche mira al de delante y al semáforo. El atasco que se forma se mueve al revés que los coches.

[![Coches en una rotonda donde se forma un atasco](media/0.5.0/trafico.webp)](media/0.5.0/trafico.mp4)

**Incendio** ([incendio.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/incendio.py)). Un bosque en una rejilla, con viento, lluvia y una gráfica de los árboles que quedan.

[![Un bosque que se quema empujado por el viento](media/0.5.0/incendio.webp)](media/0.5.0/incendio.mp4)

**Conejos y zorros** ([ecosistema.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/ecosistema.py)). Los conejos comen hierba, los zorros comen conejos y la hierba vuelve a crecer.

[![Un ecosistema de conejos y zorros que cambia día a día](media/0.5.0/ecosistema.webp)](media/0.5.0/ecosistema.mp4)

**Tres en raya** ([tres_en_raya.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/ejemplos/tres_en_raya.py)). Se juega pulsando el dibujo: `v.boton` convierte un clic en la respuesta al `input()` del programa.

[![Una partida de tres en raya jugada con el ratón](media/0.5.0/jugar.webp)](media/0.5.0/jugar.mp4)

## Cuando el programa falla

Si tu función lanza una excepción, la animación llega hasta ese punto y se queda ahí, con la línea en rojo y todo lo anterior grabado.

Aquí hay una función que junta dos listas ordenadas y termina en un `IndexError`. Busco la causa hacia atrás, la corrijo y vuelvo a mirar:

[![Llegar a un IndexError, retroceder para ver que el índice se había salido de la lista, corregir la condición y ver que ya termina](media/0.5.0/fallo.jpg)](media/0.5.0/fallo.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

El mensaje de error dice dónde se rompió el programa, y la causa suele estar varias líneas antes. Lo habitual es añadir unos `print`, ejecutar otra vez y adivinar. Con la ejecución grabada, retrocedes desde el fallo hasta el paso en que una variable tomó un valor que no debía.

Un error de sintaxis en una función no impide animar las demás; el lanzador dice en qué línea está. Si lo que falla es el código suelto del archivo, sale un aviso y se sigue con el resto.

## Comparar dos entradas

A veces una función va bien con una entrada y mal con otra. Comparar ejecuta las dos y busca el primer paso en el que dejan de hacer lo mismo. Está en **⋯ → Comparar con otra entrada**.

El ejemplo es el cambio con monedas, dando siempre la más grande que quepa. Para 8 funciona; para 6 da tres monedas cuando bastaban dos:

[![Comparar el cambio de 8 con el de 6 y saltar al paso en que las dos ejecuciones se separan](media/0.5.0/comparar.jpg)](media/0.5.0/comparar.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Mirar dos animaciones por separado y buscar la diferencia a ojo es pesado, sobre todo si empiezan igual. La franja de arriba lo dice en una frase y **Ir allí** te lleva a ese paso. Con `B` cambias de una ejecución a la otra en el momento equivalente, y la pieza **7, Comparación**, pone las variables de las dos lado a lado. **✕ salir** vuelve a la animación de antes.

Si la llamada lleva objetos, la segunda entrada se prepara en el lanzador, igual que la primera.

**Inconvenientes.** Encuentra la primera diferencia, y no siempre es la causa. Si las entradas no se parecen en nada, se separarán enseguida. Funciona mejor cambiando una sola cosa.

## Medir la complejidad

CodeAnimator puede ejecutar tu función con entradas cada vez mayores, contar las operaciones y decirte qué curva siguen: `O(log n)`, `O(n)`, `O(n log n)`, `O(n²)` y otras.

En el vídeo hay dos maneras de saber si una lista tiene repetidos. Con cinco números las dos van bien, así que las mido:

[![Medir dos formas de buscar repetidos: la de dos bucles sale cuadrática y la del conjunto, lineal](media/0.5.0/complejidad.jpg)](media/0.5.0/complejidad.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Para hacerlo, pulsa **Cambiar** y después **Complejidad**, y escribe la entrada usando `n`. Para una lista basta un clic en **al azar**, **ordenados** o **al revés**, pero vale cualquier expresión: `[0] * n`, `"a" * n`, un árbol de `n` nodos. Luego pulsa **Medir**, y el botón se quedará con el resultado.

Medir segundos engaña, porque dependen de tu ordenador y de lo que esté haciendo en ese momento. Por eso se cuentan operaciones, también las que hacen por dentro `sorted`, `heapq` y compañía. La función se ejecuta con `n = 4, 8, 16…` hasta 1024, o hasta donde llegue en 45 segundos. La gráfica está a escala real y dibuja en gris las dos curvas vecinas, para que puedas juzgar tú si la suya es la que mejor encaja. Con entradas al azar, cada punto es la media de varias distintas.

El recuento de una sola ejecución está en la pieza **6, Operaciones**. Las cifras son exactas salvo las que llevan un aviso: **≈ referencia** cuando son aproximadas y **⚠ sin contar** cuando no hay forma de medirlas.

**Inconvenientes.** Es una estimación, no una demostración, y vale solo para la entrada que escribas. Insertar en un árbol de búsqueda da `O(log n)` con valores al azar y `O(n)` si llegan ordenados; para conocer el peor caso hay que dárselo. Cuando los datos no son claros pone «quizá» y cuánto se desvían. No mide funciones que escriben archivos o usan la red, porque tendría que ejecutarlas muchas veces.

## Programas que usan input

La animación empieza mientras el programa está corriendo. Cuando llega a un `input()`, sale una caja con la pregunta, escribes y sigue.

Este es un cajero con su menú. Ingreso dinero, intento sacar más de lo que hay y luego repito la prueba con las respuestas ya escritas:

[![Un cajero que pregunta qué hacer, rechaza una retirada demasiado grande y se repite después con las respuestas escritas de antemano](media/0.5.0/entrada.jpg)](media/0.5.0/entrada.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Si hubiera que esperar a que el programa terminara para verlo, uno que pregunta no se podría animar. Al ir en vivo, tampoco importa que tenga un bucle infinito: lo miras lo que quieras y pulsas **■ Detener**, y lo que has visto se queda grabado. **● EN VIVO** indica que estás viendo el presente; si retrocedes, un botón te devuelve a él.

Para no teclear lo mismo cada vez, escribe las respuestas en el lanzador, en **Respuestas para input()**, una por línea. Si se acaban, la animación pregunta. `Ctrl+D` en la caja equivale al fin de la entrada.

## Generadores y async

Un generador entrega un valor con `yield`, se queda en pausa y continúa donde estaba cuando le piden otro. En la animación se ve así, y también cómo se detienen y siguen las funciones `async`.

Este ejemplo saca números primos de una lista que no termina nunca:

[![Tres funciones encadenadas: una pide primos, otra los busca y otra genera los números, pausándose y reanudándose](media/0.5.0/generadores.jpg)](media/0.5.0/generadores.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Leyendo el código parece que cada función corre de principio a fin, y en realidad se van turnando. En el árbol de llamadas cada generador es un solo nodo, que se duerme y se despierta, y conserva sus variables entre una vez y otra. Con eso se entiende por qué un `while True` dentro de un generador no cuelga el programa.

## Exportar a HTML

**⋯ → Exportar la animación** la guarda en un solo archivo que se abre en cualquier navegador, sin VS Code, sin Python y sin conexión.

[![Guardar la animación como una página web y abrirla en un navegador con los mismos controles](media/0.5.0/exportar.jpg)](media/0.5.0/exportar.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Un vídeo se ve al ritmo de quien lo grabó. En la página exportada, quien la recibe puede parar, retroceder, ampliar una pieza y pasar el ratón por las variables, igual que tú en el panel. Sirve para apuntes, para una clase o para preguntarle a alguien por un fallo enseñándoselo.

**Inconvenientes.** Lleva dentro tu código y todos los valores de la ejecución: míralo antes de mandarlo si hay algo privado. No se puede volver a ejecutar con otros valores desde la página.

## Verificar lo que ves

Una herramienta así solo vale si lo que enseña es lo que pasa. Por eso, después de cada animación, CodeAnimator ejecuta la función otra vez, ahora sin observarla, y comprueba que el resultado, la salida y las llamadas son los mismos. Si coinciden, en **⋯** pone **✓ verificado**.

[![El menú con la marca de verificado tras animar una ordenación y tras animar un sorteo que usa el azar](media/0.5.0/verificado.jpg)](media/0.5.0/verificado.mp4)

<sub>Pulsa la imagen para ver el vídeo.</sub>

Hace falta porque observar un programa puede cambiarlo, y porque hay programas que no hacen dos veces lo mismo. Con `random` no hay problema, ya que las dos ejecuciones reciben los mismos números. Si el resultado depende de la hora o de datos externos, lo dice con un aviso. Y si la función escribe archivos o usa la red, no la repite, para no hacerlo dos veces.

Todos los avisos posibles están en [Avisos](#avisos). Las animaciones verificadas se guardan, y la próxima vez que pidas la misma se abre al momento. **⋯ → volver a grabar** la ejecuta de nuevo.

**Inconvenientes.** Tu función se ejecuta dos veces. La segunda no retrasa nada, porque la animación aparece en cuanto termina la primera, pero cuenta con ello si el cálculo es largo.

## Teclas

| Tecla | Qué hace |
|---|---|
| `Espacio` | Seguir o parar |
| `→` `←` | Un paso adelante o atrás |
| `↑` `↓` | Más rápido o más lento |
| `Shift` + `→` | Pasar por encima de la llamada |
| `Shift` + `↑` | Salir de la llamada actual |
| `Inicio` `Fin` | Ir al principio o al final |
| `1` a `7` | Llevar esa pieza al centro |
| `F` · `Esc` | Pantalla completa · volver |
| `E` `S` `T` | Vista Enfoque, Estudio o Todo |
| `C` | Ocultar o mostrar el código |
| `M` | Línea a línea o simplificado |
| `N` | Animar otra cosa |
| `B` | Al comparar, cambiar entre A y B |

## Comentarios

Todos salen en la lista al escribir `# @`, cada uno con su dibujo.

| Comentario | Dónde se pone | Qué hace |
|---|---|---|
| `# Función: buscar     a = [1, 3]     x = 3` | En cualquier línea, dejando varios espacios entre argumentos | Los valores con los que empieza esa función. Solo admite datos (números, textos, listas…), no llamadas |
| `# @grafo`, `# @arbol`… | Encima de la variable o del `def` | Dibuja el dato como [esa estructura](#grafos-colas-y-otras-estructuras) |
| `# @parada` | En su propia línea (marca la siguiente) o al final de una línea | Punto de interés del [modo simplificado](#modo-simplificado) |
| `# @un_paso` | Encima de un `def` | La función entera cuenta como un paso |
| `# @viz label: {lo}–{hi}` | Encima de un `def` | Lo que se lee en cada llamada, con los valores de sus parámetros |

## Avisos

Los problemas se ven arriba, en el panel. Lo que está bien se queda en el menú **⋯** para no estorbar.

| Aviso | Qué significa |
|---|---|
| **✓ verificado** | La segunda ejecución dio el mismo resultado, la misma salida y las mismas llamadas. |
| **⟲ desde caché** | Es una animación guardada de una vez anterior. |
| **⚠ otro camino** | El resultado es el mismo, pero las llamadas fueron distintas. Estás viendo una de las ejecuciones posibles. |
| **⚠ no determinista** | El resultado cambia de una ejecución a otra. |
| **⚠ no verificable** | El código escribe archivos, usa la red o lanza programas, y no se repite. |
| **⚠ sin verificar** | La segunda ejecución no terminó a tiempo. |
| **✂ cortada** | Se llegó a un límite o la detuviste tú. |
| **⚠ avisos** | Algo se omitió o no encajó. Pasa el ratón por encima para leerlo. |
| **✖ Error** | Terminó con una excepción. |

## Ajustes

En *Archivo → Preferencias → Configuración*, busca **Code Animator**. Los nombres están en inglés porque VS Code no los traduce, pero la explicación de cada uno sale en tu idioma. Si ya usabas los de antes, en español, siguen valiendo.

| Ajuste | Por defecto | Para qué |
|---|---|---|
| `codeAnimator.pythonPath` | vacío | Usar un Python concreto |
| `codeAnimator.drawWhileTyping` | `beside` | Dónde sale el dibujo al escribir `# @`: al lado de la lista (`beside`), en la ayuda de cada sugerencia (`inHelp`) o en ningún sitio (`off`) |
| `codeAnimator.codeButtons` | `all` | Botones encima de todas las funciones (`all`), solo de la del cursor (`cursor`) o nunca (`never`) |
| `codeAnimator.reloadOnSave` | `true` | Volver a animar al guardar, en el mismo paso |
| `codeAnimator.live` | `true` | Animar mientras el programa corre. Si lo desactivas, primero se graba entero |
| `codeAnimator.maxLiveSteps` | `50000` | Pasos máximos en vivo |
| `codeAnimator.lookahead` | `20000` | Cuántos pasos puede adelantarse el programa a lo que ves |
| `codeAnimator.maxSteps` | `20000` | Pasos máximos con el modo en vivo desactivado |
| `codeAnimator.timeLimit` | `10` | Segundos máximos con el modo en vivo desactivado |
| `codeAnimator.maxItems` | `60` | Elementos que se dibujan de cada lista o diccionario |
| `codeAnimator.collapseFrom` | `300` | Llamadas a partir de las que se pliegan las ramas terminadas |

## Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| No salen los botones ni el **▶** | Comprueba que el archivo termina en `.py` y que abajo a la derecha pone *Python*. |
| «CodeAnimator necesita Python 3.12 o superior» | Pulsa **Elegir intérprete** o escribe la ruta en `codeAnimator.pythonPath`. |
| `ModuleNotFoundError` con una biblioteca que tienes | Se está usando otro Python. Elige el entorno donde la instalaste. |
| Un archivo no sale en el lanzador | Abre la carpeta que lo contiene. Los entornos virtuales y `node_modules` se omiten. |
| Un valor sale en rojo | Escríbelo como en Python, con los textos entre comillas y las listas entre corchetes. Debajo pone qué falló. |
| **✂ cortada: tope de pasos** | Usa una entrada más pequeña, activa **⚡ solo paradas** o sube `codeAnimator.maxLiveSteps`. |
| Va lento o gasta mucha memoria | Usa el modo simplificado con **⚡ solo paradas**. |

## Lo que no hace

No sirve para animar aplicaciones enteras. Está pensada para funciones, métodos y programas pequeños.

La desarrollo y la pruebo en Linux. En Windows y macOS debería funcionar, pero no la he podido probar en un equipo real; si la usas ahí, me ayuda mucho saber cómo te va.

Para contarme un fallo o pedirme algo, escribe [aquí](https://github.com/archleonardoalbert-oss/codeanimator-releases/issues), a ser posible con la función y los valores que usaste.

Lo que cambia en cada versión está [aquí](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/CAMBIOS.md).

Licencia MIT.
