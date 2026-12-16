
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="HHS Care Load Forecasting",
    page_icon="📊",
    layout="wide"
)

st.title("HHS Care Load & Discharge Demand Forecasting")
st.caption("Predictive Analytics | Time-Series Forecasting | Operational Insights")

st.markdown("""
This dashboard presents two forecasting studies using HHS Unaccompanied
Alien Children Program data. It compares model performance and displays
12-week forecast outputs.
""")

# Load forecast files
@st.cache_data
def load_data(file_name):
    path = Path(file_name)
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()

care = load_data("HHS_12_Week_Forecast.csv")
discharge = load_data("HHS_12_Week_Discharge_Forecast.csv")

st.divider()
st.subheader("Forecast Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Forecast Horizon", "12 Weeks")
col2.metric("Care Load Model", "2-Week Moving Average")
col3.metric("Discharge Model", "4-Week Moving Average")

st.divider()

def show_forecast(data, heading, chart_title):
    st.subheader(heading)

    if data.empty:
        st.warning("Forecast CSV file not found. Please check the repository files.")
        return

    st.dataframe(data, use_container_width=True)

    date_col = next(
        (c for c in data.columns if "date" in c.lower()),
        None
    )

    value_col = next(
        (c for c in data.columns if any(
            word in c.lower()
            for word in ["forecast", "predicted", "prediction"]
        )),
        None
    )

    if value_col is None:
        numeric_cols = data.select_dtypes(include="number").columns.tolist()
        value_col = numeric_cols[-1] if numeric_cols else None

    if date_col and value_col:
        plot_data = data.copy()
        plot_data[date_col] = pd.to_datetime(
            plot_data[date_col], errors="coerce"
        )

        fig = px.line(
            plot_data,
            x=date_col,
            y=value_col,
            markers=True,
            title=chart_title
        )
        fig.update_layout(
            template="plotly_white",
            xaxis_title="Forecast Date",
            yaxis_title="Forecast Value"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Could not identify date and forecast columns automatically.")

show_forecast(
    care,
    "1. HHS Care Load Forecast",
    "12-Week Care Load Forecast"
)

st.divider()

show_forecast(
    discharge,
    "2. HHS Discharge Demand Forecast",
    "12-Week Discharge Forecast"
)

st.divider()
st.subheader("Model Performance Comparison")

st.markdown("**Care Load Forecasting**")

care_metrics = pd.DataFrame({
    "Model": [
        "2-Week Moving Average",
        "Naive Baseline",
        "ARIMA(0,1,1)",
        "Damped Holt"
    ],
    "MAE": [181.32, 188.82, 200.07, 341.08],
    "RMSE": [219.72, 230.84, 247.25, 396.39],
    "MAPE (%)": [8.48, 8.86, 9.41, 15.90]
})

st.dataframe(care_metrics, hide_index=True, use_container_width=True)

st.markdown("**Discharge Demand Forecasting**")

discharge_metrics = pd.DataFrame({
    "Model": [
        "4-Week Moving Average",
        "Naive Baseline",
        "ARIMA(1,1,1)",
        "Damped Holt"
    ],
    "MAE": [3.09, 3.23, 3.18, 35.74],
    "RMSE": [4.51, 4.69, 4.63, 39.08],
    "MAPE (%)": [21.58, 22.04, 21.84, 327.88]
})

st.dataframe(
    discharge_metrics,
    hide_index=True,
    use_container_width=True
)

st.divider()
st.subheader("Key Analytical Insights")

st.markdown("""
- The 2-week moving average achieved the lowest MAE and RMSE
  among evaluated care-load models.
- The 4-week moving average performed best among evaluated
  discharge-demand models.
- The discharge forecast has greater relative uncertainty.
- Forecast outputs are analytical estimates, not guaranteed outcomes.
""")

st.warning("""
**Important Measurement Note:** Discharge forecasts represent the
weekly average of daily discharge reporting values, not total weekly
discharges. The discharge model's MAPE is 21.58%, so its forecasts
should be interpreted with caution.
""")

st.info("""
**Data Availability:** This dashboard displays saved forecast outputs
and model evaluation results. It does not connect to a live HHS data feed.
""")

st.caption("Developed as a Data Analytics Portfolio Project | Python • Pandas • Statsmodels • Streamlit • Plotly")
