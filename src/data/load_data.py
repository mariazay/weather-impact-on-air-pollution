from pathlib import Path
import pandas as pd
from src.utils.config import RAW_DATA_DIR, PROCESSED_DATA_DIR


def load_air_quality_data():
    return pd.read_csv(
        RAW_DATA_DIR / "air_quality_raw.csv",
        index_col=False,
        decimal=',',
        encoding='utf-8'
    )

def load_weather_data():
    return pd.read_csv(
        RAW_DATA_DIR / "weather_raw.csv",
        index_col=False,
        decimal=',',
        encoding='utf-8'
    )

def load_weather_stations_data():
    return pd.read_csv(
        RAW_DATA_DIR / "weather_stations_raw.csv",
        index_col=False,
        decimal=',',
        encoding='utf-8'
    )


def load_merged_df():
    df = pd.read_csv(
        PROCESSED_DATA_DIR / "df_merged.csv",
        index_col=False,
        encoding='utf-8'
    )
    df['DATE'] = pd.to_datetime(df['DATE'])
    return df



def load_air_df():
    df = pd.read_csv(
        PROCESSED_DATA_DIR / "df_air.csv",
        index_col=False,
        encoding='utf-8'
    )
    df['DATE'] = pd.to_datetime(df['DATE'])
    return df


def load_weather_df():
    df = pd.read_csv(
        PROCESSED_DATA_DIR / "df_weather.csv",
        index_col=False,
        encoding='utf-8'
    )
    df['DATE'] = pd.to_datetime(df['DATE'])
    return df