# Relyx: Data-Driven Social Engagement & Relatability Analytics

An end-to-end social media analytics project that evaluates short-form video performance (`creator_B` Instagram Reels), quantifies audience relatability from real comments, stores structured data in MySQL, and provides a heuristic + scikit-learn baseline for virality assessment. Public metrics for a separate YouTube dataset (`youtube_creator_A`) are also collected via YouTube Data API v3 and displayed in a separate dashboard view.

## Architecture Overview

- **Instagram:** Instagram Insights (Manual Log) -> Python Cleaning & Metrics -> MySQL Database -> NLP Sentiment & Relatability / Scikit-learn Baseline / Streamlit (`app.py`) & Power BI Dashboards
- **YouTube (Separate):** YouTube Data API v3 (`YOUTUBE_API_KEY` env var) -> `outputs/youtube_videos.csv` -> Read-only Checks & Charts -> Separate YouTube view in Streamlit (`app.py`)

## Key Findings (Instagram Dataset: 12 `creator_B` Reels, 182 Real Anonymized Comments)

- **Top Performing Post:** `B09` recorded **3,024,437 views**, **23,800 shares**, and **5,200 saves**.
- **Dataset Alignment:** All 12 `post_id` values (`B01`–`B12`) are verified and aligned across `outputs/posts_metrics.csv`, `outputs/relatability_by_post.csv`, and `outputs/comments_tagged.csv`.
- **Sentiment & Relatability Breakdown (182 Real Comments, no usernames):**
  - **Positive:** 149 (`81.9%`) | **Neutral:** 29 (`15.9%`) | **Negative/Emotional:** 4 (`2.2%`)
  - **Relatable:** `Yes`: 34 (`18.7%`) | `No`: 148 (`81.3%`)
- **Post-Level Relatability (`outputs/relatability_by_post.csv`):**

| post_id | views | mapped_comments | relatable_pct |
| :--- | ---: | ---: | ---: |
| B01 | 13,153 | 1 | 0.0% |
| B02 | 33,811 | 5 | 20.0% |
| B03 | 43,038 | 18 | 11.1% |
| B04 | 46,824 | 8 | 50.0% |
| B05 | 41,098 | 18 | 0.0% |
| B06 | 208,129 | 8 | 25.0% |
| B07 | 198,231 | 9 | 22.2% |
| B08 | 44,242 | 7 | 14.3% |
| B09 | 3,024,437 | 40 | 5.0% |
| B10 | 467,394 | 9 | 22.2% |
| B11 | 471,727 | 10 | 0.0% |
| B12 | 174,041 | 49 | 36.7% |

- **Rule-based Validation (`check_sentiment.py`):** **31/31 (100%)** in-sample match on `hand_labels.csv` (legacy script).
- **Strategy Recommendation (`recommend.py`):**
  - Best Topic: `Fashion` (avg `viral_score`: `0.1804`)
  - Best Hook: `Visual` (avg `viral_score`: `0.1039`)
  - Best Posting Time: `Day (before 18:00)` (avg `viral_score`: `0.1867`)
  - Best Format: `Short` (avg `viral_score`: `0.0933`)
- **ML Baseline (`ml_baseline.py` — Ridge Regression + LOOCV):**
  - `MAE`: **0.0171** | `RMSE`: **0.0231** (evaluated across 12 Reels as a technical benchmark).
- **External Context (`trends.py`):** 53 weeks of Google Trends data (India) for `Social Anxiety`, `Dating`, and `Exam Stress`.

## Relyx - YouTube Public Metrics (Separate Dataset: 22 `youtube_creator_A` Videos)

We also brought in public metrics for 22 YouTube videos under the label `youtube_creator_A` using the YouTube Data API v3 and saved them in their own file, `outputs/youtube_videos.csv` (14 columns). Module 1 mentions YouTube Data, though it is not listed in the main stack table, so we installed `google-api-python-client` as an extra library. We did not touch or mix these records with the Instagram files or `creator_B`'s A/B test.

