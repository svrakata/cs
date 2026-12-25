"""
LESSON 2 — Picking out the rows and columns you want
=====================================================

Run me:   uv run python lessons/02_picking_rows_and_columns.py

Lesson 1 was "here is a table". This lesson is the single most useful skill in
pandas: getting the SUBSET of the table you care about.

Three things to learn here:
    1. picking columns
    2. picking rows by their position
    3. picking rows by a CONDITION  <- this is the important one
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data" / "ml-latest-small"
movies = pd.read_csv(DATA / "movies.csv")
ratings = pd.read_csv(DATA / "ratings.csv")


# ---------------------------------------------------------------------------
# 1. Picking columns
# ---------------------------------------------------------------------------
# ONE square bracket with a string -> a Series (one column)
title_only = movies["title"]
print("one column, as a Series:")
print(title_only.head(3))

# TWO square brackets with a LIST -> a DataFrame (still a table, fewer columns)
smaller = movies[["movieId", "title"]]
print("\ntwo columns, still a DataFrame:")
print(smaller.head(3))

# That doubled bracket confuses everyone at first. It is not special syntax:
# the outer [] means "select", and the inner [] is just a normal Python list.
#   movies["title"]              -> select the thing called "title"
#   movies[["movieId", "title"]] -> select the things in this list


# ---------------------------------------------------------------------------
# 2. Picking rows by position with .iloc
# ---------------------------------------------------------------------------
# .iloc means "integer location". It works exactly like list slicing.
print("\n" + "=" * 70)
print(".iloc — by position")
print("=" * 70)

print("\nrow 0 (the very first row):")
print(movies.iloc[0])

print("\nrows 10 to 12:")
print(movies.iloc[10:13])

print("\nrows 0-2, and only the first 2 columns:")
print(movies.iloc[0:3, 0:2])


# ---------------------------------------------------------------------------
# 3. Picking rows by a CONDITION  <-- the one that matters
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Filtering by condition")
print("=" * 70)

# Step 1: a comparison on a column gives you True/False for EVERY row.
is_five_star = ratings["rating"] == 5.0
print("\nthe comparison itself is just True/False per row:")
print(is_five_star.head())

# Step 2: feed that True/False back into the DataFrame to keep only the Trues.
five_stars = ratings[is_five_star]
print(f"\n{len(five_stars)} of {len(ratings)} ratings are a perfect 5.0")
print(five_stars.head())

# In practice people write it on one line. Same thing:
five_stars = ratings[ratings["rating"] == 5.0]

# The comparison operators you have:
#     ==   equal to            !=   not equal to
#     >    greater than        >=   greater or equal
#     <    less than           <=   less or equal

print("\nratings above 4:", len(ratings[ratings["rating"] > 4]))
print("ratings of exactly 0.5:", len(ratings[ratings["rating"] == 0.5]))


# ---------------------------------------------------------------------------
# 4. Combining conditions
# ---------------------------------------------------------------------------
# IMPORTANT: in pandas you use  &  for "and" and  |  for "or".
# NOT the words `and` / `or` — those will raise an error.
# And every condition MUST be wrapped in its own ( parentheses ).

high_from_user_1 = ratings[(ratings["userId"] == 1) & (ratings["rating"] >= 4.5)]
print(f"\nuser 1 gave {len(high_from_user_1)} ratings of 4.5 or better:")
print(high_from_user_1.head())

very_low_or_very_high = ratings[(ratings["rating"] <= 1.0) | (ratings["rating"] == 5.0)]
print(f"\nratings that are either <=1.0 or exactly 5.0: {len(very_low_or_very_high)}")

# Those parentheses are not optional. `ratings["rating"] <= 1.0 | ...` without
# them breaks, because Python applies | before <=. Always parenthesise.


# ---------------------------------------------------------------------------
# 5. Filtering on text
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Text filtering with .str")
print("=" * 70)

# To use string methods on a whole column, go through .str first.
star_wars = movies[movies["title"].str.contains("Star Wars")]
print(f"\n{len(star_wars)} movies with 'Star Wars' in the title:")
print(star_wars[["movieId", "title"]])

# Other useful ones:
#   .str.startswith("The")     .str.endswith(")")
#   .str.lower()               .str.len()
#   .str.contains("x", case=False)   <- ignore capitalisation

comedies = movies[movies["genres"].str.contains("Comedy")]
print(f"\n{len(comedies)} movies are tagged Comedy")


# ---------------------------------------------------------------------------
# 6. Picking rows from a list of options with .isin()
# ---------------------------------------------------------------------------
# When you want "is it any of these?", .isin() beats chaining a pile of | .
chosen = movies[movies["movieId"].isin([1, 260, 296])]
print("\nthree specific movies by id:")
print(chosen[["movieId", "title"]])


# ---------------------------------------------------------------------------
# 7. Sorting
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("Sorting")
print("=" * 70)

print("\nnewest-looking titles (sorted Z->A):")
print(movies.sort_values("title", ascending=False).head(5)[["title"]])

# You can sort by several columns. This sorts by user, then by rating within
# each user, highest first.
print("\nsorted by userId then rating:")
print(ratings.sort_values(["userId", "rating"], ascending=[True, False]).head(5))


# ===========================================================================
# YOUR TURN
# ===========================================================================
print("\n" + "=" * 70)
print("YOUR TURN")
print("=" * 70)

# 1. Make a DataFrame of only the "title" and "genres" columns of `movies`.
pass

# 2. Print rows 100 to 105 of `movies` using .iloc
pass

# 3. How many ratings did user number 42 give?
#    (hint: filter ratings where userId == 42, then len(...))
pass

# 4. Find all movies with "Batman" in the title.
pass

# 5. Find all ratings that are BOTH from user 42 AND below 3.0.
#    (remember: & and parentheses around each condition)
pass

# 6. Find all movies that are tagged both "Horror" and "Comedy".
#    (hint: two .str.contains() conditions joined with &)
pass

# 7. Sort `movies` by title A->Z and print the first 10 titles.
pass
