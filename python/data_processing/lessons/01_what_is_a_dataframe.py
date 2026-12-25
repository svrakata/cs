"""
LESSON 1 — What is a DataFrame?
================================

Run me:   uv run python lessons/01_what_is_a_dataframe.py

A DataFrame is a spreadsheet that lives in a variable.

It has rows, it has named columns, and every column has a type (numbers, text,
dates). That is the whole idea. Everything else in pandas is just ways to ask
questions about that table.

There is a second thing called a Series. A Series is ONE column on its own.
When you pull a single column out of a DataFrame, you get a Series.

    DataFrame  =  the whole spreadsheet
    Series     =  a single column of it
"""

import pandas as pd  # everyone writes "as pd". Just do it too.

# ---------------------------------------------------------------------------
# 1. Making a tiny DataFrame by hand
# ---------------------------------------------------------------------------
# Usually you load data from a file, but building one by hand once makes it
# obvious that there is no magic here. It is a dict of columns.

people = pd.DataFrame(
    {
        "name": ["Ada", "Grace", "Alan", "Katherine"],
        "born": [1815, 1906, 1912, 1918],
        "field": ["math", "computing", "computing", "math"],
    }
)

print("A DataFrame I built by hand:")
print(people)

# Notice the numbers 0,1,2,3 down the left side. You did not create those.
# That is the INDEX — pandas labels every row. By default it just counts.

print("\nOne column on its own (this is a Series):")
print(people["name"])

print("\nThe type of each of those things:")
print("  people        ->", type(people))
print("  people['name']->", type(people["name"]))


# ---------------------------------------------------------------------------
# 2. Loading a real file
# ---------------------------------------------------------------------------
# Real work starts with read_csv. The path is relative to where you RUN the
# command, so we build an absolute path from this file's own location to be safe.

from pathlib import Path

DATA = Path(__file__).parent.parent / "data" / "ml-latest-small"

movies = pd.read_csv(DATA / "movies.csv")

print("\n" + "=" * 70)
print("Loaded movies.csv")
print("=" * 70)

# The four things you ALWAYS do to a table you have never seen before:

# (a) look at the first few rows
print("\n--- .head() shows the first 5 rows ---")
print(movies.head())

# (b) how big is it?  -> (rows, columns)
print("\n--- .shape ---")
print(movies.shape)
print(f"That means {movies.shape[0]} rows and {movies.shape[1]} columns.")

# (c) what are the columns called?
print("\n--- .columns ---")
print(list(movies.columns))

# (d) what type is each column, and are any values missing?
print("\n--- .info() ---")
movies.info()

# In that .info() output:
#   object / str  = text
#   int64         = whole numbers
#   float64       = decimal numbers
#   "non-null"    = how many rows actually have a value there


# ---------------------------------------------------------------------------
# 3. A quick statistical summary
# ---------------------------------------------------------------------------
ratings = pd.read_csv(DATA / "ratings.csv")

print("\n" + "=" * 70)
print("ratings.csv — .describe() summarises every numeric column")
print("=" * 70)
print(ratings.describe())

# Read that table like this:
#   count = how many values
#   mean  = average
#   std   = spread (how much values wander from the average)
#   min   = smallest
#   25%   = a quarter of values are below this
#   50%   = the middle value (median)
#   75%   = three quarters are below this
#   max   = largest
#
# Look at the "rating" column. min 0.5, max 5.0, mean about 3.5.
# So people rate generously — the midpoint of the scale would be 2.75.


# ---------------------------------------------------------------------------
# 4. Peeking at a single column
# ---------------------------------------------------------------------------
print("\n--- just the rating column ---")
print(ratings["rating"].head())

print("\n--- some quick questions about that one column ---")
print("average rating :", ratings["rating"].mean())
print("highest        :", ratings["rating"].max())
print("lowest         :", ratings["rating"].min())
print("how many       :", ratings["rating"].count())
print("how many unique:", ratings["rating"].nunique())

print("\n--- count of each distinct value (value_counts is your best friend) ---")
print(ratings["rating"].value_counts())

# value_counts sorts by frequency by default. Add .sort_index() to sort by the
# rating value itself instead, which reads better here:
print("\n--- same thing, sorted by rating instead of by count ---")
print(ratings["rating"].value_counts().sort_index())


# ===========================================================================
# YOUR TURN
# ===========================================================================
# Delete the `pass` lines and write the code. Re-run the file to check.
#
# The `tags.csv` file is loaded for you:

tags = pd.read_csv(DATA / "tags.csv")

print("\n" + "=" * 70)
print("YOUR TURN")
print("=" * 70)

# 1. Print the first 5 rows of `tags`.
pass

# 2. How many rows and columns does `tags` have?
pass

# 3. Print the list of its column names.
pass

# 4. Print the 10 most common values in its "tag" column.
#    (hint: value_counts() then .head(10))
pass

# 5. How many DIFFERENT users appear in tags?
#    (hint: the "userId" column, and .nunique())
pass