To keep things private, only the 11-character `video_id` and `youtube_creator_A` label are stored—no usernames, channel names, video titles, `channel_id`, or full URLs. The API key is read only from the `YOUTUBE_API_KEY` environment variable. Because the YouTube API does not provide shares, saves, average watch time, or retention, those fields are kept as `unknown` (76 unknown cells out of 308 total, including 5 videos with unavailable likes).

Instagram's `viral_score` formula is not applied to YouTube, and we do not compare YouTube and Instagram directly. Across the 17 videos with valid likes and views, `likes_per_view` ranges from **0.004630** to **0.083833**, with a mean of **0.023111** and a median of **0.015462**. By length, **17** videos are `Long` (60s+), **1** is `Medium` (31–59s), and **4** are `Short` (1–30s); formal teacher approval for these duration cut-offs is still pending.

## Tech Stack

- **Data Processing & Analysis:** Python 3.12, Pandas, NumPy
- **Statistical Modeling & ML:** Scikit-learn (`Ridge`, `LeaveOneOut` CV)
- **NLP:** Rule-based linguistic & emoji sentiment/relatability tagging (`creator_B_comments_nlp.csv`, `outputs/comments_tagged.csv`)
- **Database:** MySQL 8.0 (`outputs/social_engagement_mysql.sql`)
- **YouTube API (Additional Library):** `google-api-python-client` (YouTube Data API v3)
- **Visualization & BI:** Streamlit (`app.py`), Plotly, Matplotlib, Seaborn
- **Trend Context:** `pytrends` (Google Trends)

## How to Run

> **Important:** The Streamlit dashboard (`app.py`) reads directly from the pre-generated, verified CSVs in `outputs/` (`creator_B`: `B01`–`B12`, 182 anonymized comments) and `outputs/youtube_videos.csv`. **Do not re-run legacy `clean.py` or `sentiment.py`**, as they require local `posts.csv`/`comments.csv` or overwrite `outputs/` with an older schema.

1. Install dependencies: `pip install -r requirements.txt`
2. *(Optional)* Refresh YouTube metrics: copy `.env.example` to `.env`, set your own `YOUTUBE_API_KEY` environment variable, then run `python youtube_test.py`, `python youtube_fetch.py`, `python youtube_check.py`, and `python youtube_charts.py`
3. Database Setup: Open `outputs/social_engagement_mysql.sql` in **MySQL Workbench** and execute it.
4. Launch Dashboard: `streamlit run app.py` (use the top switcher to view `Instagram (creator_B)` or `YouTube (youtube_creator_A)` separately; YouTube also includes a read-only `Live Lookup` tab using 1 quota unit per call with no CSV writes).

## Limitations & Roadmap

- **Sample Size (Instagram):** With 12 Reels (all `Short` format), formal A/B testing (`Short` vs `Long`) is not possible, and the ML model serves strictly as a benchmark.
- **Data Collection (Instagram):** Manual Insights entry was used instead of scraping to respect platform terms and capture private metrics (`Shares`, `Saves`, `Reach`).
- **YouTube API Limitations:** Public API data excludes shares, saves, average watch time, and retention (`unknown`). Duration cut-offs (Short 1–30s, Medium 31–59s, Long 60s+) have not yet received formal teacher approval.
- **Next Steps:** Connect to the official **Instagram Graph API** for automated ETL ingestion into MySQL, expand dataset size to 200+ Reels, and deploy `app.py` publicly.

## Visuals & Charts

### Instagram — Viral Score by Topic
![Instagram — Viral Score by Topic](outputs/charts/viral_by_topic.png)

### Instagram — Save-to-Share Ratio by Topic
![Instagram — Save-to-Share Ratio by Topic](outputs/charts/save_to_share_by_topic.png)

### Instagram — Viral Score by Format (Reels)
![Instagram — Viral Score by Format (Reels)](outputs/charts/viral_by_format_reels.png)

### YouTube — Videos by Format (youtube_creator_A)
![YouTube — Videos by Format](outputs/youtube_charts/yt_format_counts.png)

### YouTube — Views by video_id
![YouTube — Views by video_id](outputs/youtube_charts/yt_views_by_video.png)

### YouTube — likes_per_view (No Direct Comparison with Instagram)
![YouTube — likes_per_view](outputs/youtube_charts/yt_likes_per_view.png)

