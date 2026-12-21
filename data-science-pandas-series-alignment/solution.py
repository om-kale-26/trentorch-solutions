import numpy as np
import pandas as pd


def make_series(values: list[int], labels: list[str] | tuple[int, int, int], name: str) -> pd.Series:
    return pd.Series(values, index=labels, name = name)


def aligned_sum(a: pd.Series, b: pd.Series, fill_value: None | float | int | None=None) -> pd.Series:
    return a.add(b, fill_value=fill_value)
    

def share_of_total(s: pd.Series) -> pd.Series:
    return s.astype(float) / s.sum()


def lookup(s: pd.Series, labels: list[str]) -> pd.Series:
    return s.reindex(labels)
