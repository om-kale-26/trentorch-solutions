import pandas as pd


def orders_with_customers(
    customers: pd.DataFrame, orders: pd.DataFrame
) -> pd.DataFrame:
    """
    Inner join on orders.customer_id == customers.id. Columns: order_id,
    customer_id, name, amount. Sorted by order_id, fresh 0..n-1 index.
    """
    merged = orders.merge(
        customers[["id", "name"]],
        left_on="customer_id",
        right_on="id",
        how="inner",
    )
    return (
        merged[["order_id", "customer_id", "name", "amount"]]
        .sort_values("order_id")
        .reset_index(drop=True)
    )


def customer_totals(
    customers: pd.DataFrame, orders: pd.DataFrame
) -> pd.DataFrame:
    """
    One row per customer: id, name, n_orders (int), total (sum of amount).
    No orders -> n_orders 0, total 0.0. Sorted by id, fresh index.
    """
    agg = (
        orders.groupby("customer_id", as_index=False)
        .agg(n_orders=("order_id", "count"), total=("amount", "sum"))
    )
    merged = customers[["id", "name"]].merge(
        agg,
        left_on="id",
        right_on="customer_id",
        how="left",
    )
    merged["n_orders"] = merged["n_orders"].fillna(0).astype(int)
    merged["total"] = merged["total"].fillna(0.0).astype(float)
    return (
        merged[["id", "name", "n_orders", "total"]]
        .sort_values("id")
        .reset_index(drop=True)
    )


def customers_without_orders(
    customers: pd.DataFrame, orders: pd.DataFrame
) -> pd.DataFrame:
    """Rows of customers whose id appears in no order, original order, fresh index."""
    order_keys = orders[["customer_id"]].drop_duplicates()
    merged = customers.merge(
        order_keys,
        left_on="id",
        right_on="customer_id",
        how="left",
        indicator=True,
    )
    return (
        merged.loc[merged["_merge"] == "left_only", customers.columns]
        .reset_index(drop=True)
    )


def safe_merge(
    left: pd.DataFrame, right: pd.DataFrame, key: str
) -> pd.DataFrame:
    """
    Left join on `key`, keeping left's row order, fresh index.
    Raises ValueError if `right` repeats a key value.
    """
    return left.merge(
        right,
        on=key,
        how="left",
        validate="m:1",
    ).reset_index(drop=True)
