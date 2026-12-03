# Demo: a menu card and its generator

[`menu.html`](menu.html) is a one-page menu card for Riverbend Coffee, a made-up coffee chain. [`make_menu.py`](make_menu.py) is the small Python program that makes it. Run it, and it writes `menu.html` exactly the same way every time, down to the last character.

## What the session showed

In a Code tab session in this folder, one request:

> Raise the latte to $4.95, then rebuild the menu.

Claude changed one line of `make_menu.py`, ran it, and the new `menu.html` differed from the old one in exactly one line: the latte's price. Every other word, color and space stayed exactly as it was, because nothing else in the generator changed.

Ask a model to edit the page itself, and every change is a fresh roll of the dice: it may reword a description, reorder the list or change a color, however firmly you said "don't change anything else." A generator turns that request into a guarantee.

## Try it

1. Download this repository and unzip it.
2. Open `menu.html` in your browser to see the card.
3. In the Claude desktop app's **Code** tab, start a session in this folder (`demos/generator`).
4. Ask for a change: a new price, a new drink, different hours. Watch the app show the one-line change to `make_menu.py`, then reload `menu.html`.

You need Python installed for Claude to run the generator. On Windows, get it from [python.org](https://www.python.org/downloads/) or the Microsoft Store.

## Make one for your own work

1. **Iterate in chat until you like the result.** A report, a flyer, a slide deck, a spreadsheet: ask, look, adjust, as you would anyway.
2. **Ask for a generator.** "I like this. Write a Python program that produces exactly this, with the content in plain lists at the top. From now on, change the program, not the output."
3. **Check it.** Run it twice: the output should be identical both times.
4. **From then on, ask for changes to the generator,** and have Claude run it. Each change touches only what you asked for, and you can read exactly what changed before you keep it.
5. **Keep the generator with the output,** in the project folder, and better still in a GitHub repository, so every version is saved.

The slides for this session are made the same way: a Python generator builds the PowerPoint deck, so changing one slide can't disturb the others.
