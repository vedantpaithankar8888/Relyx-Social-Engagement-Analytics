<div align="center">

# Relyx
### Data-Driven Social Engagement & Relatability Analytics

<p>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL"/>
  <img src="https://img.shields.io/badge/scikit--learn-Ridge%20ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/YouTube%20Data%20API-v3-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube API"/>
  <img src="https://img.shields.io/badge/Pandas-NumPy-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"/>
  <img src="https://img.shields.io/badge/Plotly-Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly"/>
</p>


<p align="center">
  <a href="https://relyx-analytics.streamlit.app" target="_blank">
    <img src="https://img.shields.io/badge/Live%20Demo-relyx--analytics.streamlit.app-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo"/>
  </a>
</p>

<p align="center">
  <img src="outputs/dashboard_preview.png" alt="Relyx Live Dashboard Preview" width="90%" />
</p>



<p>
  <b>Dual-Platform Short-Form Video Intelligence</b> · Anonymized NLP Relatability Tagging · Isolated API Auditing · Interactive BI
</p>

</div>

---

## System Architecture

Both platforms are engineered as **strictly isolated pipelines** so private Instagram Insights metrics and public YouTube API metrics are never merged or falsely compared.

```mermaid
flowchart LR
    subgraph IG["Instagram Track · creator_B (Manual Audit)"]
        A1["12 Reels + 182 Comments<br/>(Anonymized, no @usernames)"] --> A2["Python ETL<br/>clean.py · viral.py · sentiment.py"]
        A2 --> A3["outputs/posts_metrics.csv<br/>outputs/comments_tagged.csv"]
        A3 --> A4["ml_baseline.py<br/>Ridge Regression + LOOCV"]
        A3 --> A5["make_mysql.py<br/>MySQL 8.0 (InnoDB · utf8mb4)"]
    end

    subgraph YT["YouTube Track · youtube_creator_A (Isolated)"]
        B1["YouTube Data API v3<br/>(YOUTUBE_API_KEY via .env)"] --> B2["youtube_fetch.py<br/>(22 videos · 14 cols)"]
        B2 --> B3["outputs/youtube_videos.csv<br/>(76 'unknown' cells preserved)"]
        B3 --> B4["youtube_check.py<br/>youtube_charts.py"]
    end

    A4 --> DB["app.py · Streamlit Dashboard<br/>(Relyx - Instagram Engagement Analytics)"]
    A5 --> DB
    B4 --> DB2["app.py · Streamlit Dashboard<br/>(Relyx - YouTube Public Metrics + Live Lookup)"]
```

---

## Executive Snapshot

| Platform | Dataset | Total Reach / Views | Core Signal | Model / Data Quality |
| :--- | :--- | ---: | :--- | :--- |
| **Instagram** (`creator_B`) | 12 Reels · 182 Comments | `4,766,125` views | Avg `viral_score`: **`0.0933`**<br/>Relatable: **`18.7%`** (`34` Yes / `148` No) | Ridge + LOOCV: **MAE `0.0267`** · **RMSE `0.0345`** |
| **YouTube** (`youtube_creator_A`) | 22 Videos (API v3) | `104,850,645` views | Median `likes_per_view`: **`0.015462`**<br/>Mean: `0.023111` (`n = 17`) | **`76 / 308`** API cells preserved as `unknown` (no zero-fill) |

---

## Dashboard Modules (`app.py`)

A single multi-view **Streamlit** application with a top-level platform switcher that keeps both datasets cleanly separated:

| View | Module / Tab | What It Does |
| :--- | :--- | :--- |
| **Relyx - Instagram Engagement Analytics** | `Overview` · `Reels` · `Pipeline` · `Simulator` · `ML Baseline` · `NLP & Trends` | Interactive KPI cards, safe sidebar filtering (empty filters gracefully show all 12 posts), Ridge vs. actual virality comparison, sentiment breakdown, and 53-week Google Trends context (`Social Anxiety`, `Dating`, `Exam Stress`). |
| **Relyx - YouTube Public Metrics** | `Overview` · `Videos` · `Data Quality & Privacy` · `Live Lookup` | Outlier-safe medians alongside totals, full 22-video ID table, explicit `unknown` cell auditing, and a read-only Live API Lookup (1 quota unit/call, no CSV writes). |

---

## Technical Deep Dive

### 1. Machine Learning Benchmark (`ml_baseline.py`)
Evaluated directly on `outputs/posts_metrics.csv` using **Ridge Regression** with **Leave-One-Out Cross-Validation (LOOCV)** to prevent overfitting on the 12-Reel sample:

