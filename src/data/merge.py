import pandas as pd


def transform_air_long(df):
    df = pd.melt(df, id_vars=[ 'NOM ESTACIO', 'DATA', 'MAGNITUD', 'CONTAMINANT', 'UNITATS', 'TIPUS ESTACIO', 
                              'AREA URBANA', 'ALTITUD','LATITUD','LONGITUD'], 
                               var_name='hour', value_name='value')   
    df['value'] = df['value'].str.replace('.', '').str.replace(',', '.').astype(float)
    df['hour'] = df['hour'].str.replace('h', '').astype(int)
    return df


def merge_weather_station(df_weather, df_station):
    df_weather = df_weather.copy()
    df_weather = df_weather.merge(df_station[['CODI_ESTACIO', 'CODI_ESTAT', 'LATITUD', 'LONGITUD', 'ALTITUD']],
                                  on='CODI_ESTACIO')
    return df_weather


def pivot_air(df):
    df_pivot = df.pivot_table(
        index=['DATE', 'closest_weather_station'],
        columns='POLLUTANT',
        values='value',
        aggfunc='mean'
        ).reset_index().rename_axis(None, axis=1)
    return df_pivot


def pivot_weather(df):
    df_pivot = df.pivot_table(
        index=['DATE', 'STATION NAME'],
        columns='VARIABLE NAME',
        values='VALUE',
        aggfunc='mean'
        ).reset_index().rename_axis(None, axis=1)
    return df_pivot


def merge_df(df_air, df_weather):
    """Merge two dataframes, return dataframe"""
    df_merged = pd.merge(
        df_air,
        df_weather,
        left_on=['closest_weather_station', 'DATE'],
        right_on=['STATION NAME', 'DATE'],
        how='inner'
    )
    return df_merged