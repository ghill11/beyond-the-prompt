# -*- coding: utf-8 -*-
"""
Make the made-up Riverbend data for the database demo, and the scripts that load it.

  py -3 make_data.py

Writes, beside this file:
  sqlserver-setup.sql   tables, three months of daily sales, and the one view the agent may read
  mongo-setup.js        customer reviews, for mongosh

Neither file holds a password. The read-only logins are made by sqlserver-reader.sql
and mongo-reader.js, which you run yourself (see ../README.md).

The story in the data, so the demo has something to find:
  - Riverside's espresso machine is down from November 9 to 23. Espresso drinks stop,
    visits drop, and the reviews say why.
  - Campus dips over Thanksgiving break (November 25 to 29). Its reviews don't complain.
  - Every store is closed on Thanksgiving Day, November 26.

Everything is invented: the people are all named Example, emails are at example.com,
and phone numbers are in 555-0100 to 555-0199, which is reserved for fiction.
"""
import datetime as dt
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
RNG = random.Random(20261208)

START, END = dt.date(2026, 9, 1), dt.date(2026, 11, 30)
THANKSGIVING = dt.date(2026, 11, 26)
OUTAGE = (dt.date(2026, 11, 9), dt.date(2026, 11, 23))      # Riverside's espresso machine
BREAK = (dt.date(2026, 11, 25), dt.date(2026, 11, 29))      # Campus, Thanksgiving break

STORES = [
    (1, "Main St", "200 Main St", "Dana Example", "501-555-0141"),
    (2, "Campus", "1 University Ave", "Sam Example", "501-555-0162"),
    (3, "Riverside", "40 Riverfront Dr", "Lee Example", "501-555-0187"),
]
PRODUCTS = [
    (1, "Latte", "espresso drink", 4.75, 30),
    (2, "Cappuccino", "espresso drink", 4.50, 14),
    (3, "Espresso", "espresso drink", 3.00, 8),
    (4, "Drip Coffee", "brewed coffee", 2.50, 26),
    (5, "Cold Brew", "brewed coffee", 4.25, 12),
    (6, "Chai Tea", "tea", 4.00, 9),
    (7, "Muffin", "bakery", 3.25, 15),
    (8, "Croissant", "bakery", 3.50, 11),
]
STORE_SIZE = {1: 1.0, 2: 0.85, 3: 0.9}
WEEKEND = {1: 0.9, 2: 0.45, 3: 1.25}


def days():
    d = START
    while d <= END:
        yield d
        d += dt.timedelta(days=1)


def within(d, span):
    return span[0] <= d <= span[1]


# ------------------------------------------------------------ sales
sales = []
for d in days():
    if d == THANKSGIVING:
        continue
    weekend = d.weekday() >= 5
    for sid, *_ in STORES:
        for pid, name, cat, price, base in PRODUCTS:
            f = STORE_SIZE[sid] * (WEEKEND[sid] if weekend else 1.0)
            if sid == 3 and within(d, OUTAGE):
                if cat == "espresso drink":
                    f = 0.0
                elif name == "Drip Coffee":
                    f *= 1.1        # some switch to drip
                else:
                    f *= 0.8        # fewer visits overall
            if sid == 2 and within(d, BREAK):
                f *= 0.35
            units = max(0, round(base * f * RNG.gauss(1.0, 0.12)))
            sales.append((d, sid, pid, units))

# ------------------------------------------------------------ loyalty members (the table the agent must never see)
FIRST = ["Avery", "Blake", "Casey", "Drew", "Emery", "Finley", "Gray", "Harper", "Jordan", "Kai",
         "Logan", "Morgan", "Noel", "Parker", "Quinn", "Reese", "Rowan", "Sage", "Taylor", "Wren"]
members = []
for i, first in enumerate(FIRST * 2, 1):
    tag = "" if i <= len(FIRST) else str(i)
    joined = dt.date(2025, 1, 1) + dt.timedelta(days=RNG.randrange(600))
    members.append((i, "%s Example" % first, "%s%s@example.com" % (first.lower(), tag),
                    "501-555-01%02d" % (i % 100), RNG.choice([1, 2, 3]), joined))

