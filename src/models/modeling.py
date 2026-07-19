# from src.data.feature_engineering import (WEATHER_FEATURES, POLLUTANTS, 
#                                           ALL_WEATHER_VARIABLES, MAIN_POLLUTANTS)
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_squared_error, r2_score
from scipy.stats import pearsonr
from sklearn.preprocessing import StandardScaler
# from statsmodels.stats.outliers_influence import variance_inflation_factor
import shap


def prepare_dataset(df, target, weather_features, lags):
    # Create baseline dataset
    df_model = df[['DATE'] + weather_features + [target]].copy()

    # Create Lags by one, two days
    df_model = df_model.copy()
    for col in weather_features:
        for lag in lags:
            df_model[f'{col}_lag{lag}'] = df_model[col].shift(lag)
    df_model = df_model.dropna()

    return df_model


def split_dataset(df, target, train_size=0.8):
    df = df.sort_values('DATE')

    split = int(len(df) * train_size)

    train = df.iloc[:split]
    test = df.iloc[split:]

    X_train = train.drop(columns=[target, 'DATE'])
    y_train = train[target]

    X_test = test.drop(columns=[target, 'DATE'])
    y_test = test[target]

    return X_train, X_test, y_train, y_test


def train_ridge(X_train, X_test, y_train, y_test):
    # scaling
    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # train model
    ridge = Ridge(alpha=1.0)
    ridge.fit(X_train_scaled, y_train)

    y_pred_ridge = ridge.predict(X_test_scaled)

    # save coefficients
    coef_df = (
        pd.DataFrame({
        'feature': X_train.columns,
        'value': ridge.coef_
        }).sort_values(by='value', key=abs, ascending=False)
        .reset_index(drop=True)
    )

    return {
        "model": ridge,
        "scaler": scaler,
        "r2": r2_score(y_test, y_pred_ridge),
        "rmse": np.sqrt(mean_squared_error(y_test, y_pred_ridge)),
        "coef": coef_df
    }


def train_random_forest(X_train, X_test, y_train, y_test):
    rf = RandomForestRegressor(
        n_estimators=200,
        max_depth=5,
        random_state=42
    )

    rf.fit(X_train, y_train)

    y_pred_rf = rf.predict(X_test)

    explainer = shap.TreeExplainer(rf)
    shap_values = explainer.shap_values(X_test)

    # save coefficients
    importance_df = (
        pd.DataFrame({
            "feature": X_train.columns,
            "value": rf.feature_importances_
        })
        .sort_values("value", ascending=False)
        .reset_index(drop=True)
    )

    return {
        "model": rf,
        "r2": r2_score(y_test, y_pred_rf),
        "rmse": np.sqrt(mean_squared_error(y_test, y_pred_rf)),
        "importance": importance_df,
        "explainer": shap.TreeExplainer(rf),
        "shap_values": explainer.shap_values(X_test),
        "X_test": X_test,
        "y_test": y_test,
        "y_pred": y_pred_rf
    }


def train_baseline(X_train, X_test, y_train, y_test):
    baseline = DummyRegressor(strategy="mean")
    baseline.fit(X_train, y_train)

    y_pred = baseline.predict(X_test)

    return {
        "model": baseline,
        "r2": r2_score(y_test, y_pred),
        "rmse": np.sqrt(mean_squared_error(y_test, y_pred))
    }


def run_pipeline(df, target, weather_features, lags=[1,2]):
    df = prepare_dataset(df, target, weather_features, lags)
    X_train, X_test, y_train, y_test = split_dataset(df, target, train_size=0.8)
    ridge_results = train_ridge(X_train, X_test, y_train, y_test)
    rf_results = train_random_forest(X_train, X_test, y_train, y_test)
    baseline_results = train_baseline(X_train, X_test, y_train, y_test)

    return {
        "target": target,
        "ridge": ridge_results,
        "rf": rf_results,
        "baseline": baseline_results,
    }



