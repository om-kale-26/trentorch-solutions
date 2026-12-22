import pandas as pd


def in_range(df: pd.DataFrame, column: str, low: int, high: int) -> pd.DataFrame:
    """Rows where low <= df[column] <= high. NaN rows are dropped."""
    mask = df[column].between(low, high, inclusive="both")
    return df[mask]


def from_cities_and_old_enough(
    df: pd.DataFrame, cities: list[str] | tuple[str], min_age: int
) -> pd.DataFrame:
    """Rows whose city is in `cities` AND whose age >= min_age."""
    mask = df["city"].isin(cities) & (df["age"] >= min_age)
    return df[mask]


def any_extreme(df: pd.DataFrame, column: str, low: float, high: float) -> pd.DataFrame:
    """Rows where column < low OR column > high. NaN is not extreme (dropped)."""
    mask = (df[column] < low) | (df[column] > high)
    return df[mask]


def exclude_values(df: pd.DataFrame, column: str, values: list[str]) -> pd.DataFrame:
    """Rows whose column is NOT in `values`. A NaN row is kept."""
    mask = ~df[column].isin(values)
    return df[mask]


def complete_rows(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Rows that have no missing value in any of the listed columns."""
    mask = df[columns].notna().all(axis=1)
    return df[mask]
