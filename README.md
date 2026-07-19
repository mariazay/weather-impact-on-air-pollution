# Weather Impact on Air Pollution in Barcelona

## Project Overview

The objective of this project is to investigate and explain how meteorological conditions influence air pollution levels in Barcelona.

The analysis includes data cleaning, spatial matching of monitoring stations, exploratory data analysis (EDA), feature engineering, and explanatory modeling to evaluate how weather variables influence pollutant concentrations.

---

## Objectives

- Clean and preprocess air quality and meteorological datasets.
- Match each air quality monitoring station to the nearest weather station.
- Explore relationships between weather conditions and pollutant concentrations.
- Engineer features for explanatory modeling.
- Evaluate linear and tree-based machine learning models.
- Interpret model results using feature importance and SHAP values.

---

## Dataset

### Air Quality

- **Source:** The open data platform of the Generalitat de Catalunya:
    1. https://analisi.transparenciacatalunya.cat/Medi-Ambient/Qualitat-de-l-aire-als-punts-de-mesurament-autom-t/tasf-thgu/about_data 

- **Period:** 2016-01-01 - 2026-03-27
- **Number of monitoring stations:** 9

Measured pollutants include:

- NO₂
- NO
- NOx
- PM₁₀
- PM₂.₅
- SO₂
- O₃
- CO 

### Weather

- **Source:** The open data platform of the Generalitat de Catalunya:
    1. https://analisi.transparenciacatalunya.cat/Medi-Ambient/Dades-meteorol-giques-de-la-XEMA/nzvn-apee/about_data
    2. https://analisi.transparenciacatalunya.cat/Medi-Ambient/Metadades-estacions-meteorol-giques-autom-tiques/yqwd-vj5e/about_data

- **Period:** 2016-01-01 - 2026-03-27 
- **Number of weather stations:** 3

Weather variables include:

- 'Daily Thermal Amplitude',
- 'Direction of the Daily Maximum Gust of Wind at 10 m',
- 'Daily Average Wind Direction at 10 m (m. 1)',
- 'Reference Evapotranspiration',
- 'Daily Average Relative Humidity',
- 'Daily Maximum Relative Humidity + date',
- 'Daily Minimum Relative Humidity + date',
- 'Daily Global Solar Irradiation',
- 'Daily Accumulated Precipitation',
- 'Daily Accumulated Precipitation (8-8 h)',
- 'Maximum Precipitation in 1 h (Daily) + hour',
- 'Maximum Precipitation in 1 min (Daily) + hour',
- 'Maximum Precipitation in 30 min (Daily) + hour',
- 'Daily Average Atmospheric Pressure',
- 'Daily Maximum Atmospheric Pressure + hour',
- 'Daily Minimum Atmospheric Pressure + hour',
- 'Daily Maximum Gust of Wind at 10 m + hour',
- 'Daily Average Temperature',
- 'Classical Daily Average Temperature',
- 'Daily Maximum Temperature + hour',
- 'Daily Minimum Temperature + hour',
- 'Daily Average Wind Speed at 10 m (esc.)'

---

## Project Structure

```text
weather-impact-on-air-pollution/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_preparation.ipynb
│   ├── 02_EDA.ipynb
│   └── 03_modeling.ipynb
│
├── reports/
│   ├── figures/
│   └── Weather_Impact_on_Air_Pollution_in_Barcelona.pdf
│
├── src/
│   ├── data/
│   ├── models/
│   ├── utils/
│   └── visualization/
│
├── README.md
└── requirements.txt
```

---

## Workflow

### 1. Data Preparation

Notebook:

```
01_data_preparation.ipynb
```

Main tasks:

- loading raw datasets
- data cleaning
- datetime processing
- reshaping weather observations
- spatial matching of stations
- merging datasets
- feature engineering
- saving processed datasets

---

### 2. Exploratory Data Analysis

Notebook:

```
02_EDA.ipynb
```

Includes:

- descriptive statistics
- missing values analysis
- pollutant distributions
- weather distributions
- correlation analysis
- scatter plots
- box plots
- temporal trends
- geographical visualization

---

### 3. Explanatory Modeling

Notebook:

```
03_modeling.ipynb
```

Steps:

- multicollinearity assessment (VIF)
- feature selection
- Ridge Regression
- Random Forest Regression
- Dummy Regressor (baseline)
- model evaluation
- SHAP interpretation

---

## Repository Structure

### `src/data`

Contains functions for:

- loading datasets
- cleaning data
- merging datasets
- feature engineering

---

### `src/models`

Contains functions for:

- model training
- evaluation
- VIF calculation

---

### `src/visualization`

Contains plotting functions based on Plotly and Matplotlib.

---

### `src/utils`

Contains project configuration including common file paths.

---

## Models

Implemented models:

- Ridge Regression
- Random Forest Regressor
- Dummy Regressor (baseline)

Evaluation metrics:

- R²
- RMSE

Feature interpretation:

- SHAP values

---

## Key Results

### Best performing model

Since meteorological variables alone do not provide sufficient information to predict pollutant concentrations, models exhibit low explanatory power when using only meteorological features. For most pollutants, R² is close to zero or negative.
**Random forest** shows slightly better results, indicating the presence of nonlinear relationships.

Performance:


| Pollutant | Best model                 | Interpretation                                                                    |
| --------- | -------------------------- | --------------------------------------------------------------------------------- |
| **O3**    | Random Forest (R^2 = 0.46) | Meteorological variables explain a substantial part of ozone variability.         |
| **PM2.5** | Random Forest (R^2 = 0.11) | Weather has a limited influence; most variability remains unexplained.            |
| **CO**    | Ridge (R^2 less negative) | Very weak predictive relationship with weather.                                   |
| **NO2**   | Ridge (R^2 less negative) | Weather variables improve prediction accuracy compared with the baseline, but the explained variance remains limited.|
| **NO**    | Baseline (RMSE less)       | Neither model is able to capture NO dynamics from meteorological variables alone.  Meteorological variables alone do not provide sufficient information to predict NO concentrations. |



### Main findings:

- Meteorological variables alone provide limited predictive power for most air pollutants.
- For CO, NO, NO2 and PM2.5, weather conditions explain only a small fraction of concentration variability.
- This suggests that other factors, such as traffic emissions, industrial activity and local sources, are likely to play a more important role.
- Among the studied pollutants, O3 showed the strongest dependence on meteorological conditions, although the overall predictive performance remained moderate.

---

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Matplotlib
- Seaborn
- SHAP
- Statsmodels
- Joblib
- Jupyter Notebook

---

## Installation

Clone the repository:

```bash
git clone https://github.com/mariazay/weather-impact-on-air-pollution.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Execute notebooks in the following order:

1. `01_data_preparation.ipynb`
2. `02_EDA.ipynb`
3. `03_modeling.ipynb`

---

## Results

The `reports/figures` directory contains selected visualizations generated during the analysis.

The final presentation is available in: `reports/Weather_Impact_on_Air_Pollution_in_Barcelona.pdf`

---

## Future Improvements

Potential extensions of the project include:

- Time-series forecasting
- Cross-validation and hyperparameter tuning
- Additional machine learning models (XGBoost, LightGBM)
- Weather lag optimization
- Interactive Plotly Dash dashboard

---

## Author

**MARIIA ZAITSEVA**

[LinkedIn](www.linkedin.com/in/mariia-zaitseva-da)

[GitHub](https://github.com/mariazay/weather-impact-on-air-pollution.git)