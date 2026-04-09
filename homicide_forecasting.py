import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_absolute_error, mean_squared_error

# ==========================================
# 1. DATA LOADING
# ==========================================

file_name = 'Global_Homicide_Rate_1970_2025.csv'

try:
    df = pd.read_csv(file_name)
except FileNotFoundError:
    print(f"Error: File '{file_name}' not found.")
    exit()

# Detect delimiter
if df.shape[1] < 2:
    try:
        df = pd.read_csv(file_name, sep=';')
    except:
        try:
            df = pd.read_csv(file_name, sep='\t')
        except:
            print("Error: Could not parse file.")
            exit()

# Clean Commas
sample_val = df.iloc[0, 1]
if isinstance(sample_val, str) and ',' in sample_val:
    cols = df.columns.drop('Year')
    for col in cols:
        df[col] = df[col].astype(str).str.replace(',', '.').astype(float)
else:
    cols = df.columns.drop('Year')
    df[cols] = df[cols].astype(float)

# Set Index to Year (Do NOT force frequency to avoid gaps causing errors)
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df = df.set_index('Year').sort_index()

# ==========================================
# 2. FORECASTING FUNCTION
# ==========================================

def forecast_country(country_name, years_to_predict=5):
    print(f"\n--- Forecasting for {country_name} ---")
    
    # Prepare data for this country
    data = df[country_name].dropna()
    
    if len(data) < 10:
        print(f"Not enough data for {country_name}")
        return None, None
    
    # Split: Train on all data
    train = data
    
    # Fit Model
    try:
        model = ExponentialSmoothing(train, trend='add', seasonal=None).fit()
        forecast = model.forecast(years_to_predict)
    except Exception as e:
        print(f"Model fitting failed for {country_name}: {e}")
        return None, None

    # Print Forecast
    print(f"Forecast for {years_to_predict} years:")
    for year, rate in forecast.items():
        print(f"  {int(year)}: {rate:.2f}") # FIXED LINE
        
    return train, forecast

# ==========================================
# 3. RUN FORECASTS
# ==========================================

# Forecast South Africa and Colombia
sa_train, sa_forecast = forecast_country('South_Africa', years_to_predict=5)
col_train, col_forecast = forecast_country('Colombia', years_to_predict=5)

# ==========================================
# 4. VISUALIZATION
# ==========================================

fig, axes = plt.subplots(2, 1, figsize=(12, 10))

# --- Plot 1: South Africa ---
if sa_train is not None:
    axes[0].plot(sa_train.index, sa_train, label='Historical (1970-2025)', color='blue', marker='o')
    axes[0].plot(sa_forecast.index, sa_forecast, label='Forecast (2026-2030)', color='red', linestyle='--', marker='x')
    axes[0].set_title('South Africa Homicide Rate Forecast', fontsize=14)
    axes[0].set_ylabel('Rate per 100k')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

# --- Plot 2: Colombia ---
if col_train is not None:
    axes[1].plot(col_train.index, col_train, label='Historical (1970-2025)', color='green', marker='o')
    axes[1].plot(col_forecast.index, col_forecast, label='Forecast (2026-2030)', color='orange', linestyle='--', marker='x')
    axes[1].set_title('Colombia Homicide Rate Forecast', fontsize=14)
    axes[1].set_ylabel('Rate per 100k')
    axes[1].set_xlabel('Year')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('homicide_forecasts.png', dpi=300)
plt.show()

print("\n✅ Forecasting Complete. Check 'homicide_forecasts.png'.")