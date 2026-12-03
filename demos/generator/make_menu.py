"""Make Riverbend Coffee's menu card, menu.html, exactly the same way every time.

To change the menu, change the lists below, then run:

    python make_menu.py

Nothing else on the page changes unless you change it here. Riverbend Coffee is made up.
"""
import html
from pathlib import Path

# ---------------------------------------------------------------- what's on the menu
TITLE = "Riverbend Coffee"
TAGLINE = "Three stores, one menu"

DRINKS = [
    # (name, price, description)
    ("Drip Coffee", "2.50", "Our house blend, brewed fresh every hour"),
    ("Latte", "4.75", "Espresso and steamed milk"),
    ("Chai", "4.50", "Spiced black tea with steamed milk"),
    ("Cold Brew", "4.25", "Steeped for 18 hours, served over ice"),
]

FOOD = [
    ("Muffin", "3.25", "Blueberry or banana nut, baked every morning"),
    ("Bagel", "2.95", "Plain or everything, toasted, with cream cheese"),
]

HOURS = [
    # (store, hours)
    ("Main St", "6:30 a.m. to 7 p.m."),
    ("Riverside", "7 a.m. to 6 p.m."),
    ("Campus", "7 a.m. to 9 p.m."),
]

SIGN_OFF = "See you at the counter."

# ---------------------------------------------------------------- how the page looks
STYLE = """
body { margin: 0; background: #f4ede4; font-family: Georgia, "Times New Roman", serif; color: #3b2a20; }
.card { max-width: 640px; margin: 40px auto; background: #fffaf3; border: 2px solid #3b2a20; padding: 36px 44px; }
h1 { margin: 0; font-size: 44px; letter-spacing: 0.02em; text-align: center; }
.tagline { margin: 4px 0 24px; text-align: center; font-style: italic; color: #7a5c48; }
h2 { margin: 26px 0 8px; font-size: 15px; letter-spacing: 0.2em; text-transform: uppercase; color: #7a5c48;
     border-bottom: 1px solid #c9b29b; padding-bottom: 4px; }
.item { display: flex; justify-content: space-between; align-items: baseline; margin: 10px 0 0; }
.name { font-size: 22px; font-weight: bold; }
.price { font-size: 24px; font-weight: bold; }
.desc { margin: 0 0 4px; font-size: 15px; color: #7a5c48; }
.hours { display: flex; justify-content: space-between; font-size: 16px; margin: 6px 0; }
.signoff { margin: 28px 0 0; text-align: center; font-style: italic; font-size: 18px; }
"""


def item(name, price, desc):
    """One menu item: its name and price on one line, its description below."""
    return ('<div class="item"><span class="name">%s</span><span class="price">$%s</span></div>\n'
            '<p class="desc">%s</p>' % (html.escape(name), html.escape(price), html.escape(desc)))


def page():
    parts = [
        "<!doctype html>",
        '<html lang="en"><head><meta charset="utf-8">',
        "<title>%s menu</title>" % html.escape(TITLE),
        "<style>%s</style></head>" % STYLE,
        '<body><div class="card">',
        "<h1>%s</h1>" % html.escape(TITLE),
        '<p class="tagline">%s</p>' % html.escape(TAGLINE),
        "<h2>Drinks</h2>",
    ]
    parts += [item(*d) for d in DRINKS]
    parts.append("<h2>Food</h2>")
    parts += [item(*f) for f in FOOD]
    parts.append("<h2>Hours</h2>")
    parts += ['<div class="hours"><span>%s</span><span>%s</span></div>' % (html.escape(s), html.escape(h))
              for s, h in HOURS]
    parts.append('<p class="signoff">%s</p>' % html.escape(SIGN_OFF))
    parts.append("</div></body></html>")
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    out = Path(__file__).with_name("menu.html")
    out.write_text(page(), encoding="utf-8", newline="\n")
    print("wrote", out.name)
