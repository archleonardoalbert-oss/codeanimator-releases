# Cambios de cada versión

## 0.5.0

CodeAnimator habla también en inglés.

- **El idioma es el de VS Code:** el panel, los mensajes, los ajustes y la documentación salen en español si tu VS Code está en español, y en inglés con cualquier otro idioma. No hay nada que configurar.
- **Comentarios en inglés:** `# @graph directed`, `# @tree children=kids`, `# @heap min`, `overlay:`, `# @stop`, `# @one_step`… La lista los propone en tu idioma, y los dos valen en cualquier archivo.
- **`__viz__` en inglés:** `v.card`, `v.bar`, `v.canvas`… con sus parámetros y colores. Los nombres en español siguen ahí, y una clase se dibuja igual con unos que con otros.
- **La guía de `__viz__`, sus nueve ejemplos y el autocompletado**, en los dos idiomas.
- **Orden nueva, Abrir la documentación**, que la abre dentro de VS Code en tu idioma.
- **Los ajustes cambian de nombre:** VS Code los enseña tal como están escritos, así que ahora están en inglés (`codeAnimator.codeButtons`, `codeAnimator.maxLiveSteps`…). Si habías cambiado alguno de los antiguos, sigue valiendo.
- Cuando falta un argumento en `__viz__`, el mensaje dice cuál y enseña la firma completa.
- La documentación tiene sus propios vídeos en cada idioma.
- También se corrigen las erratas en opciones de tres letras: `# @heap mim` propone `min`.

## 0.4.1

- **Icono nuevo:** un botón de reproducir hecho con un grafo. Se distingue también en pequeño, en la lista de extensiones.

## 0.4.0

Los comentarios `# @` se escriben viendo el dibujo.

- **El dibujo, al lado de la lista:** al escribir `# @grafo`, `# @arbol`… ves cómo quedará con cada opción antes de elegirla. Usa tus datos si ya has animado esa función.
- **La lista te lleva hasta el final:** primero la estructura, luego la variable y después sus opciones. Las que encajan con tu código van delante y dicen por qué. **✓ Listo** termina.
- **Cada estructura dice qué tipo de dato espera**, escrito como en Python: `@matriz list[list]`, `@cola deque | list`. Si ya se sabe cómo lo guardas, sale solo el tuyo.
- **Solo se ofrece lo que se puede poner:** ni opciones que se contradicen ni variables que no se puedan pintar encima.
- **Catálogo:** todas las estructuras en movimiento, con sus opciones para probarlas y un botón que escribe el comentario en tu archivo. Está en el menú **⋯** y en el comando **Ver todo lo que se puede dibujar**.
- **Los errores se ven al escribir:** una opción mal escrita, una variable que no existe o un comentario en mal sitio quedan subrayados, y casi todos se arreglan con un clic.
- **Pasa el ratón por un comentario** y verás su dibujo.
- **Corregido:** `# @nodo_actual` encima de una asignación (`u = cola.popleft()`) no señalaba nada.
- **Corregido:** `superponer: self.padre` ahora se dibuja como flechas al padre, igual que `padre`.
- **Corregido:** las sugerencias funcionan con nombres como `tamaño` o `índice`.
- Los fragmentos `viz` y `vizlienzo` solo se ofrecen dentro de una clase.
- Ajuste nuevo, `codeAnimator.dibujoAlComentar`, para mover el dibujo a la ayuda de la lista o quitarlo.

## 0.3.0

Anima cualquier cosa de tu código, con los objetos que necesite.

- **▶ Animar encima de cada función**, en tu propio código: un clic y se anima con los últimos valores que usaste. Al lado, **Con otros valores…** para elegirlos.
- **Mucho más rápido al animar:** la animación aparece en cuanto tu función termina, sin esperar a la comprobación (✓ verificado llega un instante después), y Python ya está preparado antes de que pulses.
- **Objetos como argumentos:** prueba `insertar(raiz, 60)` con un árbol ya montado. Un parámetro puede ser cualquier expresión, lo que devuelve otra función, un objeto nuevo, una estructura llenada valor a valor o varias líneas de Python.
- **De otro archivo:** usa las funciones y clases de cualquier archivo de la carpeta, sin escribir el `import` y aunque se llame `07_arbol.py`.
- **Cada parámetro dice qué tipo espera**, aunque no lo hayas anotado. Si algo no encaja, avisa antes de animar.
- **Ves el código exacto que se va a ejecutar** y el dibujo de los objetos que recibe tu función.
- **Métodos y el archivo entero**, con `sys.argv` y su `if __name__ == "__main__"`.
- **Lanzador nuevo:** un solo buscador para funciones, métodos y archivos. Se abre en la función donde tienes el cursor. Al abrir un archivo ya vienen puestos unos valores que se pueden animar, y los que te gusten se guardan con un nombre.
- **Complejidad con objetos:** mide cuánto cuesta insertar en un árbol de `n` nodos. Con entradas al azar, cada punto es la media de varias.
- **Complejidad más fiable:** en un archivo grande o que tarda en cargar, una función como «¿es primo?» ya no sale O(1). Si falta tiempo, lo dice en lugar de enseñar un tamaño a medias.
- **Gráfica de complejidad a escala real:** entre dos líneas del fondo hay siempre la misma cantidad, y dos curvas vecinas en gris sirven de referencia.
- **Botón `O(?)`** en lugar del emoji: después de medir enseña el resultado.
- **El teclado responde desde el primer momento:** espacio y las flechas ya no esperan a que hagas clic en el panel recién abierto. Y repetir una animación guardada también la pone en marcha.
- **Los dibujos altos ya no se encogen ni se van a la esquina** al dar un paso, y con `F` aprovechan toda la pantalla.
- **Documentación nueva**, con un vídeo de cada parte y casos reales.

