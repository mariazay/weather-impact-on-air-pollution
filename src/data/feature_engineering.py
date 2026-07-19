import pandas as pd
import numpy as np
from scipy.spatial.distance import cdist
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer

def nearest_station(df_air, df_weather):
    """Group Pollution and Weather Stations by area, return dataframe"""
    stations_air = df_air[['AIR STATION NAME', 'LATITUDE', 'LONGITUDE']].drop_duplicates()
    stations_weather = df_weather[['STATION NAME', 'LATITUDE', 'LONGITUDE']].drop_duplicates()
    distances = cdist(
        stations_air[['LATITUDE', 'LONGITUDE']],
        stations_weather[['LATITUDE', 'LONGITUDE']],
        metric='euclidean')
    closest = np.argmin(distances, axis=1)
    station_map = dict(zip(stations_air['AIR STATION NAME'], stations_weather.iloc[closest]['STATION NAME']))
    df_air['closest_weather_station'] = df_air['AIR STATION NAME'].map(station_map)
    return df_air


def imput_values(df):
    """Imput missing numeric values, return dataframe"""
    num_cols = df.select_dtypes(include='number').columns
    imputer = IterativeImputer(max_iter=50, random_state=42)
    df[num_cols] = imputer.fit_transform(df[num_cols])
    return df


ALL_WEATHER_VARIABLES = [
    'Daily Thermal Amplitude',
    'Direction of the Daily Maximum Gust of Wind at 10 m',
    'Daily Average Wind Direction at 10 m (m. 1)',
    'Reference Evapotranspiration',
    'Daily Average Relative Humidity',
    'Daily Maximum Relative Humidity + date',
    'Daily Minimum Relative Humidity + date',
    'Daily Global Solar Irradiation',
    'Daily Accumulated Precipitation',
    'Daily Accumulated Precipitation (8-8 h)',
    'Maximum Precipitation in 1 h (Daily) + hour',
    'Maximum Precipitation in 1 min (Daily) + hour',
    'Maximum Precipitation in 30 min (Daily) + hour',
    'Daily Average Atmospheric Pressure',
    'Daily Maximum Atmospheric Pressure + hour',
    'Daily Minimum Atmospheric Pressure + hour',
    'Daily Maximum Gust of Wind at 10 m + hour',
    'Daily Average Temperature',
    'Classical Daily Average Temperature',
    'Daily Maximum Temperature + hour',
    'Daily Minimum Temperature + hour',
    'Daily Average Wind Speed at 10 m (esc.)'
]

WEATHER_FEATURES = [
    'Daily Average Relative Humidity',
    'Daily Average Atmospheric Pressure',
    'Daily Global Solar Irradiation',
    'Daily Accumulated Precipitation',
    'Daily Average Wind Speed at 10 m (esc.)',
    'rain'
]

POLLUTANTS = ['CO', 'NO', 'NO2', 'NOX', 'O3', 'PM10', 'PM2.5', 'SO2']

MAIN_POLLUTANTS = ['CO', 'NO', 'NO2', 'O3', 'PM2.5']