import pandas as pd


def remove_columns_air(df):
    df = df.drop(columns=['CODI INE', 'CODI EOI', 'CODI COMARCA', 'NOM COMARCA', 'Georeferència', 'MUNICIPI'])
    return df


def rename_columns_air(df):
    df = df.rename(columns={'NOM ESTACIO': 'AIR STATION NAME', 'DATA': 'DATE', 'MAGNITUD': 'MAGNITUDE', 
                            'CONTAMINANT': 'POLLUTANT', 'UNITATS': 'UNITS', 'TIPUS ESTACIO': 'STATION TYPE', 
                            'AREA URBANA': 'URBAN AREA', 'ALTITUD': 'ALTITUDE', 'LATITUD': 'LATITUDE', 
                            'LONGITUD': 'LONGITUDE'})
    return df


def remove_non_representation(df):
    df = df[df['Estat']=='Representatiu']
    df = df.drop(columns=['Estat'])
    return df


def remove_weather_station(df):
    df = df[df['CODI_ESTACIO']!='WU']
    df = df[df['CODI_ESTAT']!=1]
    df = df.drop(columns=['CODI_ESTAT'])
    return df


def rename_columns_weather(df):
    df = df.copy()
    df.rename(columns={'ID': 'ID', 'CODI_ESTACIO': 'STATION CODE', 'NOM_ESTACIO': 'STATION NAME', 
                       'DATA_LECTURA': 'DATE', 'CODI_VARIABLE': 'VARIABLE CODE', 'NOM_VARIABLE': 'VARIABLE NAME',
                       'VALOR': 'VALUE', 'UNITAT': 'UNIT', 'HORA _TU': 'HOUR UTC', 'LATITUD': 'LATITUDE', 
                       'LONGITUD': 'LONGITUDE', 'ALTITUD': 'ALTITUDE'}, inplace=True)
    return df


def standart_station_name(df):
    df = df.copy()
    station_mapping = df.groupby('STATION CODE')['STATION NAME'].agg(lambda x: x.mode().iloc[0] if not x.mode().iloc[0] else x.iloc[0])
    df['STATION NAME'] = df['STATION CODE'].map(station_mapping)
    return df


def standart_variable_name(df):
    df = df.copy()
    variable_mapping = df.groupby('VARIABLE CODE')['VARIABLE NAME'].agg(lambda x: x.mode().iloc[0] if not x.mode().iloc[0] else x.iloc[0])
    df['VARIABLE NAME'] = df['VARIABLE CODE'].map(variable_mapping)
    return df


def transform_types_weather(df):
    df = df.copy()
    df['VARIABLE CODE'] = df['VARIABLE CODE'].str.replace('.', '').astype(int)
    df['VALUE'] = df['VALUE'].str.replace('.', '').str.replace(',', '.').astype(float)
    return df


def transform_types_date(df, column):
    df = df.copy()
    df[column] = pd.to_datetime(df[column], format='%d/%m/%Y')
    return df


def translate_variables(df):
    df = df.rename(columns={'Amplitud tèrmica diària': 'Daily Thermal Amplitude', 
                            'Direcció de la ratxa màx. diària de vent 10 m': 'Direction of the Daily Maximum Gust of Wind at 10 m', 
                            'Direcció mitjana diària del vent 10 m (m. 1)': 'Daily Average Wind Direction at 10 m (m. 1)', 
                            'Evapotranspiració de referència': 'Reference Evapotranspiration', 
                            'Humitat relativa mitjana diària': 'Daily Average Relative Humidity', 
                            'Humitat relativa màxima diària + data': 'Daily Maximum Relative Humidity + date', 
                            'Humitat relativa mínima diària + data': 'Daily Minimum Relative Humidity + date', 
                            'Irradiació solar global diària': 'Daily Global Solar Irradiation', 
                            'Precipitació acumulada diària': 'Daily Accumulated Precipitation', 
                            'Precipitació acumulada diària (8-8 h)': 'Daily Accumulated Precipitation (8-8 h)', 
                            'Precipitació màxima en 1 h (diària) + hora': 'Maximum Precipitation in 1 h (Daily) + hour', 
                            'Precipitació màxima en 1 min (diària) + hora': 'Maximum Precipitation in 1 min (Daily) + hour', 
                            'Precipitació màxima en 30 min (diària)+ hora': 'Maximum Precipitation in 30 min (Daily) + hour', 
                            'Pressió atmosfèrica mitjana diària': 'Daily Average Atmospheric Pressure', 
                            'Pressió atmosfèrica màxima diària + hora': 'Daily Maximum Atmospheric Pressure + hour', 
                            'Pressió atmosfèrica mínima diària + hora': 'Daily Minimum Atmospheric Pressure + hour', 
                            'Ratxa màxima diària del vent 10 m + hora': 'Daily Maximum Gust of Wind at 10 m + hour',
                            'Temperatura mitjana diària': 'Daily Average Temperature', 
                            'Temperatura mitjana diària clàssica': 'Classical Daily Average Temperature', 
                            'Temperatura màxima diària + hora': 'Daily Maximum Temperature + hour', 
                            'Temperatura mínima diària + hora': 'Daily Minimum Temperature + hour', 
                            'Velocitat mitjana diària del vent 10 m (esc.)': 'Daily Average Wind Speed at 10 m (esc.)'})
    return df
