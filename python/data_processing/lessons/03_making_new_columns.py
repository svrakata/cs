"""
LESSON 3 — Making new columns, and fixing messy ones
=====================================================

Run me:   uv run python lessons/03_making_new_columns.py

Real data never arrives in the shape you need. Dates show up as meaningless
numbers, useful facts are buried inside text, and values go missing.

This lesson is about repairing that.
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data" / "ml-latest-small"
movies = pd.read_csv(DATA / "movies.csv")
ratings = pd.read_csv(DATA / "ratings.csv")


# ---------------------------------------------------------------------------
# 1. Creating a column
# ---------------------------------------------------------------------------
# Assign to a column name that does not exist yet, and it gets created.
# If you do maths on a column, it applies to EVERY row at once. No loop needed.

ratings["rating_out_of_100"] = ratings["rating"] * 20

print("a brand new column, computed from an existing one:")
print(ratings[["rating", "rating_out_of_100"]].head())

# That "no loop needed" part is the whole point of pandas. In plain Python you
# would write a for-loop over 100,000 rows. Here it is one line, and it runs
# far faster because pandas does the loop in C under the hood.


# ---------------------------------------------------------------------------
# 2. Fixing timestamps
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Turning a number into a real date")
print("=" * 70)

print("\nthe raw timestamp column is unreadable:")
print(ratings["timestamp"].head(3))

# That number is "seconds since 1 Jan 1970" — a Unix timestamp. Very common.
ratings["rated_at"] = pd.to_datetime(ratings["timestamp"], unit="s")

print("\nafter pd.to_datetime:")
print(ratings[["timestamp", "rated_at"]].head(3))

# Once a column is a real datetime, .dt unlocks all the date parts:
ratings["year"] = ratings["rated_at"].dt.year
ratings["month"] = ratings["rated_at"].dt.month
ratings["day_name"] = ratings["rated_at"].dt.day_name()
ratings["hour"] = ratings["rated_at"].dt.hour

print("\nthe date broken into useful pieces:")
print(ratings[["rated_at", "year", "month", "day_name", "hour"]].head())

print("\nwhich weekday do people rate movies on?")
print(ratings["day_name"].value_counts())

# Note the pattern:  .str for text columns,  .dt for date columns.


# ---------------------------------------------------------------------------
# 3. Pulling facts out of text
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Getting the year out of 'Toy Story (1995)'")
print("=" * 70)

# The release year is trapped inside the title. .str.extract() pulls it out
# using a regular expression. The part in ( ) is what gets captured.
#
#     \(    a literal opening bracket
#     (     start capturing
#     \d{4} exactly four digits
#     )     stop capturing
#     \)    a literal closing bracket
#     $     at the very end of the string

movies["year"] = movies["title"].str.extract(r"\((\d{4})\)$")

print("\nextracted, but look at the type:")
print(movies[["title", "year"]].head(3))
print("dtype:", movies["year"].dtype, "  <- it is TEXT, not a number")

# Convert it. "Int64" with a capital I is pandas' integer type that allows
# missing values; plain int64 cannot hold them and would error here.
movies["year"] = movies["year"].astype("Int64")
print("after .astype('Int64'):", movies["year"].dtype)

# And strip the year back out of the title so it reads cleanly:
movies["clean_title"] = movies["title"].str.replace(r"\s*\(\d{4}\)$", "", regex=True)
print("\ncleaned up:")
print(movies[["clean_title", "year"]].head())


# ---------------------------------------------------------------------------
# 4. Missing values
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Missing values (NaN / NA)")
print("=" * 70)

# Not every title had a parseable year, so some rows are now missing one.
print("\nmissing values per column:")
print(movies.isna().sum())

print("\nthe rows where the year could not be found:")
print(movies[movies["year"].isna()][["title"]].head())

# You have three choices with missing data, and you must pick deliberately:
#
#   (a) drop those rows          .dropna(subset=["year"])
#   (b) fill them with something .fillna(0)
#   (c) leave them alone         (most maths skips them automatically)
#
# There is no default right answer. Dropping 24 unparseable rows out of 9742
# is fine. Dropping half your data because one column is patchy is not.

with_year = movies.dropna(subset=["year"])
print(f"\nstarted with {len(movies)} movies, {len(with_year)} have a year")


# ---------------------------------------------------------------------------
# 5. Bucketing numbers into categories
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Turning numbers into labels")
print("=" * 70)

# Integer division by 10, times 10, snaps a year to its decade. 1995 -> 1990.
with_year = with_year.copy()  # a real copy, so we are not editing a slice
with_year["decade"] = (with_year["year"] // 10 * 10).astype("Int64")

print("\nmovies per decade:")
print(with_year["decade"].value_counts().sort_index())

# For uneven buckets, pd.cut lets you name the edges yourself:
ratings["verdict"] = pd.cut(
    ratings["rating"],
    bins=[0, 2, 3.5, 5],
    labels=["bad", "okay", "good"],
)
print("\nratings bucketed into words:")
print(ratings["verdict"].value_counts())


# ---------------------------------------------------------------------------
# 6. Renaming and dropping
# ---------------------------------------------------------------------------
tidy = ratings.rename(columns={"userId": "user_id", "movieId": "movie_id"})
print("\nrenamed columns:", list(tidy.columns)[:3])

fewer = ratings.drop(columns=["rating_out_of_100", "timestamp"])
print("after dropping 2 columns:", list(fewer.columns))

# Notice: these RETURN a new table, they do not change the original.
# If you want to keep the result, you must assign it to something.
# This is the #1 beginner trap:
#
#     ratings.drop(columns=["timestamp"])          # does nothing lasting!
#     ratings = ratings.drop(columns=["timestamp"])  # correct


# ===========================================================================
# YOUR TURN
# ===========================================================================
print("\n" + "=" * 70)
print("YOUR TURN")
print("=" * 70)

# 1. Add a column "is_perfect" to ratings that is True when rating == 5.0
#    (hint: ratings["rating"] == 5.0 already gives you True/False)
pass

# 2. How many ratings happened in the year 2015?
#    (the "year" column already exists now)
pass

# 3. Add a column "title_length" to movies holding the length of each title.
#    (hint: .str.len())
pass

# 4. What is the longest movie title in the dataset?
#    (hint: sort by title_length descending, take .head(1))
pass

# 5. Add a "n_genres" column counting how many genres each movie has.
#    Genres look like "Adventure|Animation|Children" — so the count is
#    the number of "|" characters plus one.
#    (hint: .str.count(r"\|") + 1)
pass

# 6. Which hour of the day has the most ratings?
#    (hint: value_counts() on the "hour" column)
pass
