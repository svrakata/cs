"""
LESSON 5 — Joining two tables together
=======================================

Run me:   uv run python lessons/05_joining_tables.py

Lesson 4 ended with a frustration: the answers were about movie 318 and movie
858, and you have no idea what those films are. The titles live in a DIFFERENT
file.

    ratings.csv  ->  userId, movieId, rating, timestamp
    movies.csv   ->  movieId, title, genres

Both have movieId. That shared column is the bridge. Joining is how you cross it.
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data" / "ml-latest-small"
ratings = pd.read_csv(DATA / "ratings.csv")
movies = pd.read_csv(DATA / "movies.csv")
tags = pd.read_csv(DATA / "tags.csv")


# ---------------------------------------------------------------------------
# 1. A tiny example first, so you can see every row
# ---------------------------------------------------------------------------
orders = pd.DataFrame(
    {"order_id": [1, 2, 3, 4], "customer_id": [10, 20, 10, 99], "total": [50, 30, 20, 75]}
)
customers = pd.DataFrame({"customer_id": [10, 20, 30], "name": ["Ada", "Grace", "Alan"]})

print("orders:")
print(orders)
print("\ncustomers:")
print(customers)

joined = orders.merge(customers, on="customer_id")
print("\norders.merge(customers, on='customer_id'):")
print(joined)

# Look at what happened:
#   - each order picked up the matching customer's name
#   - customer 30 (Alan) vanished — he has no orders
#   - order 4 (customer 99) vanished — that customer is not in the table
#
# By default merge keeps ONLY rows that matched on both sides. That silent
# disappearance is the thing to watch for.


# ---------------------------------------------------------------------------
# 2. how="left" — keep everything on the left
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("how='left' keeps every row of the left table")
print("=" * 70)

left_joined = orders.merge(customers, on="customer_id", how="left")
print(left_joined)

# Now order 4 survives, with NaN for the name we could not find.
# This is usually what you want: "add info to my table, but do not lose rows."

# The four kinds:
#   how="inner"  (default)  only rows matching in BOTH
#   how="left"              all rows of the left table
#   how="right"             all rows of the right table
#   how="outer"             everything from both sides

print("\ncount of rows for each kind of join:")
for how in ["inner", "left", "right", "outer"]:
    print(f"  how={how:6} -> {len(orders.merge(customers, on='customer_id', how=how))} rows")


# ---------------------------------------------------------------------------
# 3. Doing it for real
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Attaching titles to ratings")
print("=" * 70)

print(f"\nbefore: ratings has {len(ratings)} rows, columns {list(ratings.columns)}")

df = ratings.merge(movies, on="movieId", how="left")

print(f"after:  df has {len(df)} rows, columns {list(df.columns)}")
print("\n", df.head())

# ALWAYS check the row count after a merge. If it grew, you have duplicate keys
# on the right side. If it shrank, you lost rows to a failed match. Here it
# stayed at 100,836, which is exactly what should happen.

print("\nany ratings whose movie was missing from movies.csv?")
print("  rows with no title:", df["title"].isna().sum())


# ---------------------------------------------------------------------------
# 4. Now lesson 4's question, answered properly
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("The best movies — with names this time")
print("=" * 70)

stats = df.groupby("title").agg(
    n_ratings=("rating", "count"),
    avg_rating=("rating", "mean"),
)

print("\nmost rated:")
print(stats.sort_values("n_ratings", ascending=False).head(10).round(2))

print("\nbest rated, among movies with 50+ ratings:")
popular = stats[stats["n_ratings"] >= 50]
print(popular.sort_values("avg_rating", ascending=False).head(10).round(2))

# There it is. A real answer to a real question, in about four lines of pandas.


# ---------------------------------------------------------------------------
# 5. When the key columns have different names
# ---------------------------------------------------------------------------
# If the shared column is called something different on each side, say so:
#
#     left.merge(right, left_on="movie_id", right_on="id")
#
# And if BOTH tables have a column with the same name that you are NOT joining
# on, pandas adds _x and _y suffixes so they do not collide:

both = ratings.merge(tags, on=["userId", "movieId"], how="inner")
print("\n" + "=" * 70)
print("Merging on TWO columns at once (a rating AND a tag by the same user)")
print("=" * 70)
print(f"\n{len(both)} rows where the same user both rated and tagged a movie")
print(both.head()[["userId", "movieId", "rating", "tag"]])
print("\nnote the _x / _y columns — both tables had a 'timestamp':")
print("  ", [c for c in both.columns if "timestamp" in c])


# ---------------------------------------------------------------------------
# 6. Stacking tables instead of joining them
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("pd.concat — gluing tables end to end")
print("=" * 70)

# merge adds COLUMNS side by side. concat adds ROWS end to end.
# Use it when you have the same table split across files (jan.csv, feb.csv...).

first_half = ratings.head(3)
second_half = ratings.tail(3)
stacked = pd.concat([first_half, second_half], ignore_index=True)
print(stacked)


# ===========================================================================
# YOUR TURN
# ===========================================================================
print("\n" + "=" * 70)
print("YOUR TURN")
print("=" * 70)

# `df` already holds ratings joined with movie titles and genres.

# 1. Merge `tags` with `movies` so each tag has a movie title next to it.
pass

# 2. What are the 10 WORST rated movies with at least 50 ratings?
#    (hint: same as the good list, but ascending=True)
pass

# 3. How many ratings does each movie have, sorted low to high? Print the
#    first 10. What does that tell you about most movies in this dataset?
pass

# 4. Find every rating for the movie "Toy Story (1995)" and print its average.
pass

# 5. Build a table of the average rating per movie, then merge it back onto
#    `movies` so you have title, genres AND average rating in one table.
#    (hint: groupby(...).mean().reset_index(), then merge on movieId)
pass

# 6. Using the table from #5, what is the highest-rated Horror movie with at
#    least 20 ratings?
pass
