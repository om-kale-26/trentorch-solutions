import pandas as pd


def revenue_pivot(df: pd.DataFrame) -> pd.DataFrame:
    table = pd.pivot_table(
        df,
        index = "region",
        columns = "quarter",
        values = "revenue",
        aggfunc = "sum",
        fill_value=0
    )
    return table.sort_index(axis=0).sort_index(axis=1)


def add_totals(grid: pd.DataFrame) -> pd.DataFrame:
    out = grid.copy()
    out["Total"] = out.sum(axis=1)
    out.loc["Total"] = out.sum(axis=0)
    return out


def count_table(df: pd.DataFrame, row: str, col: str) -> pd.DataFrame:
    """Counts of rows for every pair of values of `row` (down) and `col` (across)."""
    table = pd.crosstab(df[row], df[col])
    return table.sort_index(axis=0).sort_index(axis=1)


def row_percentages(table: pd.DataFrame) -> pd.DataFrame:
    """Each cell as a percentage of its row total (rows sum to 100); zero rows -> NaN."""
    row_sums = table.sum(axis=1)
    return table.div(row_sums.where(row_sums != 0), axis=0) * 100


def to_long(
    wide: pd.DataFrame, id_col: str, var_name: str, value_name: str
) -> pd.DataFrame:
    """
    Melts every column other than `id_col` into rows: columns `id_col`,
    `var_name`, `value_name`, ordered by `id_col` in original row order and,
    within one id, by original column order. Fresh 0..n-1 index.
    """
    value_cols = [c for c in wide.columns if c != id_col]
    melted = wide.melt(
        id_vars=[id_col],
        value_vars=value_cols,
        var_name=var_name,
        value_name=value_name,
    )
    # Preserve original row order of id_col, keeping column order within each id
    id_order = pd.Categorical(
        melted[id_col], categories=wide[id_col].drop_duplicates(), ordered=True
    )
    return (
        melted.assign(_id_order=id_order)
        .sort_values("_id_order", kind="mergesort")
        .drop(columns="_id_order")
        .reset_index(drop=True)
    )
