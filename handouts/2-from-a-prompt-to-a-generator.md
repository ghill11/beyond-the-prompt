# From a prompt to a generator

Ask an AI model to make something, and you get a slightly different result every time. That's fine while you're exploring. It stops being fine once you like what you have and want to change one small thing: a price, a date, a heading. Ask the model to edit the result, and every edit is a fresh roll of the dice. It may also reword a sentence, reorder a list or change a color. Adding "don't change anything else" helps, but it's a request: the model weighs it, and usually follows it.

The fix is to stop asking the model for the result, and ask it once for a **generator**: a small program that makes the result. Then you change the generator, never the result, and run it again.

## How it works

1. **Iterate in chat until you like the result.** A report, a flyer, a menu, a slide deck, a spreadsheet: ask, look, adjust, as you would anyway.
2. **Ask for a generator.** For example: "I like this. Write a Python program that produces exactly this, with the content in plain lists at the top. From now on, change the program, not the output."
3. **Check it.** Run it twice. The output should be identical, down to the last character.
4. **From then on, ask for changes to the generator,** and have Claude run it again.
5. **Read the diff before you keep a change.** A **diff** shows exactly which lines changed, and nothing else. If you asked for one price, you should see one line.

The model still does the creative work, once. After that, the program does the same thing every time, so nothing changes unless you change it.

## What the session showed

The Riverbend Coffee menu card in [`demos/generator`](../demos/generator/) comes with its generator, `make_menu.py`. The menu's content sits in plain lists at the top of the program: drinks, food, prices, hours. In a Code tab session in that folder, one request:

> Raise the latte to $4.95, then rebuild the menu.

The app's diff view then showed two changes: one line in `make_menu.py`, and one line in `menu.html`, the latte's price. Every other word, color and space stayed exactly as it was. Checking that took one glance.

## Seeing the diff in the app

In the Claude desktop app's **Code** tab, Claude's changes to files show up in the session's diff view: each changed file, with removed lines in red and added lines in green. You don't need to read code to use it. Count the changed lines, and check they're the ones you asked for.

The Code tab is what makes this work: Claude writes the generator into a folder on your computer and runs it there. In the browser, Claude can write the program, but you'd have to save and run it yourself.

## Where this is worth it

- **Anything you update again and again:** a weekly report, a price list, a class schedule, a roster.
- **Anything with a fixed look:** a branded flyer, a certificate, a slide template.
- **Anything others check:** a diff is easy to review, and a saved generator shows how the result was made.

It's less worth it for one-off writing, where you'd rather have the model's fresh take every time.

## Keep the generator with what it makes

Save the generator in the project folder next to its output, and better still in a GitHub repository ([Sharing your setup](6-sharing-your-setup.md)). Every version is then kept, and you can see what changed between any two.

The slides for this session are made the same way: a Python generator builds the PowerPoint deck. Changing one slide can't disturb the others, and the diff proves it.

Session 4 takes the idea further. "Prompting manages the odds; engineering makes the important parts certain." A generator is the first step: the model's output still varies, but what you keep doesn't.
