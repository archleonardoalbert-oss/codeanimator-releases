<p align="center"><img src="media/icono.png" width="96" alt="CodeAnimator"></p>

# CodeAnimator

*[Leer en español](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/LEEME.md)*

CodeAnimator runs a Python function and lets you see it from the inside: which line it is on, what each variable is worth, which calls are still open and what your data looks like. You handle it like a video. You can pause it, go back, and stay at the moment that interests you.

[![A binary tree being built: the code on the left, the tree in the center, and the variables, the stack and the calls on the right](media/0.5.0/en/portada.webp)](media/0.5.0/en/portada.mp4)

I made it to study algorithms and to find bugs without filling the code with `print`. It is similar to a debugger, except that here you can go backwards and the data is drawn: a tree looks like a tree, and not like a list of attributes you have to open one by one.

Each section of this page tells you what one part of the extension does, shows it in a video with a real case and explains why it works that way. If it has drawbacks, they are here too. The first two are enough to start working; the rest is there for when you need it.

**Getting started:** [Before you start](#before-you-start) · [Animating from the editor](#animating-from-the-editor) · [Choosing the values](#choosing-the-values) · [Whole programs](#whole-programs)

**Reading the animation:** [The panel](#the-panel) · [Moving through the steps](#moving-through-the-steps) · [Simplified mode](#simplified-mode) · [Graphs, queues and other structures](#graphs-queues-and-other-structures) · [Drawing your own classes](#drawing-your-own-classes)

**Finding problems:** [When the program fails](#when-the-program-fails) · [Comparing two inputs](#comparing-two-inputs) · [Measuring complexity](#measuring-complexity)

**Special cases:** [Programs that use input](#programs-that-use-input) · [Generators and async](#generators-and-async) · [Exporting to HTML](#exporting-to-html) · [Verifying what you see](#verifying-what-you-see)

**Reference:** [Keys](#keys) · [Comments](#comments) · [Warnings](#warnings) · [Settings](#settings) · [Common problems](#common-problems) · [What it does not do](#what-it-does-not-do)

## Install

- **Visual Studio Code:** search for **CodeAnimator** in the Extensions view, or open it in the [Marketplace](https://marketplace.visualstudio.com/items?itemName=leonardo-albert.codeanimator).
- **By hand (also in other compatible editors):** download the `.vsix` of the [latest version](../../releases/latest) and, in Extensions, press **···** → **Install from VSIX…**

## Before you start

You need Python 3.12, 3.13 or 3.14. The extension relies on a way of observing programs that Python added in 3.12, so it does not work with earlier versions. It uses the interpreter you have chosen in the Python extension and, if you do not have it, `python3`. It does not install libraries or modify your files.

Open the folder of your project in VS Code (*File → Open Folder*), so that it also finds the modules you import.

Keep in mind that **your function really runs**. If it deletes files, sends emails or writes to a database, it will also do so when you animate it.

If you have nothing at hand, save this in a `.py` file and press the button that will appear above `bubble_sort`:

```python
# Function: bubble_sort     a = [5, 2, 8, 1, 9, 3]

def bubble_sort(a):
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a
```

The panel, the messages and this documentation are in Spanish if your VS Code is in Spanish, and in English with any other language. There is nothing to set up. **Code Animator: Open the documentation** shows this page inside VS Code.

## Animating from the editor

Above every function and every method there is a button with the call it is going to make, for example **▶ Animate search([3, 8, 12], 8)**. Press it and the animation opens. The one next to it, **With other values…**, lets you choose them yourself.

In the video there is a binary search I have just written. I try it with a number that is in the list, and then with one that is not.

[![A binary search animated from the button in the editor, first with a number that is in the list and then with one that is not](media/0.5.0/en/desde-el-editor.jpg)](media/0.5.0/en/desde-el-editor.mp4)

<sub>Click the image to watch the video.</sub>

What you usually want is to animate the function you are writing, several times in a row. That is why the button is in the code itself, says what it is going to run before you press it, and remembers the last values you used. If you have never animated that function, it takes the ones written in the file with a `# Function:` comment like the one above; if there are none, it proposes some that fit what the function does with each parameter.

If you leave the animation open and save changes to the file, it is made again on its own and stays at the step where it was.

**Drawbacks.** The proposed values are not always useful. A function that expects something very specific, such as a board with a certain shape, may fail with them, and then you have to write them yourself. Also, in a file with many short functions so many buttons can get in the way: with the setting `codeAnimator.codeButtons` they appear only on the function where the cursor is, or not at all.

## Choosing the values

The launcher is the window where you decide what runs and with what. Open it with **With other values…**, with the **▶** at the top right of the editor, with the `N` key from an animation, or with **Code Animator: Animate** in the command palette (`Ctrl+Shift+P`, on Mac `Cmd+Shift+P`). The functions are on the left, the parameters in the center, and on the right is the exact code that is going to run. Values are written as in Python: `[3, 1, 2]`, `"hello"`, `{"a": 1}`, `Node(5)`. The search box at the top finds functions, methods and files in the whole folder.

With numbers and lists there is not much to it. Where it helps most is with objects. Here I want to try `insert` on a tree that already has five nodes, without writing a separate program to build it:

[![Preparing a tree with five values in the launcher, saving those values with a name and animating the insertion of one more](media/0.5.0/en/valores.jpg)](media/0.5.0/en/valores.mp4)

<sub>Click the image to watch the video.</sub>

Normally, to try a function like that you have to write a few lines that build the tree, and delete them when you are done. The menu of each parameter takes care of that. It lets you write an expression, fill the object with one of your functions by giving it the values one by one, create a new one by filling in its fields, use what another function returns, or write several lines of Python. All of it also works with functions and classes from another file in the folder, without writing the `import`.

What you see on the right is everything that runs. The line in pink is the one that gets animated; the others only prepare the objects, which appear drawn below.

Next to each parameter it says what is expected of it, even if you have not annotated it: if the function uses `root.key`, it looks for which of your classes has `key`. Hover over it and you will see which line that comes from. When something does not fit it tells you before animating, with a sentence such as “insert uses .key and this Node has .val”.

Your latest calls stay at the bottom so you can repeat them, and with **Save these values** you can give them a name.

**Drawbacks.** To draw the objects for you, they have to be created, so your code runs a little while you type. If that meant writing a file or using the network, it waits until you press **Animate**, and tells you so.

## Whole programs

You can also animate a complete file, from top to bottom, as if you ran it in the terminal. It is in the launcher, under **The whole file**, and in the button that appears above `if __name__ == "__main__":`. In **arguments** goes whatever you would write after the name of the file.

This program reads some grades from the command line, gives them a letter and works out the average:

[![Animating a whole program with four grades as arguments, and seeing its output and its calls](media/0.5.0/en/programa.jpg)](media/0.5.0/en/programa.mp4)

<sub>Click the image to watch the video.</sub>

Many exercises are not a single function: they read `sys.argv`, prepare things and call three or four functions. Here they run as they are, without adapting them. The program runs in the folder of its file, so `open("data.txt")` finds whatever you have next to it.

Something similar happens with methods. They appear in the launcher under their class; first you choose the object, and then what the method receives.

**Drawbacks.** It is meant for small programs. An application with a graphical interface or a server produces too many steps for watching them to be of any use.

## The panel

The animation has the code on the left, one large piece in the center and other smaller ones on the right. At the bottom are the controls and a sentence that says what the current step does. There are six pieces, each with its number:

1. **Data**, with your lists, dictionaries and objects. Whatever is read or written lights up.
2. **Stack**, with the calls that are still open. When it is large, each one shows its variables.
3. **Locals**, with the variables of the current call and what has just changed.
4. **Calls**, a tree with every call there has been and what each one returned.
5. **Output**, what the program has printed.
6. **Operations**, the count of comparisons, assignments, reads and so on.

In the video I stop an insertion halfway and look at it from several of them:

[![Taking the stack, the variables and the calls to the center, enlarging a piece, minimizing another one and changing the view](media/0.5.0/en/panel.jpg)](media/0.5.0/en/panel.mp4)

<sub>Click the image to watch the video.</sub>

You are not always interested in the same thing. With a recursion you want to see the calls, and with a sort, the list. Having everything in sight leaves each thing too small, so there is a single large area and you decide what goes in it: press the number of a piece, or its title, and it swaps places with the one that was there. The animation does not move from its step.

`F` makes the piece under the mouse full screen and `Esc` puts it back in its place. **—** stores it in the bar at the bottom, where the ones that have nothing to show yet also wait; an orange dot tells you that one has changed, a click opens it and a double click takes it to the center. At the top right there are three views: **Focus** leaves the code and the center, **Study** adds three pieces and **All** shows every one. You can drag the borders. Your layout is remembered.

Hover over a variable in the code and you will see its value at that step. In Data and in Calls, the wheel zooms in and out, and dragging moves you around. In the **⋯** menu you can ask for empty pieces to be shown too, for what does not change not to be dimmed, or for the code to be hidden. The first time you open the panel a five-step guide appears, and you can repeat it from that same menu.

**Drawbacks.** On a small screen it is a tight fit. It helps to hide the VS Code side bar with `Ctrl+B` or to use **⋯ → Maximize in VS Code**.

## Moving through the steps

A step is one line that ran, the beginning of a call or its end. You can play them in a row or go one by one, in both directions.

In the video I go through a merge sort, which calls itself and is easy to get lost in:

[![Playing, going back, dragging the timeline, jumping to a call, stepping over another one and changing the speed](media/0.5.0/en/moverse.jpg)](media/0.5.0/en/moverse.mp4)

<sub>Click the image to watch the video.</sub>

With a debugger, if you go too far you have to start again. Here every step is recorded, so going back costs the same as going forward, and that is why you can drag the timeline or press any call in the tree to go to the moment it began.

The keys are the ones you would try first: `Space` to play or pause, `←` and `→` to go step by step, `↑` and `↓` for the speed, which goes from ×0.25 to ×64. With `Shift+→` you step over a call without going into it, and with `Shift+↑` you leave the current one. The complete list is in [Keys](#keys).

**Drawbacks.** Steps take up memory. Live, 50,000 are kept at most (you can change it in the settings), and with that many the panel takes around 700 MB. Before you get there it is worth trying the simplified mode.

## Simplified mode

In this mode the animation does not stop at every line, only where something worth seeing changes. Turn it on above the code or with the `M` key.

This program looks for the way out of a maze. It has five rows and five columns, and it is already over 350 steps:

[![A maze explored first line by line, then in simplified mode, and finally stopping only at a chosen line](media/0.5.0/en/simplificado.jpg)](media/0.5.0/en/simplificado.mp4)

<sub>Click the image to watch the video.</sub>

Once you know what a `for` does, watching it go round is boring and hides what matters. There are three levels to choose what it stops at: the changes in the data, the changes in what your classes draw with `__viz__`, or only the points of interest. A point of interest is a line you mark yourself, by pressing its number in the panel or by writing `# @stop` in the code.

The **⚡ stops only** switch goes further and does not even record the rest. It is the one to use with long programs: it takes much less memory and gets quite a bit further before reaching the limit.

**Drawbacks.** With **⚡** on, what was not recorded cannot be seen afterwards. If you go back to line by line, the program runs again.

## Graphs, queues and other structures

In Python a graph is usually a dictionary, and a heap, a list. CodeAnimator draws them as a dictionary and as a list until you tell it what they are, with a comment above the variable:

```python
# @graph overlay: dist
friends = {"Ana": ["Luis", "Eva"], "Luis": ["Ana"], "Eva": ["Ana"]}
```

This program works out how many people away Ana is from each of the others. First I animate it as it is, and then with the comment:

[![The same search seen as a dictionary and, after writing a comment, as a graph with the distance over each person](media/0.5.0/en/estructuras.jpg)](media/0.5.0/en/estructuras.mp4)

<sub>Click the image to watch the video.</sub>

The program does not change, because for Python it is one more comment. `overlay` paints over the nodes what other variables hold, which in a search is usually just what you want to follow (distances, visited nodes).

**How to write it.** There is nothing to memorize:

1. Type `# @` above the variable. The list of structures appears, each with the type of data it expects (`@matrix list[list] | list[str]`). The ones that fit your code come first.
2. As you go through the list, next to it you see what the selected row draws and why it fits: with your data if you have already animated that function, or with an example if not.
3. When you choose one, the list goes on with its options, and the drawing changes with each of them. **✓ Done** finishes.

Here I look for the shortest paths between several places. The streets are a dictionary and the pending ones, a heap:

[![Writing a comment with the help of the list, seeing the graph with the streets of the program next to it, fixing a misspelled option and opening the catalog of structures](media/0.5.0/en/comentarios.jpg)](media/0.5.0/en/comentarios.mp4)

<sub>Click the image to watch the video.</sub>

If you misspell an option, it is underlined and the light bulb fixes it: `direted` becomes `directed`. To see the drawing of a comment you have already written, hover over it.

**The catalog.** The command **Code Animator: See everything that can be drawn** (also in the **⋯** menu) opens a page with every structure in motion. There you can try their options and write the comment in your file with a button.

| Comment | It draws | Options |
|---|---|---|
| `# @graph` | Nodes and edges | `directed` `undirected` · `weighted` `unweighted` · `adjacency_list` `adjacency_matrix` `edge_list` `adjacency_dict` `objects` · `from_1` · `attribute=…` |
| `# @tree` | A tree | `bst` · `parent_array` `nested` `children_dict` `objects` · `children=…` `value=…` |
| `# @heap` | A heap, as a tree and as a list | `min` `max` · `from_1` |
| `# @stack` | A stack | `top_first` |
| `# @queue` | A queue | `front_last` |
| `# @matrix` | A grid | |
| `# @disjoint_sets` | The groups of a *union-find* | `attribute=…` |
| `# @current_node` | Points at the node being visited | |

`overlay:` works on graphs, trees, matrices and disjoint sets, with one variable or with several (`overlay: dist visited`). For a parameter, the comment goes above the `def` with its name: `# @graph adj`. Every name also exists in Spanish (`@grafo`, `@arbol`…), and both work in any file.

Trees made of objects are recognized without a comment if the children are called `left` and `right`, `children` or another of the usual names.

If the data does not fit what the comment says, you get a warning and it is drawn the normal way. And if a rule is broken, such as a search tree that gets out of order, it is marked in red.

## Drawing your own classes

One of your objects looks like a card with its attributes. If you add a `__viz__` method to it, it looks the way you want: a health bar, a board, a map.

In the video I start from a game character and let the extension write the first `__viz__`:

[![A character drawn as a table of attributes that, after inserting a method, becomes a card with a health bar](media/0.5.0/en/tus-clases.jpg)](media/0.5.0/en/tus-clases.mp4)

<sub>Click the image to watch the video.</sub>

To understand a program it helps to see it the way you imagine it, and only the person who wrote it knows that. `__viz__` is an ordinary method that returns a drawing. You import nothing, and if you run the program outside CodeAnimator nobody calls it, so you can leave it there.

```python
class Character:
    def __viz__(self, v):
        return v.card(
            v.text(self.name, big=True),
            v.field("life", v.bar(self.life, max=100, color="life")),
        )
```

In `v` there are cards, rows, bars, gauges and icons; a canvas to place shapes by their coordinates; and SVG, if you need it. Whatever changes from one step to the next moves smoothly. For that, each thing that moves needs a `key` that identifies it: with `key=f"disk{n}"`, the disk travels from one place to the other instead of disappearing and showing up in the new one.

In simulations there is another useful piece, the comment `# @one_step` above a function. It makes all of it count as a single step, so that a day or a turn moves all at once.

In the command palette you have four commands for this:

- **Code Animator: Insert `__viz__` in this class** writes a starting drawing that already works.
- **Code Animator: Open the `__viz__` guide** explains every piece, the colors and the usual errors, with nine examples.
- **Code Animator: Add the `__viz__` types to the project** turns on autocompletion when you type `v.`
- **Code Animator: Copy the `__viz__` guide for AI** copies the guide and your class, in case you would rather ask an assistant for the drawing.

**Drawbacks.** An elaborate drawing takes work, like any other code. And `__viz__` runs at every step: if it does heavy calculations, the animation will take a while to get ready.

### Examples made with `__viz__`

They are ordinary programs, each in one file and without libraries. You can download them, open them and animate them.

**Towers of Hanoi** ([hanoi.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/examples/hanoi.py)). Each disk has its `key`, which is why you see it go from one tower to another.

[![The towers of Hanoi being solved with colored disks](media/0.5.0/en/hanoi.webp)](media/0.5.0/en/hanoi.mp4)

**Quicksort** ([bars.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/examples/bars.py)). The pivot is pink, what is being compared is amber and what is already in place is green. Whatever is outside the current range fades.

[![Quicksort with colored bars](media/0.5.0/en/barras.webp)](media/0.5.0/en/barras.mp4)

**Solar system** ([solar.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/examples/solar.py)). The orbits are calculated with the law of gravity. The comet speeds up as it passes near the Sun.

[![The Sun, four planets and a comet with their trails](media/0.5.0/en/solar.webp)](media/0.5.0/en/solar.mp4)

**Roundabout** ([traffic.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/examples/traffic.py)). Each car looks at the one in front and at the traffic light. The jam that forms moves the opposite way to the cars.

[![Cars on a roundabout where a traffic jam forms](media/0.5.0/en/trafico.webp)](media/0.5.0/en/trafico.mp4)

**Wildfire** ([wildfire.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/examples/wildfire.py)). A forest on a grid, with wind, rain and a chart of the trees that are left.

[![A forest burning, pushed by the wind](media/0.5.0/en/incendio.webp)](media/0.5.0/en/incendio.mp4)

**Rabbits and foxes** ([ecosystem.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/examples/ecosystem.py)). The rabbits eat grass, the foxes eat rabbits and the grass grows back.

[![An ecosystem of rabbits and foxes that changes day by day](media/0.5.0/en/ecosistema.webp)](media/0.5.0/en/ecosistema.mp4)

**Tic-tac-toe** ([tic_tac_toe.py](https://github.com/archleonardoalbert-oss/codeanimator-releases/blob/main/examples/tic_tac_toe.py)). You play by clicking on the drawing: `v.button` turns a click into the answer to the `input()` of the program.

[![A game of tic-tac-toe played with the mouse](media/0.5.0/en/jugar.webp)](media/0.5.0/en/jugar.mp4)

## When the program fails

If your function raises an exception, the animation gets to that point and stays there, with the line in red and everything before it recorded.

Here is a function that joins two sorted lists and ends in an `IndexError`. I look for the cause backwards, fix it and look again:

[![Reaching an IndexError, going back to see that the index had gone past the end of the list, fixing the condition and seeing that it now finishes](media/0.5.0/en/fallo.jpg)](media/0.5.0/en/fallo.mp4)

<sub>Click the image to watch the video.</sub>

The error message says where the program broke, and the cause is usually several lines earlier. The usual thing is to add a few `print`, run it again and guess. With the run recorded, you go back from the failure to the step where a variable took a value it should not have.

A syntax error in one function does not stop you from animating the others; the launcher says which line it is on. If what fails is the loose code of the file, you get a warning and the rest goes on.

## Comparing two inputs

Sometimes a function works with one input and not with another. Comparing runs both and looks for the first step where they stop doing the same thing. It is in **⋯ → Compare with another input**.

The example is giving change with coins, always taking the largest one that fits. It works for 8; for 6 it gives three coins when two were enough:

[![Comparing the change for 8 with the change for 6 and jumping to the step where the two runs part ways](media/0.5.0/en/comparar.jpg)](media/0.5.0/en/comparar.mp4)

<sub>Click the image to watch the video.</sub>

Watching two animations separately and looking for the difference by eye is tiring, especially if they start the same. The strip at the top says it in one sentence, and its button takes you to that step. With `B` you switch from one run to the other at the equivalent moment, and piece **7, Comparison**, puts the variables of both side by side. **✕ exit** goes back to the previous animation.

If the call takes objects, the second input is prepared in the launcher, just like the first.

**Drawbacks.** It finds the first difference, which is not always the cause. If the inputs have nothing in common, they will part ways straight away. It works best when you change a single thing.

## Measuring complexity

CodeAnimator can run your function with bigger and bigger inputs, count the operations and tell you which curve they follow: `O(log n)`, `O(n)`, `O(n log n)`, `O(n²)` and others.

In the video there are two ways of finding out whether a list has duplicates. With five numbers both do fine, so I measure them:

[![Measuring two ways of looking for duplicates: the one with two loops comes out quadratic and the one with a set, linear](media/0.5.0/en/complejidad.jpg)](media/0.5.0/en/complejidad.mp4)

<sub>Click the image to watch the video.</sub>

To do it, press **Change** and then **Complexity**, and write the input using `n`. For a list, one click on **n random items**, **sorted** or **reversed** is enough, but any expression will do: `[0] * n`, `"a" * n`, a tree of `n` nodes. Then press **Measure**, and the button will keep the result.

Measuring seconds is misleading, because they depend on your computer and on what it is doing at that moment. That is why operations are counted, including the ones that `sorted`, `heapq` and the like do inside. The function runs with `n = 4, 8, 16…` up to 1024, or as far as it gets in 45 seconds. The chart is to scale and draws the two neighboring curves in gray, so you can judge for yourself whether its own is the best fit. With random inputs, each point is the average of several different ones.

The count of a single run is in piece **6, Operations**. The figures are exact except for the ones that carry a note: **≈ by reference** when they are approximate and **⚠ not counted** when there is no way to measure them.

**Drawbacks.** It is an estimate, not a proof, and it only holds for the input you write. Inserting into a search tree gives `O(log n)` with random values and `O(n)` if they arrive sorted; to know the worst case you have to give it the worst case. When the data is not clear it says “perhaps” and how far off it is. It does not measure functions that write files or use the network, because it would have to run them many times.

## Programs that use input

The animation starts while the program is running. When it reaches an `input()`, a box with the question appears, you type and it goes on.

This is a cash machine with its menu. I deposit money, try to take out more than there is, and then repeat the test with the answers already written:

[![A cash machine that asks what to do, rejects a withdrawal that is too large and is then repeated with the answers written beforehand](media/0.5.0/en/entrada.jpg)](media/0.5.0/en/entrada.mp4)

<sub>Click the image to watch the video.</sub>

If you had to wait for the program to finish in order to watch it, one that asks questions could not be animated. Since it goes live, an infinite loop does not matter either: you watch it for as long as you like and press **■ Stop**, and what you have seen stays recorded. **● LIVE** means you are seeing the present; if you go back, a button returns you to it.

So as not to type the same thing every time, write the answers in the launcher, under **Answers for input()**, one per line. If they run out, the animation asks. `Ctrl+D` in the box is the end of the input.

## Generators and async

A generator hands over a value with `yield`, pauses, and goes on where it was when it is asked for another. That is how you see it in the animation, along with how `async` functions stop and continue.

This example takes prime numbers from a list that never ends:

[![Three functions in a chain: one asks for primes, another looks for them and another generates the numbers, pausing and resuming](media/0.5.0/en/generadores.jpg)](media/0.5.0/en/generadores.mp4)

<sub>Click the image to watch the video.</sub>

Reading the code, it seems that each function runs from beginning to end, and in fact they take turns. In the call tree each generator is a single node, which falls asleep and wakes up, and keeps its variables from one time to the next. That makes it clear why a `while True` inside a generator does not hang the program.

## Exporting to HTML

**⋯ → Export the animation** saves it in a single file that opens in any browser, without VS Code, without Python and without a connection.

[![Saving the animation as a web page and opening it in a browser with the same controls](media/0.5.0/en/exportar.jpg)](media/0.5.0/en/exportar.mp4)

<sub>Click the image to watch the video.</sub>

A video is watched at the pace of whoever recorded it. On the exported page, the person who receives it can pause, go back, enlarge a piece and hover over the variables, just like you in the panel. It is good for notes, for a class, or for asking someone about a bug by showing it to them.

**Drawbacks.** Your code and every value of the run are inside: look through it before sending it if there is anything private. It cannot be run again with other values from the page.

## Verifying what you see

A tool like this is only worth something if what it shows is what happens. That is why, after each animation, CodeAnimator runs the function again, this time without observing it, and checks that the result, the output and the calls are the same. If they match, **⋯** shows **✓ verified**.

[![The menu with the verified mark after animating a sort and after animating a raffle that uses random numbers](media/0.5.0/en/verificado.jpg)](media/0.5.0/en/verificado.mp4)

<sub>Click the image to watch the video.</sub>

It is needed because observing a program can change it, and because there are programs that do not do the same thing twice. `random` is not a problem, since both runs get the same numbers. If the result depends on the time or on outside data, a warning says so. And if the function writes files or uses the network, it is not repeated, so as not to do it twice.

All the possible warnings are in [Warnings](#warnings). Verified animations are saved, and the next time you ask for the same one it opens instantly. **⋯ → record again** runs it once more.

**Drawbacks.** Your function runs twice. The second run delays nothing, because the animation appears as soon as the first one finishes, but bear it in mind if the calculation is long.

## Keys

| Key | What it does |
|---|---|
| `Space` | Play or pause |
| `→` `←` | One step forward or back |
| `↑` `↓` | Faster or slower |
| `Shift` + `→` | Step over the call |
| `Shift` + `↑` | Leave the current call |
| `Home` `End` | Go to the beginning or to the end |
| `1` to `7` | Take that piece to the center |
| `F` · `Esc` | Full screen · back |
| `E` `S` `T` | Focus, Study or All view |
| `C` | Hide or show the code |
| `M` | Line by line or simplified |
| `N` | Animate something else |
| `B` | When comparing, switch between A and B |

## Comments

They all appear in the list when you type `# @`, each with its drawing.

| Comment | Where it goes | What it does |
|---|---|---|
| `# Function: search     a = [1, 3]     x = 3` | On any line, leaving several spaces between arguments | The values that function starts with. It only accepts data (numbers, strings, lists…), not calls |
| `# @graph`, `# @tree`… | Above the variable or the `def` | Draws the data as [that structure](#graphs-queues-and-other-structures) |
| `# @stop` | On its own line (it marks the next one) or at the end of a line | A point of interest of the [simplified mode](#simplified-mode) |
| `# @one_step` | Above a `def` | The whole function counts as one step |
| `# @viz label: {lo}–{hi}` | Above a `def` | What you read on each call, with the values of its parameters |

## Warnings

Problems are shown at the top of the panel. What is fine stays in the **⋯** menu, out of the way.

| Warning | What it means |
|---|---|
| **✓ verified** | The second run gave the same result, the same output and the same calls. |
| **⟲ from cache** | It is an animation saved from an earlier time. |
| **⚠ another path** | The result is the same, but the calls were different. You are seeing one of the possible runs. |
| **⚠ not deterministic** | The result changes from one run to the next. |
| **⚠ cannot be verified** | The code writes files, uses the network or launches programs, and it is not repeated. |
| **⚠ not verified** | The second run did not finish in time. |
| **✂ cut** | A limit was reached or you stopped it. |
| **⚠ warnings** | Something was left out or did not fit. Hover over it to read it. |
| **✖ Error** | It ended with an exception. |

## Settings

In *File → Preferences → Settings*, search for **Code Animator**.

| Setting | Default | What for |
|---|---|---|
| `codeAnimator.pythonPath` | empty | Using a specific Python |
| `codeAnimator.drawWhileTyping` | `beside` | Where the drawing appears when you type `# @`: `beside` the list, `inHelp` for each suggestion, or `off` |
| `codeAnimator.codeButtons` | `all` | Buttons above `all` functions, only the one at the `cursor`, or `never` |
| `codeAnimator.reloadOnSave` | `true` | Animate again when you save, at the same step |
| `codeAnimator.live` | `true` | Animate while the program runs. If you turn it off, all of it is recorded first |
| `codeAnimator.maxLiveSteps` | `50000` | Maximum steps when live |
| `codeAnimator.lookahead` | `20000` | How many steps the program can be ahead of what you see |
| `codeAnimator.maxSteps` | `20000` | Maximum steps with live mode turned off |
| `codeAnimator.timeLimit` | `10` | Maximum seconds with live mode turned off |
| `codeAnimator.maxItems` | `60` | Items drawn from each list or dictionary |
| `codeAnimator.collapseFrom` | `300` | Number of calls from which finished branches collapse |

## Common problems

| What happens | What to do |
|---|---|
| Neither the buttons nor the **▶** appear | Check that the file ends in `.py` and that it says *Python* at the bottom right. |
| “CodeAnimator needs Python 3.12 or later” | Press **Choose interpreter** or write the path in `codeAnimator.pythonPath`. |
| `ModuleNotFoundError` with a library you do have | Another Python is being used. Choose the environment where you installed it. |
| A file does not appear in the launcher | Open the folder that contains it. Virtual environments and `node_modules` are skipped. |
| A value turns red | Write it as in Python, with strings in quotes and lists in brackets. Below it says what went wrong. |
| **✂ cut: live step limit** | Use a smaller input, turn on **⚡ stops only** or raise `codeAnimator.maxLiveSteps`. |
| It is slow or takes a lot of memory | Use the simplified mode with **⚡ stops only**. |

## What it does not do

It is no good for animating whole applications. It is meant for functions, methods and small programs.

I develop and test it on Linux. It should work on Windows and macOS, but I have not been able to try it on a real computer; if you use it there, it helps me a lot to know how it goes.

To tell me about a bug or ask for something, write [here](https://github.com/archleonardoalbert-oss/codeanimator-releases/issues), if possible with the function and the values you used.

MIT License.
