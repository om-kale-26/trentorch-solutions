import pandas as pd


def profile(df: pd.DataFrame) -> dict:
    numeric = {}
    categorical = {}

    for col in df.columns:
        s = df[col]
        is_num = pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s)

        if is_num:
            non_null = s.dropna()
            n_valid = len(non_null)
            if n_valid == 0:
                numeric[col] = {
                    "mean": float("nan"),
                    "std": float("nan"),
                    "min": float("nan"),
                    "max": float("nan"),
                }
            else:
                numeric[col] = {
                    "mean": float(non_null.mean()),
                    "std": float(non_null.std(ddof=1)) if n_valid >= 2 else float("nan"),
                    "min": float(non_null.min()),
                    "max": float(non_null.max()),
                }
        else:
            non_null = s.dropna()
            n_unique = int(non_null.nunique())
            if len(non_null) == 0:
                top = None
                top_count = 0
            else:
                vc = non_null.value_counts()
                max_count = int(vc.max())
                top = min(vc[vc == max_count].index)
                top_count = max_count

            categorical[col] = {
                "n_unique": n_unique,
                "top": top,
                "top_count": top_count,
            }

    return {
        "n_rows": int(len(df)),
        "n_cols": int(len(df.columns)),
        "missing": {col: int(df[col].isna().sum()) for col in df.columns},
        "n_duplicate_rows": int(df.duplicated().sum()),
        "numeric": numeric,
        "categorical": categorical,
    }
