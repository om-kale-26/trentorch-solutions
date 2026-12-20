import numpy as np


def skewness(x) -> float:
    arr = np.asarray(x, dtype=float)
    mean = np.mean(arr)
    std = np.std(arr)

    # Avoid division by zero if all values are identical
    if std == 0:
        return 0.0

    z_scores = (arr - mean) / std
    return float(np.mean(z_scores ** 3))


def summarize_distribution(x) -> dict:
    arr = np.asarray(x, dtype=float)
    return {
        "mean": float(np.mean(arr)),
        "median": float(np.median(arr)),
        "std": float(np.std(arr)),
        "skew": skewness(arr)
    }
