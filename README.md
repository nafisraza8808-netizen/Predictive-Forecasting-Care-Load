# Predictive Forecasting of Care Load & Discharge Demand

**Time-Series Forecasting | Operational Analytics | Python | Machine Learning**

A data analytics project exploring historical care population trends and discharge activity using publicly available data from the U.S. Department of Health and Human Services (HHS) Unaccompanied Alien Children Program.

The repository contains two forecasting studies designed to support short-term operational planning through historical data analysis and model evaluation.

---

## Live Interactive Dashboard

Explore the deployed Streamlit dashboard:

**[Open HHS Care Load & Discharge Demand Forecasting Dashboard](https://predictive-forecasting-care-load-gvfkjsnkfzafn3jkpymcgg.streamlit.app/)**

The dashboard displays the 12-week care-load and discharge forecasts, model evaluation metrics, and key analytical insights. It uses saved forecast outputs and is not connected to a live HHS data feed.

---

## Project Overview

This project focuses on two operational forecasting problems:

1. **Care Load Forecasting:** Analyze and forecast the number of children in HHS care.
2. **Discharge Demand Forecasting:** Analyze historical discharge activity and forecast short-term discharge levels.

The analysis evaluates statistical forecasting techniques and compares model performance using time-based train/test evaluation.

## Dataset

- **Source:** HHS Unaccompanied Alien Children Program
- **Historical Period:** January 2023 – December 2025
- **Original Dataset:** 1,170 rows × 6 columns
- **Usable Records After Cleaning:** 720
- **Data Frequency:** Daily reporting records, aggregated into weekly observations for forecasting.

## Project 1: Care Load Predictive Forecasting

### Objective

Analyze historical changes in the number of children in HHS care and develop a 12-week baseline forecast to support operational capacity planning.

### Key Activities

- Data cleaning and preprocessing.
- Historical trend and exploratory data analysis.
- Weekly time-series aggregation.
- Stationarity testing using the Augmented Dickey-Fuller (ADF) test.
- Time-based training and testing.
- Forecasting model comparison.
- 12-week recursive forecasting.

### Model Evaluation

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| 2-Week Moving Average | 181.32 | 219.72 | 8.48% |
| Naive Baseline | 188.82 | 230.84 | 8.86% |
| ARIMA (0,1,1) | 200.07 | 247.25 | 9.41% |
| Damped Holt | 341.08 | 396.39 | 15.90% |

**Best-performing evaluated model:** 2-Week Moving Average.

### Forecast Output

A 12-week recursive baseline forecast was generated using the 2-week moving average model.

The forecast gradually stabilizes around 2,465 children in HHS care.

- Forecast cutoff: December 21, 2025.
- Output file: `HHS_12_Week_Forecast.csv`

---

## Project 2: HHS Discharge Demand Forecasting

### Objective

Analyze historical children discharged from HHS care, identify monthly and weekly patterns, and evaluate forecasting models for short-term operational planning.

### Key Activities

- Discharge data cleaning and preprocessing.
- Weekly and monthly trend analysis.
- Year-wise monthly comparison.
- Stationarity testing using ADF.
- Time-based train/test split.
- Statistical forecasting model comparison.
- 12-week recursive forecast generation.

### Model Evaluation

All models were evaluated on the same 31-week test period.

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| 4-Week Moving Average | 3.09 | 4.51 | 21.58% |
| Naive Baseline | 3.23 | 4.69 | 22.04% |
| ARIMA (1,1,1) | 3.18 | 4.63 | 21.84% |
| Damped Holt | 35.74 | 39.08 | 327.88% |

**Best-performing evaluated model:** 4-Week Moving Average.

### Forecast Output

A 12-week recursive forecast was generated using the 4-week moving average model.

- Forecast period: December 28, 2025 – March 15, 2026.
- Forecast values stabilize around 9–10.
- Output file: `HHS_12_Week_Discharge_Forecast.csv`

**Important measurement note:** The discharge time series represents the average daily discharge value across the available reporting days within each week. It is not the total number of discharges for the entire week.

---

## Technologies & Tools

- Python
- Pandas
- NumPy
- Matplotlib
- Statsmodels
- Scikit-learn
- Streamlit
- Plotly
- Google Colab
- GitHub

## Repository Structure

```text
Predictive-Forecasting-Care-Load/
│
├── Care_Load_Predictive_Forecasting.ipynb
├── HHS_12_Week_Forecast.csv
│
├── HHS_Discharge_Demand_Forecasting.ipynb
├── HHS_12_Week_Discharge_Forecast.csv
│
├── app.py
├── requirements.txt
└── README.md
```

## Key Findings

- The 2-week moving average performed best among the evaluated fixed-horizon care-load models.
- The 4-week moving average achieved the lowest MAE and RMSE among the evaluated discharge models.
- First differencing improved stationarity in the analyzed weekly time series.
- Forecast performance varies across models and forecasting targets.
- Forecast errors should be considered when interpreting operational estimates.

## Limitations

- Forecasts are statistical estimates, not official HHS projections.
- The analysis uses historical data and does not connect to a live HHS data feed.
- Reporting gaps and changes in operational conditions may affect results.
- The discharge forecast has a MAPE of 21.58%, indicating meaningful relative prediction error.
- Forecasts should be used as analytical reference points rather than definitive operational decisions.

## Author

**Mohammad Nafees**

Aspiring Data Analyst | Python | SQL | Power BI | Data Analytics | Time-Series Forecasting

---

*This project was developed for educational and portfolio purposes.*
