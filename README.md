# Predictive Forecasting of Care Load & Placement Demand

## Project Overview
A time-series forecasting and operational care-load analysis project using historical data from the U.S. Department of Health and Human Services (HHS) Unaccompanied Alien Children Program.

The project analyzes historical care population trends, evaluates forecasting techniques, and develops a 12-week baseline forecast to support operational capacity planning.

## Business Problem
Operational care environments require reliable estimates of future population levels to support capacity planning and resource allocation.

This project explores how historical reporting data can be used to:
- Understand changes in care population.
- Identify unusual increases and decreases.
- Evaluate time-series forecasting models.
- Generate short-term baseline forecasts.

## Dataset
- Source: HHS Unaccompanied Alien Children Program
- Historical period: January 2023 – December 2025
- Original records: 1,170 rows
- Cleaned records: 720 rows
- Main forecasting variable: Children in HHS Care

## Data Cleaning & Preparation
- Removed completely blank rows.
- Converted date and numeric columns into appropriate data types.
- Sorted records chronologically.
- Examined reporting-date gaps.
- Created weekly average time-series data.

## Exploratory Data Analysis
- Year-wise and month-wise trend analysis.
- Intake and discharge analysis.
- Population change analysis.
- Investigation of unusually large changes.
- Identification of a substantial shift in early 2025.

## Forecasting Models
The following approaches were evaluated:
- Naive Baseline
- Seasonal Naive
- ARIMA models
- Simple Exponential Smoothing
- Holt Linear Trend
- Damped Holt Trend
- Moving Average

## Model Evaluation

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| 2-Week Moving Average | 181.32 | 219.72 | 8.48% |
| Naive Baseline | 188.82 | 230.84 | 8.86% |
| ARIMA (0,1,1) | 200.07 | 247.25 | 9.41% |
| Damped Holt Trend | 341.08 | 396.39 | 15.90% |

The 2-week moving average achieved the lowest error among the comparable fixed-horizon models evaluated on the test set.

## 12-Week Forecast
A recursive 2-week moving average was used to generate a 12-week baseline forecast.

The forecast gradually stabilizes around 2,465 children in HHS care.

**Forecast cutoff:** December 21, 2025.

See `HHS_12_Week_Forecast.csv` for the forecast output.

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Statsmodels
- Scikit-learn
- Google Colab
- GitHub

## Limitations
- Forecasts are statistical estimates, not official HHS projections.
- Historical reporting gaps may affect interpretation.
- Sudden policy, operational, or reporting changes cannot be anticipated reliably by this baseline model.
- Results should be interpreted within the historical dataset's reporting context.

## Project Files
- `HHS_Care_Load_Forecasting.ipynb` — Complete analysis and forecasting workflow.
- `HHS_12_Week_Forecast.csv` — 12-week forecast output.

## Project 2: HHS Discharge Demand Forecasting

### Project Overview
Analyzed historical HHS discharge activity and developed a 12-week forecasting model to understand short-term discharge patterns and support operational planning.

### Key Analysis
- Data cleaning and preprocessing
- Weekly discharge trend analysis
- Year-wise and month-wise comparisons
- ADF stationarity testing
- First-order differencing
- Time-based 80/20 train-test split
- Forecasting model comparison
- 12-week future discharge forecasting

### Models Evaluated
- Naive Forecast
- 4-Week Moving Average
- ARIMA (1,1,1)
- Damped Holt Exponential Smoothing

### Best Model Performance

| Metric | 4-Week Moving Average |
|---|---:|
| MAE | 3.09 |
| RMSE | 4.51 |
| MAPE | 21.58% |

### Forecast Period
December 28, 2025 – March 15, 2026

### Key Finding
The 4-Week Moving Average achieved the lowest test error among the four evaluated models.

### Files
- `HHS_Discharge_Demand_Forecasting.ipynb`
- `HHS_12_Week_Discharge_Forecast.csv`

### Tools & Technologies
Python, Pandas, NumPy, Matplotlib, Statsmodels, Scikit-learn, Google Colab.

**Note:** Forecasts are based on historical data ending December 21, 2025. They are model estimates, not live operational data.

## Author
**Mohammad Nafees**

Data Analytics | Python | SQL | Power BI | Time-Series Forecasting