# ------------------------------------------------------------ reviews
POS = {
    1: ["Parking downtown is tough, but the {p} is worth it.", "Quick in and out on my way to the office.",
        "Friendly staff, and the {p} was perfect.", "My go-to stop before work. Fast and consistent.",
        "Mobile order was ready when I walked in.", "A little pricey, but the {p} is excellent.",
        "Good spot for a quick meeting downtown.", "The {p} tasted the same as always, which is the point.",
        "Line out the door at 8, but it moved.", "Nice music, clean tables, solid {p}."],
    2: ["Good wifi and plenty of outlets for studying.", "Cheap drip refills got me through midterms.",
        "Packed between classes, but the staff keeps up.", "Great {p}, and they remembered my order.",
        "Hard to find a seat at noon.", "The student discount helps, and the {p} is good.",
        "Open late enough for a study group.", "My usual {p} before my 9 a.m. class.",
        "Loud at lunch, quiet in the evening.", "Friendly baristas, decent {p}."],
    3: ["Love the patio by the river with a {p}.", "Best view in town, and a great {p}.",
        "Busy on weekends, but the line moved fast.", "Clean, bright, and the {p} is the best in town.",
        "Brunch crowd on Saturday, worth the wait.", "Walked the river trail, then a {p} on the deck.",
        "Staff knew my order by the second visit.", "The {p} here beats the chains.",
        "Great place to sit and read.", "Dog friendly patio and a perfect {p}."],
}
OUTAGE_REVIEWS = [
    "Espresso machine was broken again. No lattes for over a week.",
    "Waited 20 minutes for a drip coffee because the line was so long.",
    "They said the espresso machine is still waiting on a part. Went somewhere else.",
    "Only drip and cold brew this week. Not why I come here.",
    "Staff were apologetic, but the machine has been down for days.",
    "No cappuccino, a long wait, and they ran out of croissants.",
    "Came for a latte, left with nothing. Third time this month.",
    "Still no espresso. The patio is nice, but I want my cappuccino.",
]
AFTER_OUTAGE = ["The machine is fixed and the latte is back. Glad to see it.",
                "Espresso is back. Took long enough, but it's good again."]
BREAK_REVIEWS = ["Quiet over Thanksgiving break, with short hours.",
                 "Half the pastry case was empty over break, but the coffee was fine."]
CHANNELS = ["app", "google", "comment card"]


def rand_day(lo, hi, avoid=()):
    while True:
        d = lo + dt.timedelta(days=RNG.randrange((hi - lo).days + 1))
        if d != THANKSGIVING and d not in avoid:
            return d


def product():
    return RNG.choice(["latte", "cold brew", "cappuccino", "croissant", "chai"])


reviews = []


def review(store, d, rating, text):
    reviews.append({"store": store, "date": d.isoformat(), "rating": rating,
                    "channel": RNG.choice(CHANNELS), "text": text.format(p=product())})


for sid, sname, *_ in STORES:
    for month in (9, 10, 11):
        lo = dt.date(2026, month, 1)
        hi = (dt.date(2026, month + 1, 1) if month < 12 else dt.date(2027, 1, 1)) - dt.timedelta(days=1)
        n = 7 if month < 11 else 4
        for text in RNG.sample(POS[sid], n):
            d = rand_day(lo, hi)
            if sid == 3 and month == 11 and within(d, OUTAGE):
                d = rand_day(lo, OUTAGE[0] - dt.timedelta(days=1))
            if sid == 2 and month == 11 and within(d, BREAK):
                d = rand_day(lo, BREAK[0] - dt.timedelta(days=1))
            review(sname, d, RNG.choice([4, 5, 5, 4, 3]), text)
for text in OUTAGE_REVIEWS:
    review("Riverside", rand_day(*OUTAGE), RNG.choice([1, 2, 2]), text)
for text in AFTER_OUTAGE:
    review("Riverside", rand_day(OUTAGE[1] + dt.timedelta(days=1), END), 4, text)
for text in BREAK_REVIEWS:
    review("Campus", rand_day(*BREAK), RNG.choice([3, 4]), text)
reviews.sort(key=lambda r: (r["date"], r["store"]))


# ------------------------------------------------------------ write the SQL Server script
def q(s):
    return "N'" + s.replace("'", "''") + "'"


sql = [
    "-- Riverbend demo database, for session 3's MCP demo. Made-up data only.",
    "-- Generated by make_data.py; edit that, not this file.",
    "--",
    "-- Run this in an empty database made for the demo (for example riverbend_demo),",
    "-- as a user who can create tables and views there. Then run sqlserver-reader.sql.",
    "-- Safe to run again: it drops and rebuilds its own objects.",
    "SET NOCOUNT ON;",
    "IF OBJECT_ID(N'dbo.v_store_sales_monthly', N'V') IS NOT NULL DROP VIEW dbo.v_store_sales_monthly;",
    "DROP TABLE IF EXISTS dbo.daily_sales, dbo.loyalty_members, dbo.products, dbo.stores;",
    "",
    "CREATE TABLE dbo.stores (",
    "    store_id      int          PRIMARY KEY,",
    "    store_name    nvarchar(40) NOT NULL,",
    "    street        nvarchar(60) NOT NULL,",
    "    manager_name  nvarchar(60) NOT NULL,   -- personal data: not in the view",
    "    manager_phone varchar(20)  NOT NULL    -- personal data: not in the view",
    ");",
    "CREATE TABLE dbo.products (",
    "    product_id   int          PRIMARY KEY,",
    "    product_name nvarchar(40) NOT NULL,",
    "    category     nvarchar(30) NOT NULL,",
    "    unit_price   decimal(6,2) NOT NULL",
    ");",
    "CREATE TABLE dbo.daily_sales (",
    "    sale_date  date NOT NULL,",
    "    store_id   int  NOT NULL REFERENCES dbo.stores (store_id),",
    "    product_id int  NOT NULL REFERENCES dbo.products (product_id),",
    "    units      int  NOT NULL,",
    "    CONSTRAINT pk_daily_sales PRIMARY KEY (sale_date, store_id, product_id)",
    ");",
    "-- Personal data the agent must never see. Nothing grants the reader any access to it.",
    "CREATE TABLE dbo.loyalty_members (",
    "    member_id     int           PRIMARY KEY,",
    "    full_name     nvarchar(80)  NOT NULL,",
    "    email         nvarchar(120) NOT NULL,",
    "    phone         varchar(20)   NOT NULL,",
    "    home_store_id int           NOT NULL REFERENCES dbo.stores (store_id),",
    "    joined        date          NOT NULL",
    ");",
    "",
]
sql.append("INSERT INTO dbo.stores VALUES")
sql.append(",\n".join("    (%d, %s, %s, %s, '%s')" % (i, q(n), q(st), q(m), ph) for i, n, st, m, ph in STORES) + ";")
sql.append("INSERT INTO dbo.products VALUES")
sql.append(",\n".join("    (%d, %s, %s, %.2f)" % (i, q(n), q(c), pr) for i, n, c, pr, _ in PRODUCTS) + ";")
sql.append("INSERT INTO dbo.loyalty_members VALUES")
sql.append(",\n".join("    (%d, %s, %s, '%s', %d, '%s')" % (i, q(n), q(e), ph, hs, j.isoformat())
                      for i, n, e, ph, hs, j in members) + ";")
