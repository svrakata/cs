# pandas exercises

Two datasets, on purpose. MovieLens is clean and relational — it teaches joins,
groupbys and reshaping. The taxi data is a real 3M-row production dump — it
teaches you that most of data work is finding out why the numbers are lying.

Run anything with `uv run python yourfile.py`.

---

## Part 1 — MovieLens (`data/ml-latest-small/`)

`ratings.csv` 100k rows · `movies.csv` 9.7k · `tags.csv` 3.7k · `links.csv`

Start by reading `tour_movielens.py`, then close it and do these yourself.

1. **Rating distribution.** How many of each star value (0.5 … 5.0)? Do whole
   stars beat half stars? Plot it.
2. **The one-hit-wonder trap.** Find movies with a perfect 5.0 average. Now look
   at how many ratings they have. Write a rule for "trustworthy average" and
   defend the threshold you picked.
3. **Genre combos.** `genres` is pipe-delimited. Which *exact combination*
   (not individual genre) appears most? Which combination rates highest?
4. **User activity curve.** Sort users by number of ratings. What fraction of all
   ratings come from the top 10% of users? (This long tail is why recommender
   systems are hard.)
5. **Does a movie age well?** For movies rated both before and after 2015,
   compute the change in average rating. Which gained most? Which fell hardest?
6. **Tags vs ratings.** Join `tags.csv`. Do movies people bother to tag get
   higher ratings than untagged ones? Is that causal? (No. Say why.)
7. **Bayesian average.** Implement `(v/(v+m))*R + (m/(v+m))*C` where `R` is the
   movie mean, `v` its rating count, `C` the global mean, `m` your threshold.
   Compare the top 20 against your raw top 20 from #2.
8. **Similar movies.** Build a user×movie matrix with `pivot_table`. Pick
   *Toy Story*, correlate its rating column against every other movie
   (`.corrwith`), keep movies with 50+ shared raters. This is item-item
   collaborative filtering — your first recommender, no ML library involved.

---

## Part 2 — NYC yellow taxi, Jan 2024 (`data/yellow_tripdata_2024-01.parquet`)

2,964,624 rows × 19 columns. Join `data/taxi_zone_lookup.csv` on
`PULocationID` / `DOLocationID` to get borough and zone names.

This file is genuinely dirty. Some things I already found:

- pickup timestamps range from **2002** to **Feb 2024** in a January file
- max `trip_distance` is **312,722 miles**
- 37,448 rows with **negative fares**, min `total_amount` is **-900**
- 60,371 trips with **zero or negative distance**
- 31,465 trips with **zero passengers**
- 140,162 rows where `passenger_count`, `RatecodeID` and 3 others are all null
  — the same rows every time. Find out what those rows have in common.

9. **Write a cleaning function** before computing anything. Decide and document:
   which rows do you drop, which do you keep, which do you clamp? Report how
   many rows you removed and what percentage of revenue they represented.
10. **Trip duration.** Derive it from the two timestamps. Find the negative ones.
    Find the 24-hour ones. Then compute average speed (mph) and use *that* to
    catch bad rows the distance filter missed.
11. **Rush hour.** Average speed by hour of day, split weekday vs weekend.
    When is Manhattan actually fastest?
12. **Tipping.** Tip percentage by payment type. Notice that cash tips are
    recorded as 0 — so filter to card payments before drawing any conclusion.
    Does tip % go up or down with trip distance?
13. **Airport runs.** Trips to/from JFK and LaGuardia zones. How does fare
    distribution differ from regular trips? What is `RatecodeID == 2`?
14. **Busiest routes.** Top 20 pickup→dropoff zone pairs by count, and by total
    revenue. They are not the same list.
15. **Resample.** Trips per hour across the whole month as a time series. Find
    the quietest hour of January 2024 and explain it. (Check the weather.)
16. **Memory.** `df.memory_usage(deep=True)`. Convert the ID and flag columns to
    `category`, downcast the floats. How small can you get it without losing
    information? Time a `groupby` before and after.
17. **Chunking.** Re-read the parquet with `columns=[...]` to load only what you
    need. Compare load time and memory against reading everything.

---

## Ground rules that make this worth the time

- Never accept an aggregate before you have looked at the rows behind it.
- Every filter you apply is an assumption. Write it down in a comment.
- If a result surprises you, the data is wrong before the world is wrong.