## 0.2.0

Una interfaz más despejada: tú decides qué ves y qué va en grande.

- **Escenario intercambiable:** Datos, Pila, Locales, Llamadas, Salida u Operaciones pueden ocupar la zona grande. Pulsa su número (`1` a `6`) o el título de su tarjeta. En grande, la Pila enseña las variables de cada llamada.
- **Pantalla completa** para cualquier pieza con `F`, y **minimizar** con **—**. Las piezas vacías esperan en la barra de abajo hasta que tienen algo que enseñar.
- **Tres vistas:** Enfoque, Estudio y Todo. Sustituyen a las distribuciones de la tecla `L`. Tu disposición se recuerda.
- **Barra superior más limpia:** comparar, exportar, los detalles y las opciones están en el menú **⋯**.
- **Valores sobre el código:** pasa el ratón por una variable para ver cuánto vale en ese paso.
- **Teclas:** `Espacio` solo detiene y reanuda, `←` `→` detienen y dan un paso, y `↑` `↓` cambian la velocidad. Funcionan igual sea cual sea el último botón que hayas pulsado.
- **Teclas que cambian de sitio:** salir de la llamada es `Shift`+`↑`; abrir el lanzador, `N`; alternar A y B al comparar, `B`.
- **Pulsar una llamada** ya no abre el archivo ni se lleva el teclado: lo que tecleabas después podía acabar escrito en tu código.
- **Lanzador:** en ventanas bajas se ven enteros el campo y los formatos.
- **Un error siempre se lee**, tengas a la vista la pieza que tengas.

## 0.1.2

Revisión a fondo: 36 fallos corregidos, cada uno con su prueba.

- **Resultados siempre al día:** cambiar un módulo que importas, o abrir el mismo archivo en otra carpeta, ya no enseña una animación antigua. Lo que depende de la hora o de un archivo de datos no se guarda.
- **■ Detener detiene siempre**, también con `except:` a secas o un programa bloqueado. Un bucle sin fin en el código suelto del archivo se corta y se avisa.
- **Nada se ejecuta de más:** las funciones que escriben archivos no se repiten al verificar, y guardar otro archivo no lanza la última función.
- **Tus programas funcionan igual que en la terminal:** `open("datos.txt")`, `__file__`, `input = sys.stdin.readline`, `sys.stdin.read()`, `sys.stdout.write`… y módulos tuyos con cualquier nombre.
- **Estimador de complejidad nuevo:** mucho más rápido, reconoce más curvas (√n, n² log n, n!, exponentes como n¹·⁶) y dice cuándo no está seguro.
- **Panel:** cambiar la velocidad ya no acelera la animación; `Ctrl+C` y `Ctrl+F` son del editor; se admite `set()` como argumento; un índice más allá de lo dibujado enseña su valor.
- **`__viz__`:** «Insertar `__viz__`» funciona con clases de una línea y cabeceras partidas, y sugiere dibujos según el valor de cada atributo. Dos iconos iguales ya no dan un aviso.

## 0.1.1

- Documentación nueva, en español y con vídeos: cómo usar cada función, referencia completa y solución de problemas.
- Panel: las cabeceras ya no se pisan ni tapan código cuando la ventana es estrecha.
- Lanzador: el botón ▶ Animar queda siempre a la vista, también en ventanas bajas.
- `__viz__`: al personalizar un atributo en `v.auto`, ya no aparece un error mientras el objeto se está construyendo.
- Llamadas: las ramas del árbol ya no cruzan el recuento de llamadas en paneles estrechos.
- Comparar: la frase que dice dónde se separan las dos ejecuciones se lee entera en más casos.

## 0.1.0

Primera versión pública.

- Anima la ejecución real de una función de Python: llamadas, datos, código, variables, pila y salida, paso a paso y comprobada con una segunda ejecución.
- Motor en vivo: la animación empieza mientras el programa corre; `input()` se responde desde el panel, y los programas que no terminan se pueden mirar y detener.
- Estructuras de datos con un comentario (`# @grafo`, `# @arbol`, `# @monticulo`…) y dibujos propios para tus clases con `__viz__`.
- Modo línea a línea o simplificado (se detiene solo donde cambia el dibujo y en tus paradas), con la opción de grabar solo las paradas en programas enormes.
- Autocompletado de todos los comentarios, comparar dos entradas, contador de operaciones, estimador de complejidad, exportar a HTML y caché.
