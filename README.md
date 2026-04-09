# 🔮 The Future of Safety: Homicide Rate Forecasting (2026-2030)

A predictive modeling project utilizing time series analysis to forecast future crime trends based on 50 years of historical data.

## 📊 Project Overview

Can we predict the future of violent crime? This project applies the Holt-Winters Exponential Smoothing model to historical homicide data (1970–2025) to generate 5-year forecasts for two critical nations: South Africa and Colombia.

## 📈 Dataset

-   **Source:** UNODC & Our World in Data.
-   **Focus:** South Africa & Colombia.
-   **Timeframe:** 1970 – 2025 (Training), 2026 – 2030 (Forecast).

## 🛠️ Methodology

1.  **Time Series Preparation:** Isolated yearly data for each country and sorted chronologically.
2.  **Model Selection:** Utilized **Holt-Winters Exponential Smoothing** with an additive trend and no seasonality (appropriate for yearly data).
3.  **Forecasting:** Trained the model on the full historical dataset and projected values 5 years into the future.
4.  **Visualization:** Plotted historical data (1970–2025) alongside projected data (2026–2030) to visualize expected trajectories.

## 🚀 Key Findings

![forecast screenshot](homicide_forecasts.png)
-   **South Africa (Stagnation):** The model forecasts a flat line around **30.40**, indicating that unless there is a major policy intervention, the homicide rate is likely to remain persistently high and stable.
-   **Colombia (Slight Increase):** The model forecasts an upward trend, rising from **30.50** to **30.89** by 2030. This suggests that the recent increases in violence may continue if current conditions persist.

## 📁 Files Included

-   `homicide_forecasting.py`: Script for model training and forecasting.
-   `homicide_forecasts.png`: Dual-line chart showing historical rates and future projections.

## 🏃 Running the Project

1.  Ensure `Global_Homicide_Rate_1970_2025.csv` is in the folder.
2.  Run the script: `python homicide_forecasting.py`
