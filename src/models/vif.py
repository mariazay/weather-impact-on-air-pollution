import pandas as pd
# import numpy as np
from statsmodels.stats.outliers_influence import variance_inflation_factor


def calculate_vif(df, variables):
    df_vif = df[variables].copy()

    df_vif = df_vif.apply(pd.to_numeric, errors="coerce")

    df_vif = df_vif.dropna()

    vif = pd.DataFrame({
        "feature": df_vif.columns,
        "VIF": [variance_inflation_factor(df_vif.values, i)
                for i in range(df_vif.shape[1])]
    })

    return vif.sort_values("VIF", ascending=False).reset_index(drop=True)
