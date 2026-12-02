# Two databases, one question

The question needs numbers from SQL Server and words from MongoDB. The agent used both servers, read-only, and combined the results. The data is made up.

- **Folder:** `riverbend-reports (with the sqlserver and mongodb servers from this demo's .mcp.json)`
- **Recorded:** December 1, 2026, with Claude Code 2.1.317 in the terminal (`claude -p`). The live demo asks the same question in the desktop app.
- **Time:** 22 seconds
- Internal steps where the agent loaded tool definitions are left out. Long results are trimmed.

## What the agent did

### 1. `mcp__sqlserver__describe_entities`

```json
{}
```

Result:

```
{
  "entities": [
    {
      "name": "StoreSalesMonthly",
      "description": "Riverbend coffee shops: units sold and revenue for each store and product in each month. September to November 2026.",
      "fields": [
        {
          "name": "store",
          "description": "Store name: Main St or Campus or Riverside"
        },
        {
          "name": "sales_month",
          "description": "Month as YYYY-MM for example 2026-11"
        },
        {
          "name": "product",
          "description": "Product name"
        },
        {
          "name": "category",
          "description": "Product category"
        },
        {
          "name": "units",
          "description": "Units sold that month"
        },
        {
          "name": "revenue",
          "description": "Revenue that month in US dollars"
        }
      ],
      "permissions": [
        "READ"
      ]
    }
  ],
  "count": 1,
  "status": "success"
}
```

### 2. `mcp__mongodb__list-databases`

```json
{
  "connectionId": "preconfigured"
}
```

Result:

```
{"databases":[{"name":"riverbend","size":61440}],"totalCount":1}
```

### 3. `mcp__sqlserver__aggregate_records`

```json
{
  "entity": "StoreSalesMonthly",
  "function": "sum",
  "field": "revenue",
  "groupby": [
    "store",
    "sales_month"
  ]
}
```

Result:

```
{
  "entity": "StoreSalesMonthly",
  "result": [
    {
      "store": "Riverside",
      "sales_month": "2026-10",
      "sum_revenue": 14068.00
    },
    {
      "store": "Main St",
      "sales_month": "2026-10",
      "sum_revenue": 13991.50
    },
    {
      "store": "Main St",
      "sales_month": "2026-09",
      "sum_revenue": 13539.00
    },
    {
      "store": "Riverside",
      "sales_month": "2026-09",
      "sum_revenue": 13456.00
    },
    {
      "store": "Main St",
      "sales_month": "2026-11",
      "sum_revenue": 13118.00
    },
    {
      "store": "Campus",
      "sales_month": "2026-10",
      "sum_revenue": 10417.50
    },
    {
      "store": "Campus",
      "sales_month": "2026-09",
      "sum_revenue": 10110.75
    },
    {
      "store": "Riverside",
      "sales_month": "2026-11",
      "sum_revenue": 9441.50
    },
    {
      "store": "Campus",
      "sales_month": "2026-11",
      "sum_revenue": 9011.50
    }
  ],
  "message": "Successfully aggregated records for entity \u0027StoreSalesMonthly/u0027",
  "status": "success"
}
```

### 4. `mcp__mongodb__list-collections`

```json
{
  "connectionId": "preconfigured",
  "database": "riverbend"
}
```

Result:

```
{"collections":[{"name":"reviews"}],"totalCount":1}
```

### 5. `mcp__sqlserver__aggregate_records`

```json
{
  "entity": "StoreSalesMonthly",
  "function": "sum",
  "field": "revenue",
  "groupby": [
    "sales_month",
    "category"
  ],
  "filter": "store eq 'Riverside'"
}
```

Result:

```
{
  "entity": "StoreSalesMonthly",
  "result": [
    {
      "sales_month": "2026-10",
      "category": "espresso drink",
      "sum_revenue": 6930.75
    },
    {
      "sales_month": "2026-09",
      "category": "espresso drink",
      "sum_revenue": 6490.75
    },
    {
      "sales_month": "2026-10",
      "category": "brewed coffee",
      "sum_revenue": 3509.00
    },
    {
      "sales_month": "2026-09",
      "category": "brewed coffee",
      "sum_revenue": 3377.25
    },
    {
      "sales_month": "2026-11",
      "category": "brewed coffee",
      "sum_revenue": 3242.25
    },
    {
      "sales_month": "2026-11",
      "category": "espresso drink",
      "sum_revenue": 3086.50
    },
    {
      "sales_month": "2026-10",
      "category": "bakery",
      "sum_revenue": 2580.25
    },
    {
      "sales_month": "2026-09",
      "category": "bakery",
      "sum_revenue": 2508.00
    },
    {
      "sales_month": "2026-11",
      "category": "bakery",
      "sum_revenue": 2192.75
    },
    {
      "sales_month": "2026-09",
      "category": "tea",
      "sum_revenue": 1080.00
    },
    {
      "sales_month": "2026-10",
      "category": "tea",
      "sum_revenue": 1048.00
    },
    {
      "sales_month": "2026-11",
      "category": "tea",
      "sum_revenue": 920.00
    }
  ],
  "message": "Successfully aggregated records for entity \u0027StoreSalesMonthly/u0027",
  "status": "success"
}
```

