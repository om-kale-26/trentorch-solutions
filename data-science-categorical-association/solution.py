import numpy as np


def contingency_table(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    a, b: 1D arrays of hashable labels, same length
    Returns:
        An int 2D array: rows are the sorted unique labels of a, columns
        the sorted unique labels of b, and entry (i, j) counts the rows
        where a is the i-th label and b is the j-th.
    """
    unique_a, inv_a = np.unique(a, return_inverse=True)
    unique_b, inv_b = np.unique(b, return_inverse=True)

    table = np.zeros((len(unique_a), len(unique_b)), dtype=int)
    np.add.at(table, (inv_a, inv_b), 1)
    return table


def expected_counts(table: np.ndarray) -> np.ndarray:
    """
    Returns a float array of the same shape as table with entry (i, j)
    equal to row_total_i * column_total_j / grand_total.
    """
    obs = np.asarray(table, dtype=float)
    row_totals = obs.sum(axis=1)
    col_totals = obs.sum(axis=0)
    grand_total = obs.sum()

    if grand_total == 0:
        return np.zeros_like(obs, dtype=float)

    return np.outer(row_totals, col_totals) / grand_total


def chi_square_statistic(table: np.ndarray) -> float:
    """
    Returns the sum over cells of (observed - expected) ** 2 / expected,
    skipping cells with expected count 0.
    """
    obs = np.asarray(table, dtype=float)
    exp = expected_counts(obs)

    mask = exp > 0
    chi2 = np.sum((obs[mask] - exp[mask]) ** 2 / exp[mask])
    return float(chi2)


def cramers_v(table: np.ndarray) -> float:
    """
    Returns sqrt(chi2 / (n * min(r - 1, c - 1))), or 0.0 if n == 0
    or min(r - 1, c - 1) == 0.
    """
    obs = np.asarray(table, dtype=float)
    r, c = obs.shape
    n = obs.sum()
    denom_dim = min(r - 1, c - 1)

    if n == 0 or denom_dim == 0:
        return 0.0

    chi2 = chi_square_statistic(obs)
    return float(np.sqrt(chi2 / (n * denom_dim)))
