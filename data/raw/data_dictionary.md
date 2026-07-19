# Data Dictionary

This document describes the variables used in the project, including air quality indicators and meteorological variables.

---

# Air Quality Variables

## Particulate Matter (PM)

### PM2.5

**Description**

Fine particulate matter with an aerodynamic diameter of less than **2.5 µm**.

**Unit**

µg/m³

**Main sources**

- Vehicle exhaust emissions
- Fuel combustion
- Industrial processes
- Residential heating

**Health effects**

PM2.5 particles can penetrate deep into the lungs and enter the bloodstream, increasing the risk of respiratory and cardiovascular diseases.

---

### PM10

**Description**

Particulate matter with an aerodynamic diameter of less than **10 µm**.

**Unit**

µg/m³

**Main sources**

- Road dust
- Construction activities
- Soil erosion
- Industrial emissions

**Health effects**

PM10 particles mainly affect the upper respiratory tract and may cause irritation and respiratory disorders.

---

## Nitrogen Oxides

### NO

**Description**

Nitric oxide.

A colorless gas produced mainly during high-temperature combustion. In the atmosphere it is rapidly oxidized to nitrogen dioxide (NO₂).

**Unit**

µg/m³

---

### NO2

**Description**

Nitrogen dioxide.

A reddish-brown gas produced primarily by road traffic, power generation and fuel combustion.

**Unit**

µg/m³

**Health effects**

- Airway inflammation
- Asthma aggravation
- Precursor of ground-level ozone
- Contributor to acid rain

---

### NOX

**Description**

Total nitrogen oxides.

Represents the combined concentration of nitric oxide (NO) and nitrogen dioxide (NO₂).

**Unit**

µg/m³

---

## Gaseous Pollutants

### O3

**Description**

Ground-level ozone.

A secondary pollutant formed through photochemical reactions between nitrogen oxides (NOx) and volatile organic compounds (VOCs) under sunlight.

**Unit**

µg/m³

**Health effects**

- Respiratory irritation
- Reduced lung function
- Increased asthma symptoms

---

### SO2

**Description**

Sulfur dioxide.

Produced mainly by burning sulfur-containing fossil fuels and industrial processes.

**Unit**

µg/m³

**Health effects**

- Eye irritation
- Respiratory irritation
- Major contributor to acid rain

---

### CO

**Description**

Carbon monoxide.

A colorless and odorless gas produced during incomplete combustion.

**Unit**

mg/m³

**Health effects**

Carbon monoxide reduces the oxygen-carrying capacity of the blood and may cause poisoning, chest pain and cardiovascular problems.

---

# Weather Variables

## Naming Conventions

Some variable names retain abbreviations from the original meteorological dataset:

- **(m. 1)** – Mean wind direction calculated using Method 1 defined by the data provider.
- **(esc.)** – Scalar wind speed (arithmetic mean, independent of wind direction).
- **+ hour** – The original dataset also contained the time when the daily maximum or minimum occurred.
- **+ date** – The original dataset also contained the date/time when the daily maximum or minimum occurred.

| Column | Unit | Description |
|--------|------|-------------|
| `Daily Thermal Amplitude` | °C | Difference between the daily maximum and minimum air temperature. |
| `Direction of the Daily Maximum Gust of Wind at 10 m` | ° | Wind direction (meteorological convention) from which the strongest daily gust at 10 m originated. |
| `Daily Average Wind Direction at 10 m (m. 1)` | ° | Average daily wind direction at 10 m calculated using Method 1 provided by the data source. |
| `Reference Evapotranspiration` | mm/day | Estimated evapotranspiration from a standardized reference surface under the observed meteorological conditions. |
| `Daily Average Relative Humidity` | % | Average daily relative humidity. |
| `Daily Maximum Relative Humidity + date` | % | Maximum daily relative humidity. The original dataset also includes the timestamp when the maximum occurred. |
| `Daily Minimum Relative Humidity + date` | % | Minimum daily relative humidity. The original dataset also includes the timestamp when the minimum occurred. |
| `Daily Global Solar Irradiation` | MJ/m²/day | Total daily incoming global solar radiation. |
| `Daily Accumulated Precipitation` | mm | Total precipitation accumulated during the day. |
| `Daily Accumulated Precipitation (8-8 h)` | mm | Total precipitation accumulated between 08:00 on consecutive days. |
| `Maximum Precipitation in 1 h (Daily) + hour` | mm | Maximum precipitation recorded during any one-hour period within the day. The original dataset also records the hour when it occurred. |
| `Maximum Precipitation in 1 min (Daily) + hour` | mm | Maximum precipitation recorded during any one-minute period within the day. The original dataset also records the hour when it occurred. |
| `Maximum Precipitation in 30 min (Daily) + hour` | mm | Maximum precipitation recorded during any 30-minute period within the day. The original dataset also records the start time of the interval. |
| `Daily Average Atmospheric Pressure` | hPa | Average atmospheric pressure over the day. |
| `Daily Maximum Atmospheric Pressure + hour` | hPa | Maximum atmospheric pressure recorded during the day. The original dataset also records the hour when it occurred. |
| `Daily Minimum Atmospheric Pressure + hour` | hPa | Minimum atmospheric pressure recorded during the day. The original dataset also records the hour when it occurred. |
| `Daily Maximum Gust of Wind at 10 m + hour` | m/s | Highest wind gust recorded at 10 m during the day. The original dataset also records the hour when it occurred. |
| `Daily Average Temperature` | °C | Average air temperature during the day. |
| `Classical Daily Average Temperature` | °C | Daily mean temperature calculated using the classical method (typically the average of daily maximum and minimum temperatures). |
| `Daily Maximum Temperature + hour` | °C | Maximum air temperature recorded during the day. The original dataset also records the hour when it occurred. |
| `Daily Minimum Temperature + hour` | °C | Minimum air temperature recorded during the day. The original dataset also records the hour when it occurred. |
| `Daily Average Wind Speed at 10 m (esc.)` | m/s | Arithmetic (scalar) mean wind speed measured at 10 m. The suffix `(esc.)` denotes the scalar average, which does not account for wind direction. |

## Notes

- Wind direction follows the meteorological convention and indicates the direction **from which** the wind is blowing.
- Atmospheric pressure is measured in **hectopascals (hPa)**.
- Air temperature is measured in **degrees Celsius (°C)**.
- Wind speed is measured in **meters per second (m/s)**.
- Relative humidity is expressed as a **percentage (%)**.
- Precipitation is measured in **millimeters (mm)**.
- Solar irradiation is measured in **megajoules per square meter per day (MJ/m²/day)**.
- Variables whose names contain **`+ date`** or **`+ hour`** originate from the source dataset, where the measurement is accompanied by the timestamp at which the daily maximum or minimum occurred. In this project, only the measured values were retained; timestamp fields were not used in the analysis.