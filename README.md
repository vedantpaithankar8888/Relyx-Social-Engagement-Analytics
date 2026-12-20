# Relyx — Data-Driven Social Engagement & Relatability Analytics

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![MySQL](https://img.shields.io/badge/Database-MySQL%208.0-4479A1?logo=mysql&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/ML-Scikit--learn-F7931E?logo=scikit-learn&logoColor=white)
![YouTube API](https://img.shields.io/badge/API-YouTube%20Data%20v3-FF0000?logo=youtube&logoColor=white)

**Relyx** is an end-to-end social media analytics and relatability tracking project built around two **strictly separated** datasets:

1. **Relyx - Instagram Engagement Analytics (`creator_B`):** 12 manually audited Reels (`B01`–`B12`) from Instagram Insights paired with 182 real anonymized comments, NLP sentiment/relatability tagging, MySQL storage, and a Ridge Regression virality benchmark.
2. **Relyx - YouTube Public Metrics (`youtube_creator_A`):** 22 videos collected read-only via the **YouTube Data API v3**, audited for API-level missing fields without imputing zeros, and served in an isolated dashboard view.

> **Core Analytical Principle:** The two platforms are stored in separate CSV files, modeled separately, and displayed under separate switcher views inside `app.py`. Their metrics are **never merged or compared directly**.

---

## System Architecture

```text
[ Instagram Track: creator_B ]
Instagram Insights (Manual Audit) + 182 Anonymized Comments
        │
        ▼
Python Pipeline (clean.py → viral.py → sentiment.py → trends.py)
        │
        ├──► outputs/posts_metrics.csv & comments_tagged.csv
        ├──► ml_baseline.py (Ridge Regression + LOOCV)
        ├──► make_mysql.py  ──► MySQL 8.0 (InnoDB, utf8mb4) + analytics_queries.sql
        └──► app.py (Streamlit: Relyx - Instagram Engagement Analytics)

[ YouTube Track: youtube_creator_A (Isolated) ]
YouTube Data API v3 (YOUTUBE_API_KEY via .env)
        │
        ▼
youtube_fetch.py ──► outputs/youtube_videos.csv (14 columns, 76 'unknown' cells preserved)
        │
        ├──► youtube_check.py & youtube_charts.py
        └──► app.py (Streamlit: Relyx - YouTube Public Metrics + Read-only Live Lookup)
```

---

## At a Glance: Key Results

### Instagram Reels (`creator_B`)

| Metric | Value | Notes |
| --- | --- | --- |
| **Total Views** | `4,766,125` | 12 Reels (`B01`–`B12`), all Short format |
| **Total Shares / Saves / Follows** | `49,463` / `13,125` / `557` | Captured manually from Insights |
| **Top Performing Reel** | `B09` | `3,024,437` views · `23,800` shares · `5,200` saves |
| **Avg `viral_score`** | `0.0933` | Across all 12 Short-format Reels |
| **Comment Sentiment (`n = 182`)** | `81.9%` Positive | 149 Positive · 29 Neutral (`15.9%`) · 4 Negative/Emotional (`2.2%`) |
| **Relatability Tagging (`n = 182`)** | `18.7%` Relatable | 34 `Yes` · 148 `No` (`81.3%`) |
| **ML Benchmark (Ridge + LOOCV)** | MAE `0.0267` · RMSE `0.0345` | Evaluated directly on `outputs/posts_metrics.csv` |

**Topic Averages (`viral_score`):** Fashion (`0.1804`, n=1) · Haldi (`0.1634`, n=1) · Devotional (`0.1431`, n=2) · Event (`0.0706`, n=1) · Wedding (`0.0599`, n=7)

### YouTube Public Metrics (`youtube_creator_A`)

| Metric | Value | Notes |
| --- | --- | --- |
| **Videos Analyzed** | `22` | Read-only YouTube Data API v3 (`outputs/youtube_videos.csv`) |
| **Total Views / Likes / Comments** | `104,850,645` / `1,123,610` / `29,883` | Raw public totals |
| **Missing API Fields** | `76 / 308` cells (`unknown`) | Shares, saves, watch time & 5 hidden like counts — not zero-filled |
| **`likes_per_view` (`n = 17`)** | Median `0.015462` | Mean `0.023111` · Range `0.004630` – `0.083833` |
| **Duration Breakdown** | `17` Long · `1` Medium · `4` Short | Short 1–30s, Medium 31–59s, Long 60s+ *(teacher approval pending)* |

---

## Engineering & Data Integrity Highlights

Rather than just running scripts on clean dummy data, several real-world data issues were identified and fixed before final submission:

- **Post ID Alignment Fix:** Caught and resolved an ID mismatch where 11 of 12 `post_id` labels were misaligned between `outputs/posts_metrics.csv` and `outputs/relatability_by_post.csv` (e.g., `B03` and `B09` were swapped). Re-aligned every Reel by exact `views` count across all CSVs.
- **ML Pipeline Consistency:** Updated `ml_baseline.py` and `predict_viral.py` to load `outputs/posts_metrics.csv` directly instead of falling back to an alternate formula, ensuring exact parity with `viral.py` (`MAE: 0.0267`, `RMSE: 0.0345`).
- **SQL & Encoding Hygiene:** Configured MySQL tables with `ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci`, stripped UTF-8 BOMs, and aligned `outputs/analytics_queries.sql` to filter `predicted_label = 'Yes'` against the generated schema.
- **Zero-Imputation Discipline (YouTube):** Preserved unavailable API fields (`shares`, `saves`, `avg_watch_time_sec`, and hidden likes) explicitly as `unknown` instead of filling them with `0`, preventing false averages.
- **Dashboard UX Guardrail (`app.py`):** Fixed Streamlit sidebar filter logic so empty topic/hook selections safely show all 12 posts instead of collapsing to `0 of 12 posts` or triggering Session State warnings.
- **Privacy & Secret Management:** Stripped all Instagram `@username` handles; stored only 11-character YouTube `video_id`s (no channel names, titles, `channel_id`, or URLs); loaded `YOUTUBE_API_KEY` solely from environment variables (`.env` excluded, only empty `.env.example` committed).

---

## Post-Level Instagram Summary (`B01`–`B12`)

| post_id | Views | Comments | Relatable % | `viral_score` |
| :--- | ---: | ---: | ---: | ---: |
| `B01` | 13,153 | 1 | 0.0% | 0.0572 |
| `B02` | 33,811 | 5 | 20.0% | 0.0391 |
| `B03` | 43,038 | 18 | 11.1% | 0.0857 |
| `B04` | 46,824 | 8 | 50.0% | 0.0604 |
| `B05` | 41,098 | 18 | 0.0% | 0.0995 |
| `B06` | 208,129 | 8 | 25.0% | 0.0527 |
| `B07` | 198,231 | 9 | 22.2% | 0.1634 |
| `B08` | 44,242 | 7 | 14.3% | 0.0706 |
| `B09` | 3,024,437 | 40 | 5.0% | 0.0479 |
| `B10` | 467,394 | 9 | 22.2% | 0.1804 |
| `B11` | 471,727 | 10 | 0.0% | 0.0759 |
| `B12` | 174,041 | 49 | 36.7% | 0.1867 |

---

## Visuals & Charts

### Instagram — Viral Score by Topic
![Instagram — Viral Score by Topic](outputs/charts/viral_by_topic.png)

### Instagram — Save-to-Share Ratio by Topic
![Instagram — Save-to-Share Ratio by Topic](outputs/charts/save_to_share_by_topic.png)

### Instagram — Viral Score by Format (Reels)
![Instagram — Viral Score by Format (Reels)](outputs/charts/viral_by_format_reels.png)

### YouTube — Videos by Format (`youtube_creator_A`)
![YouTube — Videos by Format](outputs/youtube_charts/yt_format_counts.png)

### YouTube — Views by `video_id`
![YouTube — Views by video_id](outputs/youtube_charts/yt_views_by_video.png)

### YouTube — `likes_per_view` (No Direct Comparison with Instagram)
![YouTube — likes_per_view](outputs/youtube_charts/yt_likes_per_view.png)

---

## Repository Map

| File / Folder | Role |
| --- | --- |
| `app.py` | Streamlit dashboard with isolated Instagram & YouTube switcher views |
| `ml_baseline.py` | Ridge Regression + LOOCV benchmark on `outputs/posts_metrics.csv` |
| `predict_viral.py` | Prediction utility aligned with `outputs/posts_metrics.csv` |
| `make_mysql.py` | Generates `outputs/social_engagement_mysql.sql` (`InnoDB`, `utf8mb4`) |
| `outputs/analytics_queries.sql` | Pre-written SQL queries for engagement & relatability analysis |
| `youtube_fetch.py` / `youtube_check.py` / `youtube_charts.py` | YouTube Data API v3 ingestion, data-quality checks, and charts |
| `trends.py` / `forecast_trends.py` | 53-week Google Trends context for India (`Social Anxiety`, `Dating`, `Exam Stress`) |
| `clean.py` / `viral.py` / `sentiment.py` / `recommend.py` | Instagram preprocessing, scoring, NLP tagging, and rule-based strategy scripts |
| `outputs/` | Verified CSV outputs, SQL scripts, and generated PNG charts |
| `.env.example` | Empty environment template for `YOUTUBE_API_KEY` |

---

## Quickstart (Run Locally)

> **Note:** `app.py` reads directly from the verified pre-generated CSVs in `outputs/`. You do **not** need to re-run legacy `clean.py` or `sentiment.py` to launch the dashboard.

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch the interactive dashboard
streamlit run app.py
```

**Optional — Database & YouTube API:**
- **MySQL:** Open `outputs/social_engagement_mysql.sql` in **MySQL Workbench** and execute it, then run queries from `outputs/analytics_queries.sql`.
- **YouTube Live Lookup / Refresh:** Copy `.env.example` to `.env`, add your `YOUTUBE_API_KEY`, and run `python youtube_test.py` → `python youtube_fetch.py` → `python youtube_check.py`.

---

## Limitations & Roadmap

- **Small Instagram sample:** With 12 Reels (all Short, 0 Long), formal Short vs. Long A/B testing is not yet statistically valid, and the Ridge model serves as a small-scale technical benchmark.
- **Pending approval:** Duration cut-offs (Short 1–30s, Medium 31–59s, Long 60s+) are awaiting formal teacher approval.
- **Next steps:** Automate ingestion via the official Instagram Graph API into MySQL, expand the dataset to 200+ Reels, and deploy `app.py` online.
