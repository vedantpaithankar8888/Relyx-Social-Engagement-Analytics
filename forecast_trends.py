import os
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

trends_path = "outputs/trends.csv"
if not os.path.exists(trends_path):
    raise FileNotFoundError(f"Missing {trends_path}. Run trends.py first.")

df = pd.read_csv(trends_path)
date_col = df.columns[0]
df[date_col] = pd.to_datetime(df[date_col])
df = df.sort_values(date_col).reset_index(drop=True)

# Identify numeric keyword columns
value_cols = [c for c in df.columns[1:] if pd.api.types.is_numeric_dtype(df[c])]

n = len(df)
X_hist = np.arange(n).reshape(-1, 1)
horizon = 4  # Forecast next 4 weeks
X_future = np.arange(n, n + horizon).reshape(-1, 1)

last_date = df[date_col].iloc[-1]
future_dates = [last_date + pd.Timedelta(weeks=i) for i in range(1, horizon + 1)]

rows = []
for col in value_cols:
    y = df[col].fillna(0).values
    model = LinearRegression()
    model.fit(X_hist, y)
    preds = np.clip(model.predict(X_future), 0, 100)
    for d, p in zip(future_dates, preds):
        rows.append({
            "date": d.strftime("%Y-%m-%d"),
            "keyword": col,
            "forecast_interest": round(float(p), 2),
            "slope_per_week": round(float(model.coef_[0]), 4),
            "trend_direction": "Rising" if model.coef_[0] > 0.05 else ("Falling" if model.coef_[0] < -0.05 else "Stable")
        })

forecast_df = pd.DataFrame(rows)
os.makedirs("outputs", exist_ok=True)
out_path = "outputs/trends_forecast.csv"
forecast_df.to_csv(out_path, index=False, encoding="utf-8-sig")

print(f"\nSaved 4-week forecast to {out_path}")
print(forecast_df.groupby("keyword")[["slope_per_week", "trend_direction"]].first().to_string())
