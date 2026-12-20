import os
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import Ridge
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

path = "outputs/viral_posts.csv" if os.path.exists("outputs/viral_posts.csv") else "posts.csv"
df = pd.read_csv("outputs/posts_metrics.csv", encoding="utf-8-sig")

if "creator" in df.columns:
    df = df[df["creator"] == "creator_B"].copy()

if "viral_score" not in df.columns:
    views = df["views"].replace(0, np.nan)
    df["viral_score"] = ((df["shares"].fillna(0) * 2 + df["saves"].fillna(0) * 1.5) / views).fillna(0)

def get_time_slot(t):
    try:
        return "Day" if int(str(t).split(":")[0]) < 18 else "Night"
    except Exception:
        return "Day"

df["time_slot"] = df["post_time"].apply(get_time_slot) if "post_time" in df.columns else "Day"
df["duration_sec"] = pd.to_numeric(df.get("duration_sec", 20), errors="coerce").fillna(20)
df["caption_words"] = pd.to_numeric(df.get("caption_words", 10), errors="coerce").fillna(10)
df["topic"] = df.get("topic", "General")
df["hook"] = df.get("hook", "Visual")

features_cat = ["topic", "hook", "time_slot"]
features_num = ["duration_sec", "caption_words"]
X = df[features_cat + features_num]
y = df["viral_score"].astype(float).values

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), features_cat),
        ("num", StandardScaler(), features_num),
    ]
)

model = Pipeline([("prep", preprocessor), ("reg", Ridge(alpha=5.0))])
y_pred = np.clip(cross_val_predict(model, X, y, cv=LeaveOneOut()), 0, None)

mae = mean_absolute_error(y, y_pred)
rmse = root_mean_squared_error(y, y_pred)

os.makedirs("outputs", exist_ok=True)
out_df = df[["post_id", "topic", "hook", "time_slot"]].copy()
out_df["actual_viral_score"] = np.round(y, 4)
out_df["ml_pred_viral_score"] = np.round(y_pred, 4)
out_df["abs_error"] = np.round(np.abs(y - y_pred), 4)
out_path = "outputs/ml_baseline_predictions.csv"
out_df.to_csv(out_path, index=False, encoding="utf-8-sig")

print(f"\nRidge + LOOCV Baseline | Samples: {len(df)} | MAE: {mae:.4f} | RMSE: {rmse:.4f}")
print(f"Saved predictions to {out_path}\n")
print(out_df.to_string(index=False))