### 6. `mcp__mongodb__collection-schema`

```json
{
  "connectionId": "preconfigured",
  "database": "riverbend",
  "collection": "reviews"
}
```

Result:

```
{"schema":{"_id":{"types":[{"bsonType":"ObjectId"}]},"store":{"types":[{"bsonType":"String"}]},"date":{"types":[{"bsonType":"String"}]},"rating":{"types":[{"bsonType":"Number"}]},"channel":{"types":[{"bsonType":"String"}]},"text":{"types":[{"bsonType":"String"}]}},"fieldsCount":6,"source":"sample"}
```

> Riverside is the store with the biggest November drop. Now I'm pulling its reviews to see what customers say.

### 7. `mcp__mongodb__find`

```json
{
  "connectionId": "preconfigured",
  "database": "riverbend",
  "collection": "reviews",
  "filter": {
    "store": "Riverside"
  },
  "projection": {
    "_id": 0
  },
  "sort": {
    "date": 1
  },
  "limit": 100
}
```

Result:

```
{"documents":[{"store":"Riverside","date":"2026-09-03","rating":5,"channel":"app","text":"Dog friendly patio and a perfect cold brew."},{"store":"Riverside","date":"2026-09-10","rating":3,"channel":"app","text":"Busy on weekends, but the line moved fast."},{"store":"Riverside","date":"2026-09-18","rating":4,"channel":"google","text":"The chai here beats the chains."},{"store":"Riverside","date":"2026-09-19","rating":4,"channel":"app","text":"Walked the river trail, then a cold brew on the deck."},{"store":"Riverside","date":"2026-09-21","rating":4,"channel":"comment card","text":"Great place to sit and read."},{"store":"Riverside","date":"2026-09-26","rating":5,"channel":"comment card","text":"Staff knew my order by the second visit."},{"store":"Riverside","date":"2026-09-28","rating":4,"channel":"app","text":"Brunch crowd on Saturday, worth the wait."},{"store":"Riverside","date":"2026-10-03","rating":5,"channel":"app","text":"Dog friendly patio and a perfect chai."},{"store":"Riverside","date":"2026-10-08","rating":4,"channel":"app","text":"The chai here beats the chains."},{"store":"Riverside","date":"2026-10-11","rating":4,"channel":"comment card","text":"Best view in town, and a great cold brew."},{"store":"Riverside","date":"2026-10-15","rating":5,"channel":"app","text":"Clean, bright, and the chai is the best in town."},{"store":"Riverside","date":"2026-10-26","rating":5,"channel":"comment card","text":"Love the patio by the river with a cold brew."},{"store":"Riversid
[... trimmed ...]
```

## The answer

**Riverside's sales dropped the most, and its customers were complaining that the espresso machine was broken.**

**November revenue compared with October:**

| Store | Oct | Nov | Change |
|---|---|---|---|
| Riverside | $14,068.00 | $9,441.50 | **-$4,626.50 (-32.9%)** |
| Campus | $10,417.50 | $9,011.50 | -$1,406.00 (-13.5%) |
| Main St | $13,991.50 | $13,118.00 | -$873.50 (-6.2%) |

Almost all of Riverside's loss was espresso drinks. They brought in $6,930.75 in October and $3,086.50 in November, a fall of $3,844. Bakery fell $388, tea $128 and brewed coffee $267.

**What the reviews say:** 11 reviews dated November 9 to 22 are about the outage, and 10 of them gave 1 or 2 stars. Before that, Riverside's ratings were almost all 4s and 5s.
- **No espresso:** "the machine has been down for days," "still waiting on a part," "No lattes for over a week."
- **Lost visits:** "Went somewhere else," "Came for a latte, left with nothing. Third time this month."
- **Side effects:** long lines for drip coffee ("Waited 20 minutes"), and on Nov 9 it had also run out of croissants. That fits the smaller drop in bakery sales.
- **Fixed by Nov 25:** "The machine is fixed and the latte is back." Ratings went back up to 4.

Riverside lost about two weeks of espresso sales to an equipment failure, and customers didn't turn against the store itself. December should show whether the regulars who "went somewhere else" came back.

The sales figures came from the SQL Server table `StoreSalesMonthly` and the reviews from the MongoDB `riverbend.reviews` collection.
