# pandas cheat sheet

`import pandas as pd`

## Load and look

```python
df = pd.read_csv("file.csv")         # also read_parquet, read_excel, read_json
df.head()        # first 5 rows            df.tail()     # last 5
df.shape         # (rows, columns)         df.columns    # column names
df.info()        # types + missing counts  df.describe() # numeric summary
```

## Pick columns

```python
df["col"]                 # one column  -> Series
df[["a", "b"]]            # several     -> DataFrame
```

## Pick rows

```python
df.iloc[0]                # by position: first row
df.iloc[10:20]            # by position: a slice
df[df["age"] > 30]                          # by condition
df[(df["age"] > 30) & (df["city"] == "NY")] # and   -> &
df[(df["age"] < 18) | (df["age"] > 65)]     # or    -> |
df[df["id"].isin([1, 2, 3])]                # any of these
df[df["name"].str.contains("Star")]         # text match
```

Use `&` and `|`, never `and` / `or`. Parenthesise every condition.

## New columns

```python
df["total"] = df["price"] * df["qty"]
df["flag"] = df["score"] > 50
df = df.rename(columns={"old": "new"})
df = df.drop(columns=["junk"])
```

Most methods **return a new table** instead of changing the old one.
`df.drop(...)` alone does nothing lasting — you must write `df = df.drop(...)`.

## Text — via `.str`

```python
df["c"].str.lower()          .str.len()          .str.strip()
df["c"].str.contains("x")    .str.startswith("A")
df["c"].str.replace("a", "b", regex=False)
df["c"].str.split("|")       .str.extract(r"\((\d{4})\)")
```

## Dates — via `.dt`

```python
df["when"] = pd.to_datetime(df["raw"])              # from text
df["when"] = pd.to_datetime(df["ts"], unit="s")     # from unix seconds
df["when"].dt.year   .dt.month   .dt.hour   .dt.day_name()
```

## Missing values

```python
df.isna().sum()                  # count missing per column
df.dropna(subset=["col"])        # drop those rows
df["col"].fillna(0)              # fill them
```

## Sort, count, group

```python
df.sort_values("col", ascending=False)
df.sort_values(["a", "b"], ascending=[True, False])

df["col"].value_counts()              # how many of each value
df["col"].nunique()                   # how many distinct values

df.groupby("cat")["val"].mean()       # one number per group
df.groupby("cat")["val"].agg(["count", "mean", "max"])
df.groupby("cat").agg(
    n=("val", "count"),
    avg=("val", "mean"),
)
df.groupby(["a", "b"])["val"].sum()   # group by two things
result.reset_index()                  # turn the group labels back into columns
```

Aggregations: `mean sum count size min max median std nunique first last`

## Join

```python
a.merge(b, on="key")                        # only rows matching in both
a.merge(b, on="key", how="left")            # keep all of a
a.merge(b, left_on="x", right_on="y")       # differently-named keys
pd.concat([jan, feb], ignore_index=True)    # stack rows end to end
```

Check `len(df)` before and after every merge. Grew? duplicate keys.
Shrank? failed matches.

## Buckets

```python
pd.cut(df["score"], bins=[0, 50, 80, 100], labels=["low", "mid", "high"])
pd.qcut(df["score"], q=4)      # four equally-sized groups
```

## Plot

```python
df["col"].plot(kind="hist")
df.groupby("cat")["val"].mean().plot(kind="bar")
import matplotlib.pyplot as plt
plt.savefig("out.png")
```

## Traps

- `and` / `or` instead of `&` / `|` → error
- forgetting to reassign: `df.drop(...)` vs `df = df.drop(...)`
- an average over 1 row is not an average — always check the count too
- a merge that silently drops rows — check the length
