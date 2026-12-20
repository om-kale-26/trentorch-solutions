
import numpy as np

from _load import load_solution

correlation = load_solution("math-expectation-variance-covariance").correlation


def correlation_matrix(x: np.ndarray) -> np.ndarray:

    num_features = x.shape[1]
    result = np.eye(num_features, dtype = float)

    for i in range(num_features):
        for j in range(i+1, num_features):
            corr = correlation(x[:, i], x[:, j])
            result[i, j] = corr
            result[j, i] = corr

    return result


def most_correlated_pair(corr_matrix: np.ndarray) -> tuple[int, int]:
    num_features = corr_matrix.shape[0]
    best_val = -1.0
    best_pair = (0, 1)

    for i in range(num_features):
        for j in range(i + 1, num_features):
            val = abs(corr_matrix[i, j])
            if val > best_val:
                best_val = val
                best_pair = (i, j)

    return best_pair
