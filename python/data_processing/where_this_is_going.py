"""Where this is going — a finished analysis.

Run it now to see what pandas looks like when you know it. Do not worry about
understanding it yet; every line here is covered by lessons 1 to 5. Come back
after lesson 5 and it will read like plain English.

    uv run python where_this_is_going.py
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data" / "ml-latest-small"

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)


def section(title: str) -> None:
    print(f"\n{'=' * 70}\n{title}\n{'=' * 70}")


# --- Load -------------------------------------------------------------------
ratings = pd.read_csv(DATA / "ratings.csv")
movies = pd.read_csv(DATA / "movies.csv")
tags = pd.read_csv(DATA / "tags.csv")

section("What am I even looking at?")
print(ratings.info())
print(ratings.head())
print(f"\n{ratings['userId'].nunique()} users rated {ratings['movieId'].nunique()} movies")

# --- Clean ------------------------------------------------------------------
# Unix timestamps are useless as ints. Make them real datetimes.
ratings["rated_at"] = pd.to_datetime(ratings["timestamp"], unit="s")

# Titles carry the year inside them: "Toy Story (1995)". Split it out.
movies["year"] = movies["title"].str.extract(r"\((\d{4})\)$").astype("Int64")
movies["clean_title"] = movies["title"].str.replace(r"\s*\(\d{4}\)$", "", regex=True)

section("Extracted the year out of the title string")
print(movies[["clean_title", "year", "genres"]].head())
print(f"\nmovies with no parseable year: {movies['year'].isna().sum()}")

# --- Join -------------------------------------------------------------------
df = ratings.merge(movies, on="movieId", how="left")

section("Most-rated movies (popularity != quality)")
print(
    df.groupby("clean_title")
    .agg(n_ratings=("rating", "size"), avg=("rating", "mean"))
    .sort_values("n_ratings", ascending=False)
    .head(10)
    .round(2)
)

section("Best rated, but only among movies with >= 50 ratings")
# The filter matters: without it the top of the list is junk rated once by one person.
stats = df.groupby("clean_title").agg(n=("rating", "size"), avg=("rating", "mean"))
print(stats.query("n >= 50").sort_values("avg", ascending=False).head(10).round(2))

# --- Explode: one row per (movie, genre) ------------------------------------
genres = movies.assign(genre=movies["genres"].str.split("|")).explode("genre")

section("Ratings per genre")
by_genre = (
    ratings.merge(genres[["movieId", "genre"]], on="movieId")
    .groupby("genre")["rating"]
    .agg(["size", "mean"])
    .sort_values("mean", ascending=False)
)
print(by_genre.round(2))

# --- Time series ------------------------------------------------------------
section("Rating volume per year")
print(ratings.set_index("rated_at").resample("YE").size().tail(10))

# --- Pivot ------------------------------------------------------------------
section("Average rating by genre per decade (pivot table)")
g = ratings.merge(genres[["movieId", "genre", "year"]], on="movieId").dropna(subset=["year"])
g["decade"] = (g["year"] // 10 * 10).astype("Int64")
pivot = g.pivot_table(index="genre", columns="decade", values="rating", aggfunc="mean")
print(pivot.loc[:, 1970:].round(2))

# --- A taste of the ML direction --------------------------------------------
section("Which users are harsh critics?")
user_bias = ratings.groupby("userId")["rating"].agg(["size", "mean"])
harsh = user_bias.query("size >= 100").sort_values("mean")
print("harshest:\n", harsh.head(5).round(2))
print("\nmost generous:\n", harsh.tail(5).round(2))
# Subtracting this per-user bias is literally step one of a recommender system.
