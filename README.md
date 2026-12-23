<p align="center"><img src="media/icono.png" width="96" alt="CodeAnimator"></p>

# CodeAnimator

**See your Python code run.** A VS Code extension that animates the *real* execution of a Python function: the call tree, your data structures, the current line, local variables, the call stack and the output, step by step. It runs your code with `sys.monitoring`, records what actually happens and verifies it with a second run.

> The interface is in Spanish. *(La interfaz está en español: instrucciones en español más abajo.)*

## Install

**VSCodium, Cursor, Windsurf, Gitpod and other editors that use Open VSX:** search for **CodeAnimator** in the Extensions view ([Open VSX page](https://open-vsx.org/extension/leonardo-albert/codeanimator)).

**Visual Studio Code:** search for **CodeAnimator** in the Extensions view, or open it in the [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=leonardo-albert.codeanimator).

**Offline / manual install:** download `codeanimator-x.y.z.vsix` from [Releases](../../releases/latest), then in the Extensions view click **···** → **Install from VSIX…**.

**Requirements:** Python 3.12 or newer (the interpreter of the Python extension is used if installed, otherwise `python3`). Developed and tested on Linux.

## Highlights

- **Live engine:** the animation starts while your program runs; `input()` is answered from the panel; programs that never end can be watched and stopped.
- **Data structures drawn as what they are:** graphs, trees, heaps, stacks, queues, grids and union-find, with stable layouts that never overlap. Type `# @` above an assignment and the structures that fit your data are suggested.
- **Draw your own classes** with `__viz__(self, v)`: cards, bars, canvas shapes or raw SVG, interpolated between steps.
- **Line by line or simplified:** stop only where the drawing changes and at your breakpoints; for huge programs, record only those stops.
- **Compare two inputs**, count elementary operations, estimate time complexity and export any animation as a standalone HTML page.

---

# CodeAnimator (español)

Extensión de VS Code que anima la **ejecución real** de una función de Python: árbol de llamadas, datos, código, variables, pila y salida, paso a paso. Ejecuta tu código con `sys.monitoring`, graba lo que de verdad ocurre y lo verifica con una segunda ejecución.

## Instalar

**VSCodium, Cursor, Windsurf, Gitpod y otros editores que usan Open VSX:** busca **CodeAnimator** en la vista de Extensiones ([página en Open VSX](https://open-vsx.org/extension/leonardo-albert/codeanimator)).

**Visual Studio Code:** busca **CodeAnimator** en la vista de Extensiones, o ábrela en el [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=leonardo-albert.codeanimator).

**Sin conexión o a mano:** descarga `codeanimator-x.y.z.vsix` de [Releases](../../releases/latest) y, en Extensiones, pulsa **···** → **Install from VSIX…** («Instalar desde VSIX…»).

**Requisitos:** Python 3.12 o superior (se usa el intérprete de la extensión de Python si está instalada; si no, `python3`). Desarrollada y probada en Linux.

La documentación completa está dentro de la extensión: su página en VS Code (pestaña *Details*) y el comando **Code Animator: Abrir guía de `__viz__`**.

## Licencia

MIT © 2026 Leonardo Albert