for k in range(0, len(sales), 500):
    chunk = sales[k:k + 500]
    sql.append("INSERT INTO dbo.daily_sales (sale_date, store_id, product_id, units) VALUES")
    sql.append(",\n".join("    ('%s', %d, %d, %d)" % (d.isoformat(), s, p, u) for d, s, p, u in chunk) + ";")
sql += [
    "GO",
    "",
    "-- The one thing the agent may read. It joins the three sales tables, so the agent never",
    "-- needs to, and it leaves out every column with personal data.",
    "CREATE VIEW dbo.v_store_sales_monthly AS",
    "SELECT st.store_name                        AS store,",
    "       CONVERT(char(7), d.sale_date, 126)   AS sales_month,   -- '2026-11'",
    "       p.product_name                       AS product,",
    "       p.category                           AS category,",
    "       SUM(d.units)                         AS units,",
    "       CAST(SUM(d.units * p.unit_price) AS decimal(10,2)) AS revenue",
    "FROM dbo.daily_sales d",
    "JOIN dbo.stores   st ON st.store_id  = d.store_id",
    "JOIN dbo.products p  ON p.product_id = d.product_id",
    "GROUP BY st.store_name, CONVERT(char(7), d.sale_date, 126), p.product_name, p.category;",
    "GO",
    "",
    "SELECT COUNT(*) AS daily_sales_rows FROM dbo.daily_sales;",
    "SELECT COUNT(*) AS view_rows FROM dbo.v_store_sales_monthly;",
]

# ------------------------------------------------------------ write the mongosh script
def js_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


js = [
    "// Riverbend customer reviews, for session 3's MCP demo. Made-up data only.",
    "// Generated by make_data.py; edit that, not this file.",
    "//",
    "// Run with mongosh, as a user who can write to the riverbend database:",
    "//   mongosh \"<your connection string>\" mongo-setup.js",
    "// Then run mongo-reader.js. Safe to run again: it replaces the reviews collection.",
    "const rb = db.getSiblingDB(\"riverbend\");",
    "rb.reviews.drop();",
    "rb.reviews.insertMany([",
]
js.append(",\n".join("  { store: %s, date: %s, rating: %d, channel: %s, text: %s }"
                     % (js_str(r["store"]), js_str(r["date"]), r["rating"], js_str(r["channel"]),
                        js_str(r["text"])) for r in reviews))
js += [
    "]);",
    "rb.reviews.createIndex({ store: 1, date: 1 });",
    "print(\"riverbend.reviews: \" + rb.reviews.countDocuments() + \" documents\");",
]

for name, lines in (("sqlserver-setup.sql", sql), ("mongo-setup.js", js)):
    body = "\n".join(lines) + "\n"
    if chr(0x2014) in body or chr(0x2013) in body:
        raise SystemExit("dash found in " + name)
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    print("wrote", name)

# ------------------------------------------------------------ what the demo should find
rev = {}
for d, s, p, u in sales:
    price = PRODUCTS[p - 1][3]
    key = (STORES[s - 1][1], d.month)
    rev[key] = rev.get(key, 0) + u * price
print("\nrevenue by store and month (the demo's expected answer):")
for sid, sname, *_ in STORES:
    o, n = rev[(sname, 10)], rev[(sname, 11)]
    print("  %-9s Sep %8.2f  Oct %8.2f  Nov %8.2f  Nov vs Oct %+5.1f%%"
          % (sname, rev[(sname, 9)], o, n, (n - o) / o * 100))
print("rows: daily_sales %d, view %d, loyalty_members %d, reviews %d"
      % (len(sales), 3 * 3 * len(PRODUCTS), len(members), len(reviews)))
