"""
LESSON 4 — Grouping (this is the one that makes pandas worth learning)
=======================================================================

Run me:   uv run python lessons/04_grouping_and_summarising.py

So far you have looked at whole columns: "what is the average rating?"

The real question is almost always a PER-SOMETHING question:
    average rating PER MOVIE
    number of ratings PER USER
    total revenue PER MONTH

That is groupby. The pattern has a name — split / apply / combine:

    SPLIT   the table into one pile per movie
    APPLY   a calculation to each pile (average, count, sum...)
    COMBINE the answers back into one small result table
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data" / "ml-latest-small"
ratings = pd.read_csv(DATA / "ratings.csv")
movies = pd.read_csv(DATA / "movies.csv")


# ---------------------------------------------------------------------------
# 1. The simplest possible groupby
# ---------------------------------------------------------------------------
# Read this out loud as an English sentence, right to left:
#   "the mean, of the rating column, grouped by movieId"

avg_per_movie = ratings.groupby("movieId")["rating"].mean()

print("average rating for each movie:")
print(avg_per_movie.head())

# What came back is a Series. The movieId became the INDEX (the labels down
# the left), and the averages are the values.

print("\nhow many movies got an average?", len(avg_per_movie))


# ---------------------------------------------------------------------------
# 2. Swapping in a different calculation
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("The same shape, different calculation")
print("=" * 70)

print("\n.count() — how many ratings each movie got:")
print(ratings.groupby("movieId")["rating"].count().head())

print("\n.max() — the highest rating each movie received:")
print(ratings.groupby("movieId")["rating"].max().head())

# The ones you will actually use:
#   .mean()   average          .sum()    total
#   .count()  how many         .size()   how many (including missing)
#   .min()    smallest         .max()    largest
#   .median() middle value     .std()    spread
#   .nunique() how many different values


# ---------------------------------------------------------------------------
# 3. Several calculations at once with .agg()
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Asking for several things at once")
print("=" * 70)

stats = ratings.groupby("movieId")["rating"].agg(["count", "mean", "std"])
print("\ncount, mean and std together:")
print(stats.head())

# Nicer: name the output columns yourself.
# The pattern is    new_name = ("column to use", "what to do to it")
stats = ratings.groupby("movieId").agg(
    n_ratings=("rating", "count"),
    avg_rating=("rating", "mean"),
    first_rated=("timestamp", "min"),
)
print("\nwith names I chose:")
print(stats.head())


# ---------------------------------------------------------------------------
# 4. Sorting the result — where the answers appear
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Now actually answer something")
print("=" * 70)

print("\nthe 10 most-rated movies (by id — we get titles in lesson 5):")
print(stats.sort_values("n_ratings", ascending=False).head(10))

print("\nthe 10 highest-rated movies:")
print(stats.sort_values("avg_rating", ascending=False).head(10))

# Look hard at that second table. Every single one has an average of 5.0 and
# exactly ONE rating. That is not a list of great movies, it is a list of
# movies one person liked. This is the most common mistake in data analysis:
# an average over a tiny sample means nothing.


# ---------------------------------------------------------------------------
# 5. Filtering the result to fix that
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Same question, but only movies with enough ratings to trust")
print("=" * 70)

popular = stats[stats["n_ratings"] >= 50]
print(f"\n{len(popular)} movies have 50+ ratings (out of {len(stats)})")
print("\nthe genuinely best-rated:")
print(popular.sort_values("avg_rating", ascending=False).head(10).round(2))

# That is a believable list. Note that the filter happened AFTER the groupby —
# a groupby result is just another DataFrame, so everything from lesson 2 works.


# ---------------------------------------------------------------------------
# 6. Grouping by more than one thing
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Grouping by two columns")
print("=" * 70)

ratings["rated_at"] = pd.to_datetime(ratings["timestamp"], unit="s")
ratings["year"] = ratings["rated_at"].dt.year
ratings["month"] = ratings["rated_at"].dt.month

per_year_month = ratings.groupby(["year", "month"])["rating"].agg(["count", "mean"])
print("\nratings per year AND month:")
print(per_year_month.head(12).round(2))

# Two group columns gives you a two-level index. To flatten it back into
# ordinary columns, use .reset_index():
flat = per_year_month.reset_index()
print("\nthe same thing, flattened with .reset_index():")
print(flat.head().round(2))


# ---------------------------------------------------------------------------
# 7. A real question, start to finish
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Are heavy raters harsher than casual ones?")
print("=" * 70)

per_user = ratings.groupby("userId")["rating"].agg(["count", "mean"])

# Split users into four equally-sized groups by how much they rate.
per_user["activity"] = pd.qcut(
    per_user["count"], q=4, labels=["light", "medium", "heavy", "obsessive"]
)

answer = per_user.groupby("activity", observed=True).agg(
    users=("mean", "size"),
    avg_rating_given=("mean", "mean"),
    avg_n_ratings=("count", "mean"),
)
print(answer.round(2))
print("\nThat is a groupby ON the result of a groupby. Completely normal.")


# ===========================================================================
# YOUR TURN
# ===========================================================================
print("\n" + "=" * 70)
print("YOUR TURN")
print("=" * 70)

# 1. How many ratings did each user give?
#    (hint: groupby("userId")["rating"].count())
pass

# 2. Which userId gave the MOST ratings? How many?
#    (hint: sort the answer to #1 descending, take .head(1))
pass

# 3. What is the average rating given by each user? Who is the harshest critic
#    among users who rated at least 100 movies?
pass

# 4. Using .agg(), build a table per user with: how many ratings they gave,
#    their average rating, and their highest rating.
pass

# 5. What is the average rating in each YEAR?
#    (the "year" column already exists)
pass

# 6. Which hour of the day gets the highest average rating?
#    (hint: make an "hour" column with .dt.hour first, then group by it)
pass
