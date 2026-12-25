# pandas, from zero

A learning station, not a task list. Work through the lessons in order.

```bash
uv run python lessons/01_what_is_a_dataframe.py
```

Each lesson is a file you **read top to bottom while it prints**, then edit.
The comments explain what is happening and why. At the bottom of every file is
a `YOUR TURN` section with `pass` placeholders — replace them with real code and
re-run the file. That is the actual practice.

Nothing here can break. If you wreck a file, the data is untouched and you can
always look at what the lesson did above your own code.

## The lessons

| # | file | what you learn |
|---|---|---|
| 1 | `01_what_is_a_dataframe.py` | tables, columns, loading a CSV, first look |
| 2 | `02_picking_rows_and_columns.py` | selecting and filtering — the core skill |
| 3 | `03_making_new_columns.py` | new columns, dates, text extraction, missing values |
| 4 | `04_grouping_and_summarising.py` | groupby — per-movie, per-user, per-month answers |
| 5 | `05_joining_tables.py` | merging two tables on a shared column |

More lessons (reshaping, plotting, time series) once these five feel easy.

- `cheatsheet.md` — one page, everything above, for when you forget the syntax
- `where_this_is_going.py` — a finished analysis using all five lessons at once.
  Run it now to see the destination; it will make sense by lesson 5.
- `exercises_for_later.md` — harder open-ended problems. Ignore until lesson 5.

## Data

| path | size | what |
|---|---|---|
| `data/ml-latest-small/` | 100k ratings | MovieLens — small, clean, friendly. All lessons use this. |
| `data/yellow_tripdata_2024-01.parquet` | 2.96M rows | NYC taxi — big and genuinely messy. For later. |

Sources: [GroupLens](https://grouplens.org/datasets/movielens/) ·
[NYC TLC](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

`data/` is gitignored — re-fetch it any time with `./fetch_data.sh`.