$$\min_{w} \sum_{i=1}^{n} \left(y_i - w^\top x_i\right)^2 + \alpha \Vert{}w\Vert{}_2^2$$

* **Verified Performance:** `MAE = 0.0267` | `RMSE = 0.0345` *(aligned 1:1 with `viral.py` scores)*
* **Top Performers:** Reel `B09` leads in views (`3,024,437` views · `23,800` shares · `5,200` saves); `B12` leads in `viral_score` (`0.1867`, `36.7%` relatable comments).

### 2. Relational Storage & SQL Layer (`make_mysql.py`)
All Instagram tables are compiled into `outputs/social_engagement_mysql.sql` with strict encoding hygiene (`ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci`, UTF-8 BOM stripped):

```sql
-- Example from outputs/analytics_queries.sql
-- Verified schema alignment: predicted_label uses 'Yes' / 'No'
SELECT
    post_id,
    COUNT(*) AS total_comments,
    SUM(CASE WHEN predicted_label = 'Yes' THEN 1 ELSE 0 END) AS relatable_comments
FROM comments_tagged
GROUP BY post_id
ORDER BY relatable_comments DESC;
```

### 3. Production Data Hygiene & Fixes
* **ID Alignment:** Caught and fixed swapped `post_id` labels (`B03`/`B09`, 11 of 12 misaligned) across CSVs by matching exact `views` counts.
* **ML Drift Elimination:** Removed fallback formula logic in `ml_baseline.py` and `predict_viral.py` so they load `outputs/posts_metrics.csv` directly.
* **Zero-Imputation Policy:** Unavailable YouTube API metrics (`shares`, `saves`, `avg_watch_time_sec`, 5 hidden likes) stay explicitly tagged as `unknown` rather than `0`.
* **Privacy & Secret Safety:** Instagram `@username` handles removed; YouTube stores only 11-char `video_id`s; `YOUTUBE_API_KEY` loaded strictly from `.env` (`.env` excluded, only `.env.example` committed).

---

## Visuals & Charts

<table>
  <tr>
    <td align="center" width="50%">
      <b>Instagram — Viral Score by Topic</b><br/>
      <img src="outputs/charts/viral_by_topic.png" width="100%" alt="Viral Score by Topic"/>
    </td>
    <td align="center" width="50%">
      <b>Instagram — Save-to-Share Ratio by Topic</b><br/>
      <img src="outputs/charts/save_to_share_by_topic.png" width="100%" alt="Save-to-Share Ratio"/>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>Instagram — Viral Score by Format (Reels)</b><br/>
      <img src="outputs/charts/viral_by_format_reels.png" width="100%" alt="Viral Score by Format"/>
    </td>
    <td align="center" width="50%">
      <b>YouTube — Videos by Format</b><br/>
      <img src="outputs/youtube_charts/yt_format_counts.png" width="100%" alt="YouTube Videos by Format"/>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>YouTube — Views by video_id</b><br/>
      <img src="outputs/youtube_charts/yt_views_by_video.png" width="100%" alt="YouTube Views by video_id"/>
    </td>
    <td align="center" width="50%">
      <b>YouTube — likes_per_view (No IG Comparison)</b><br/>
      <img src="outputs/youtube_charts/yt_likes_per_view.png" width="100%" alt="YouTube likes_per_view"/>
    </td>
  </tr>
</table>

---

<details>
<summary><b>Click to expand: Post-Level Instagram Dataset (B01–B12)</b></summary>
<br/>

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

</details>

<details>
<summary><b>Click to expand: Quickstart & Local Setup</b></summary>
<br/>

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch interactive Streamlit dashboard (reads verified CSVs in outputs/)
streamlit run app.py
```

* **MySQL Workbench:** Execute `outputs/social_engagement_mysql.sql`, then run `outputs/analytics_queries.sql`.
* **YouTube Refresh (Optional):** Copy `.env.example` → `.env`, add `YOUTUBE_API_KEY`, and run `python youtube_test.py && python youtube_fetch.py && python youtube_check.py`.

</details>

---

## Limitations & Roadmap

* **Sample Constraints:** 12 Instagram Reels (all Short, 0 Long) make formal Short vs. Long A/B testing statistically weak; the Ridge model acts as a small-scale benchmark.
* **Configurable Thresholds:** YouTube duration cut-offs (`Short: 1–30s`, `Medium: 31–59s`, `Long: 60s+`) are parameterized and can be adjusted per creator profile.
* **Next Steps:** Automate ETL ingestion via the official **Instagram Graph API** into MySQL, scale to 200+ Reels, and deploy `app.py` publicly.
