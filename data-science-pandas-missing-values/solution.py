import pandas as pd


def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    """
    Only columns with missing values; columns n_missing (int) and pct (rounded to 1 decimal).
    Ordered by n_missing descending, ties by column name.
    """
    counts = df.isna().sum()
    counts = counts[counts > 0]
    if counts.empty:
        return pd.DataFrame(columns=["n_missing", "pct"])

    report = pd.DataFrame({
        "n_missing": counts.astype(int),
        "pct": (100 * counts / len(df)).round(1),
    })
    # Sort by n_missing descending, then by column name (index) ascending
    return (
        report.assign(_col=report.index)
        .sort_values(by=["n_missing", "_col"], ascending=[False, True])
        .drop(columns="_col")
    )


def fill_group_median(df: pd.DataFrame, key: str, column: str) -> pd.Series:
    """
    df[column] with each missing value replaced by the median of the known values in its
    group; whole-column median if the group has none or the key is missing.
    Float Series with df's index.
    """
    group_medians = df.groupby(key)[column].transform("median")
    overall_median = df[column].median()
    filled = df[column].fillna(group_medians).fillna(overall_median)
    return filled.astype(float)


def forward_fill_limit(s: pd.Series, limit: int) -> pd.Series:
    """Carry the last known value forward into at most `limit` missing positions."""
    return s.ffill(limit=limit)


def drop_sparse_columns(df: pd.DataFrame, max_missing_fraction: float) -> pd.DataFrame:
    """Drop columns whose missing fraction is greater than max_missing_fraction."""
    missing_frac = df.isna().mean()
    keep_cols = missing_frac[missing_frac <= max_missing_fraction].index
    return df[keep_cols]


def fill_with_indicator(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    A copy with `column` filled by its median and a new boolean column
    "<column>_was_missing" (last) marking the filled rows.
    """
    out = df.copy()
    was_missing = out[column].isna()
    out[column] = out[column].fillna(out[column].median())
    out[f"{column}_was_missing"] = was_missing
    return out
