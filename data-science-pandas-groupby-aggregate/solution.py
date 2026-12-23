import pandas as pd


def group_summary(df: pd.DataFrame, key: str, value: str) -> pd.DataFrame:
    """
    One row per distinct key (sorted ascending), columns n, mean, median, max
    of `value` (missing ignored; n counts the known values).
    """
    return df.groupby(key, sort=True, dropna=True)[value].agg(
        n="count",
        mean="mean",
        median="median",
        max="max",
    )


def add_group_mean(df: pd.DataFrame, key: str, value: str) -> pd.DataFrame:
    """A copy of df plus the column "<value>_group_mean" (mean over the row's group)."""
    result = df.copy()
    result[f"{value}_group_mean"] = result.groupby(key, dropna=True)[value].transform("mean")
    return result


def zscore_within_group(df: pd.DataFrame, key: str, value: str) -> pd.Series:
    """
    (value - group mean) / group sample std, float Series with df's index.
    NaN for a missing value, a group of one, std 0, or a missing key.
    """
    grouped = df.groupby(key, dropna=True)[value]
    mean = grouped.transform("mean")
    std = grouped.transform(lambda s: s.std(ddof=1))
    std = std.replace(0, float("nan"))
    z = (df[value] - mean) / std
    return z.astype(float)


def top_n_per_group(df: pd.DataFrame, key: str, value: str, n: int) -> pd.DataFrame:
    """
    The n largest-`value` rows of each key (ties keep input order), ordered by
    key ascending then value descending. All columns, original index labels.
    """
    cleaned = df.dropna(subset=[key, value])
    sorted_df = cleaned.sort_values(
        by=[key, value],
        ascending=[True, False],
        kind="mergesort",
    )
    return sorted_df.groupby(key, sort=False).head(n)
