import pandas as pd
from typing import Any


def rows_by_label(df: pd.DataFrame, start: int | str, stop: int | str) -> pd.DataFrame:
    return df.loc[start:stop]


def rows_by_position(df: pd.DataFrame, start: int, stop: int) -> pd.DataFrame:
    return df.iloc[start:stop]


def cell(df: pd.DataFrame, row_label: int, column: str) -> Any:
    return df.loc[row_label, column]

def numeric_columns(df: pd.DataFrame) -> list:
    """Names of the integer and float columns (not bool), in column order."""
    return list(df.select_dtypes(include="number"))


def with_value_where(df: pd.DataFrame, mask: Any, column: str, value: bool | int | str) -> pd.DataFrame:
    """
    A new frame where `column` is `value` on the rows where boolean `mask` is
    true. The input frame is not changed.
    """
    out = df.copy()
    out.loc[mask, column] = value
    return out
