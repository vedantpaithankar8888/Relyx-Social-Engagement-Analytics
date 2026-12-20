import os
import re
import datetime
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Relyx - Instagram Engagement Analytics",
    page_icon="â—†",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp {
    background-color: #070A11;
    background-image:
        radial-gradient(at 0% 0%, rgba(99, 102, 241, 0.14) 0px, transparent 48%),
        radial-gradient(at 100% 0%, rgba(6, 182, 212, 0.12) 0px, transparent 45%),
        radial-gradient(at 50% 100%, rgba(16, 185, 129, 0.06) 0px, transparent 50%);
    color: #F8FAFC;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
}

section[data-testid="stSidebar"] {
    background: rgba(11, 15, 25, 0.92);
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}

#MainMenu, footer, header { visibility: hidden; }

.hero-wrap {
    background: linear-gradient(135deg, rgba(17, 24, 39, 0.75) 0%, rgba(15, 23, 42, 0.55) 100%);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 16px;
    padding: 24px 28px;
    margin-bottom: 14px;
    box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.55);
}
.hero-badge {
    display: inline-block;
    font-size: 0.70rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #38BDF8;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.28);
    padding: 3px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
}
.hero-title {
    font-size: 2.0rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    background: linear-gradient(90deg, #FFFFFF 0%, #CBD5E1 60%, #7DD3FC 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 6px 0;
    line-height: 1.15;
}
.hero-meta {
    font-size: 0.86rem;
    color: #94A3B8;
}

.notice-bar {
    background: rgba(245, 158, 11, 0.09);
    border: 1px solid rgba(245, 158, 11, 0.28);
    border-left: 3px solid #F59E0B;
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 0.82rem;
    color: #FDE68A;
    margin-bottom: 18px;
}

.kpi-glass {
    position: relative;
    overflow: hidden;
    background: rgba(17, 24, 39, 0.58);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 10px 25px -10px rgba(0, 0, 0, 0.50);
    transition: transform 0.2s ease, border-color 0.2s ease;
}
.kpi-glass:hover {
    transform: translateY(-2px);
    border-color: rgba(99, 102, 241, 0.45);
}
.kpi-topbar {
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, #6366F1, #06B6D4);
    opacity: 0.85;
}
.kpi-label {
    font-size: 0.70rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #94A3B8;
    margin-bottom: 8px;
}
.kpi-value {
    font-size: 1.85rem;
    font-weight: 800;
    color: #F8FAFC;
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.02em;
    line-height: 1.1;
}
.kpi-sub {
    font-size: 0.75rem;
    margin-top: 8px;
    font-weight: 500;
}

.panel-glass {
    background: rgba(17, 24, 39, 0.55);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 14px;
}

.pipe-row {
    background: rgba(17, 24, 39, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 12px;
    padding: 14px 18px;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.pill {
    font-size: 0.70rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    letter-spacing: 0.03em;
}
.pill-ok { background: rgba(16, 185, 129, 0.16); color: #6EE7B7; border: 1px solid rgba(16, 185, 129, 0.35); }
.pill-no { background: rgba(239, 68, 68, 0.16); color: #FCA5A5; border: 1px solid rgba(239, 68, 68, 0.35); }
.pill-warn { background: rgba(245, 158, 11, 0.16); color: #FCD34D; border: 1px solid rgba(245, 158, 11, 0.35); }

div[data-testid="stTabs"] button[data-baseweb="tab-list"] {
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 4px;
    gap: 4px;
}
button[data-baseweb="tab"] {
    border-radius: 8px !important;
    padding: 8px 18px !important;
    font-weight: 600 !important;
    color: #94A3B8 !important;
    background: transparent !important;
    border: none !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: #FFFFFF !important;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.35), rgba(6, 182, 212, 0.28)) !important;
    border: 1px solid rgba(99, 102, 241, 0.45) !important;
}

.empty-box {
    background: rgba(17, 24, 39, 0.45);
    border: 1px dashed rgba(148, 163, 184, 0.30);
    border-radius: 14px;
    padding: 28px;
    text-align: center;
    color: #94A3B8;
}

.foot-note {
    margin-top: 26px;
    padding-top: 14px;
    border-top: 1px solid rgba(255, 255, 255, 0.07);
    color: #64748B;
    font-size: 0.78rem;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

POSTS_PATH = "posts.csv"
COMMENTS_PATH = "comments.csv"
HAND_LABELS_PATH = "hand_labels.csv"
RELATABILITY_PATH = "outputs/relatability_by_post.csv"
COMMENTS_TAGGED_PATH = "outputs/comments_tagged.csv"
ML_PATH = "outputs/ml_baseline_predictions.csv"
TRENDS_PATH = "outputs/trends.csv"
MYSQL_PATH = "outputs/social_engagement_mysql.sql"
YOUTUBE_PATH = "outputs/youtube_videos.csv"

NUM_COLS = [
    "duration_sec", "caption_words", "slide_count", "views", "reach", "likes",
    "comments", "reposts", "saves", "shares", "avg_watch_time_sec",
    "skip_rate_pct", "follows", "followers_at_post"
]
YT_NUM_COLS = ["duration_sec", "views", "likes", "comments", "likes_per_view"]
HIDDEN_COLS = {"collab", "notes", "username", "author"}
ISO_DURATION_RE = re.compile(r"^P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?$")
YT_ID_URL_RE = re.compile(r"(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})")
YT_ID_ONLY_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")


def safe_chart(fig):
    try:
        st.plotly_chart(fig, width="stretch")
    except TypeError:
        st.plotly_chart(fig, use_container_width=True)


def safe_df(data, **kwargs):
    try:
        st.dataframe(data, width="stretch", **kwargs)
    except TypeError:
        st.dataframe(data, use_container_width=True, **kwargs)


def safe_button(label, **kwargs):
    try:
        return st.sidebar.button(label, width="stretch", **kwargs)
    except TypeError:
        return st.sidebar.button(label, use_container_width=True, **kwargs)


def file_mtime(path):
    return os.path.getmtime(path) if os.path.exists(path) else 0.0


def file_info(path):
    if os.path.exists(path):
        kb = os.path.getsize(path) / 1024.0
        ts = datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime("%d %b %Y, %H:%M")
        return True, f"{kb:.1f} KB · Updated {ts}"
    return False, "File not found"


def safe_div(a, b):
    num = pd.to_numeric(a, errors="coerce")
    den = pd.to_numeric(b, errors="coerce")
    return pd.Series(
        np.where((den.notna()) & (den > 0) & (num.notna()), num / den, np.nan),
        index=a.index,
        dtype="float64",
    )


def get_format(val):
    if pd.isna(val):
        return "unknown"
    try:
        d = float(val)
    except (TypeError, ValueError):
        return "unknown"
    if 1 <= d <= 30:
        return "Short (1-30s)"
    if 31 <= d <= 59:
        return "Medium (31-59s)"
    if d >= 60:
        return "Long (60s+)"
    return "unknown"


def get_time_slot(val):
    if pd.isna(val) or str(val).strip() == "":
        return "unknown"
    try:
        return "Day" if int(str(val).strip().split(":")[0]) < 18 else "Night"
    except (ValueError, IndexError):
        return "unknown"


def extract_video_id(raw_text):
    text = (raw_text or "").strip()
    if not text:
        return None
    m = YT_ID_URL_RE.search(text)
    if m:
        return m.group(1)
    if YT_ID_ONLY_RE.match(text):
        return text
    return None


def parse_iso_duration(duration_str):
    if not duration_str or not isinstance(duration_str, str):
        return None
    m = ISO_DURATION_RE.match(duration_str.strip())
    if not m or not any(m.groups()):
        return None
    days, hours, minutes, seconds = m.groups()
    total = (
        int(days or 0) * 86400
        + int(hours or 0) * 3600
        + int(minutes or 0) * 60
        + int(seconds or 0)
    )
    return total if total > 0 else None


def classify_yt_format(duration_sec):
    if duration_sec is None or duration_sec <= 0:
        return "unknown"
    if duration_sec <= 30:
        return "Short"
    if duration_sec <= 59:
        return "Medium"
    return "Long"


def to_optional_int(val):
    try:
        return int(val) if val is not None and val != "" else None
    except (ValueError, TypeError):
        return None


@st.cache_data(show_spinner=False)
def load_posts(path, mtime):
    if not os.path.exists(path):
        return None, "posts.csv not found."
    df = pd.read_csv(path, encoding="utf-8-sig")
    for c in NUM_COLS:
        df[c] = pd.to_numeric(df[c], errors="coerce") if c in df.columns else np.nan
    for c in ["post_id", "creator", "topic", "hook", "post_time", "date"]:
        if c not in df.columns:
            df[c] = "unknown"
        df[c] = df[c].where(df[c].notna(), "unknown").astype(str).str.strip().replace({"": "unknown", "nan": "unknown"})

    df_b = df[df["creator"] == "creator_B"].copy()
    if df_b.empty:
        return None, "No creator_B records found in posts.csv."

    shares = pd.to_numeric(df_b["shares"], errors="coerce")
    saves = pd.to_numeric(df_b["saves"], errors="coerce")
    likes = pd.to_numeric(df_b["likes"], errors="coerce")
    df_b["viral_score"] = safe_div((3 * shares) + (2 * saves) + likes, df_b["views"])
    df_b["save_to_share"] = safe_div(df_b["saves"], df_b["shares"])
    df_b["watch_ratio"] = safe_div(df_b["avg_watch_time_sec"], df_b["duration_sec"])
    df_b["format_display"] = df_b["duration_sec"].apply(get_format)
    df_b["time_slot"] = df_b["post_time"].apply(get_time_slot)
    return df_b.sort_values("post_id").reset_index(drop=True), None


@st.cache_data(show_spinner=False)
def load_youtube(path, mtime):
    if not os.path.exists(path):
        return None, None, f"{path} not found."
    raw = pd.read_csv(path, encoding="utf-8-sig", dtype=str).fillna("unknown")
    blocked = {"channel_id", "username", "author", "title", "url"}
    raw = raw[[c for c in raw.columns if c.lower() not in blocked]].copy()

    num_df = raw.copy()
    for c in YT_NUM_COLS:
        if c in num_df.columns:
            num_df[c] = pd.to_numeric(num_df[c].replace("unknown", np.nan), errors="coerce")
        else:
            num_df[c] = np.nan

    for c in ["video_id", "creator_label", "published_date", "format", "notes"]:
        if c not in raw.columns:
            raw[c] = "unknown"
            num_df[c] = "unknown"
    return raw, num_df, None


@st.cache_data(show_spinner=False)
def load_comments_g_stats(path, mtime):
    if not os.path.exists(path):
        return None, None
    dfc = pd.read_csv(path, encoding="utf-8-sig")
    total = len(dfc)
    if "post_id" not in dfc.columns:
        return {"total": total, "mapped": 0, "g_total": 0, "missing": total}, pd.DataFrame()
    pid = dfc["post_id"].fillna("").astype(str).str.strip()
    is_g = pid.str.startswith("G_")
    is_miss = (pid == "") | (pid.str.lower() == "unknown")
    g_counts = pid[is_g].value_counts().reset_index() if is_g.any() else pd.DataFrame(columns=["G_group", "count"])
    if not g_counts.empty:
        g_counts.columns = ["G_group", "count"]
    return {
        "total": total,
        "mapped": int((~is_g & ~is_miss).sum()),
        "g_total": int(is_g.sum()),
        "missing": int(is_miss.sum()),
    }, g_counts


@st.cache_data(show_spinner=False)
def load_csv(path, mtime):
    return pd.read_csv(path, encoding="utf-8-sig") if os.path.exists(path) else None


def fmt_i(v):
    return "unknown" if pd.isna(v) else f"{int(round(v)):,}"


def fmt_f(v, d=4):
    return "unknown" if pd.isna(v) else f"{float(v):.{d}f}"


def kpi_sub(filt_val, base_val, is_filtered, n_filt, is_sum=False, filt_sum=np.nan, base_sum=np.nan):
    if n_filt == 0 or pd.isna(filt_val):
        return "No data", "#64748B"
    if not is_filtered:
        return f"Full dataset · n={n_filt}", "#94A3B8"
    if is_sum and pd.notna(filt_sum) and pd.notna(base_sum) and base_sum > 0:
        return f"Share of total: {(filt_sum / base_sum) * 100:.1f}%", "#38BDF8"
    if pd.notna(base_val) and base_val != 0:
        pct = ((filt_val - base_val) / abs(base_val)) * 100.0
        sym = "â–²" if pct >= 0 else "â–¼"
        col = "#34D399" if pct >= 0 else "#FBBF24"
        return f"{sym} {abs(pct):.1f}% vs post avg", col
    return f"n={n_filt}", "#94A3B8"


def apply_dark_layout(fig, height=350, xaxis_title=None, yaxis_title=None):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15, 23, 42, 0.35)",
        font=dict(color="#E2E8F0", size=12),
        height=height,
        margin=dict(l=16, r=16, t=44, b=16),
        xaxis=dict(gridcolor="rgba(255,255,255,0.06)", zerolinecolor="rgba(255,255,255,0.10)", title=xaxis_title),
        yaxis=dict(gridcolor="rgba(255,255,255,0.06)", zerolinecolor="rgba(255,255,255,0.10)", title=yaxis_title),
    )
    return fig


# ---------- Platform Switcher (Main Page - Always Visible) ----------
st.sidebar.markdown("### â—† Control Panel")
platform = st.radio(
    "Select Platform",
    ["Instagram (creator_B)", "YouTube (youtube_creator_A)"],
    index=0,
    horizontal=True,
)
st.sidebar.markdown("---")


# ==============================================================================
# YOUTUBE VIEW (Strictly separate from Instagram; read-only)
# ==============================================================================
if platform == "YouTube (youtube_creator_A)":
    yt_raw, yt_all, yt_err = load_youtube(YOUTUBE_PATH, file_mtime(YOUTUBE_PATH))
    if yt_err:
        st.error(yt_err)
        st.stop()

    yt_formats = sorted(yt_all["format"].unique().tolist())
    yt_valid_v = yt_all["views"].dropna()
    yt_min_v = int(yt_valid_v.min()) if not yt_valid_v.empty else 0
    yt_max_v = int(yt_valid_v.max()) if not yt_valid_v.empty else 0

    if "yt_f_formats" not in st.session_state or not all(
        x in yt_formats for x in st.session_state["yt_f_formats"]
    ):
        st.session_state["yt_f_formats"] = yt_formats
    if "yt_f_min_v" not in st.session_state or not (yt_min_v <= st.session_state["yt_f_min_v"] <= yt_max_v):
        st.session_state["yt_f_min_v"] = yt_min_v

    def reset_yt():
        st.session_state["yt_f_formats"] = yt_formats
        st.session_state["yt_f_min_v"] = yt_min_v

    sel_yt_fmt = st.sidebar.multiselect("Format", options=yt_formats, key="yt_f_formats")
    sel_yt_min_v = (
        st.sidebar.slider("Minimum Views", yt_min_v, yt_max_v, key="yt_f_min_v")
        if yt_max_v > yt_min_v
        else yt_min_v
    )
    safe_button("Reset YouTube Filters", on_click=reset_yt)

    yt_mask = yt_all["format"].isin(sel_yt_fmt) & (
        yt_all["views"].isna() | (yt_all["views"] >= sel_yt_min_v)
    )
    yt = yt_all[yt_mask].copy()
    yt_raw_filt = yt_raw[yt_mask].copy()

    _, yt_info = file_info(YOUTUBE_PATH)
    st.markdown(f"""
    <div class="hero-wrap">
        <div class="hero-badge">youtube_creator_A · YouTube Data API v3</div>
        <div class="hero-title">Relyx - YouTube Public Metrics</div>
        <div class="hero-meta">{yt_info} &nbsp;·&nbsp; Showing {len(yt)} of {len(yt_all)} videos &nbsp;·&nbsp; Read-only API Dataset</div>
    </div>
    <div class="notice-bar">
        <strong>No direct comparison with Instagram.</strong> Instagram <code>viral_score</code> is not applied to YouTube and YouTube data is excluded from <code>creator_B</code> A/B testing.
        &nbsp;|&nbsp; Shares, saves, avg watch time &amp; retention are unavailable from YouTube Data API v3 (<code>unknown</code>).
        &nbsp;|&nbsp; Duration cut-offs (Short 1-30s, Medium 31-59s, Long 60s+) are not yet formally approved by the teacher.
    </div>
    """, unsafe_allow_html=True)

    valid_views = yt["views"].dropna()
    valid_likes_n = int(yt["likes"].notna().sum())
    valid_lpv = yt["likes_per_view"].dropna()
    unk_cells = int(
        sum(
            (yt_raw_filt[c].astype(str).str.strip().str.lower() == "unknown").sum()
            for c in yt_raw_filt.columns
        )
    )

    k_cols = st.columns(5)
    yt_kpis = [
        ("Total Views", fmt_i(yt["views"].sum(min_count=1)), f"Median: {fmt_i(valid_views.median()) if not valid_views.empty else 'unknown'} (n={len(valid_views)})", "#94A3B8"),
        ("Total Likes", fmt_i(yt["likes"].sum(min_count=1)), f"Valid rows: {valid_likes_n} ({len(yt) - valid_likes_n} unknown)", "#94A3B8"),
        ("Total Comments", fmt_i(yt["comments"].sum(min_count=1)), f"Valid rows: {int(yt['comments'].notna().sum())}", "#94A3B8"),
        ("Median likes_per_view", fmt_f(valid_lpv.median(), 4) if not valid_lpv.empty else "unknown", f"Mean: {fmt_f(valid_lpv.mean(), 4) if not valid_lpv.empty else 'unknown'} (n={len(valid_lpv)})", "#38BDF8"),
        ("Unknown Cells", f"{unk_cells:,}", f"Out of {len(yt_raw_filt) * len(yt_raw_filt.columns):,} cells", "#FBBF24"),
    ]
    for col, (lbl, val, dt, dc) in zip(k_cols, yt_kpis):
        with col:
            st.markdown(f"""
            <div class="kpi-glass">
                <div class="kpi-topbar"></div>
                <div class="kpi-label">{lbl}</div>
                <div class="kpi-value">{val}</div>
                <div class="kpi-sub" style="color:{dc};">{dt}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)
    y1, y2, y3, y4 = st.tabs(["Overview", "Videos", "Data Quality & Privacy", "Live Lookup"])

    with y1:
        if yt.empty:
            st.markdown('<div class="empty-box">No YouTube videos match your active filters. Click <strong>Reset YouTube Filters</strong>.</div>', unsafe_allow_html=True)
        else:
            c1, c2 = st.columns([1, 1.35])
            with c1:
                fmt_agg = yt.groupby("format", as_index=False).agg(count=("video_id", "count"))
                fig_fmt = px.bar(
                    fmt_agg,
                    x="format",
                    y="count",
                    color="format",
                    text="count",
                    color_discrete_sequence=["#6366F1", "#06B6D4", "#10B981"],
                    title="YouTube Videos by Format (youtube_creator_A)",
                )
                fig_fmt.update_traces(textposition="outside")
                fig_fmt = apply_dark_layout(fig_fmt, height=560, xaxis_title="Format", yaxis_title="Video Count")
                fig_fmt.update_layout(showlegend=False)
                safe_chart(fig_fmt)

            with c2:
                v_df = yt.dropna(subset=["views"]).sort_values("views", ascending=True)
                if not v_df.empty:
                    fig_v = px.bar(
                        v_df,
                        x="views",
                        y="video_id",
                        orientation="h",
                        color="views",
                        color_continuous_scale="Tealgrn",
                        title=f"Views by video_id (All {len(v_df)} Videos)",
                    )
                    fig_v = apply_dark_layout(fig_v, height=560, xaxis_title="Views", yaxis_title="")
                    fig_v.update_yaxes(dtick=1)
                    fig_v.update_layout(coloraxis_showscale=False)
                    safe_chart(fig_v)

            ts_df = yt.copy()
            ts_df["pub_dt"] = pd.to_datetime(ts_df["published_date"], errors="coerce")
            ts_df = ts_df.dropna(subset=["pub_dt", "views"]).sort_values("pub_dt")
            if not ts_df.empty:
                fig_ts = px.scatter(
                    ts_df,
                    x="pub_dt",
                    y="views",
                    color="format",
                    size="views",
                    hover_name="video_id",
                    hover_data={"published_date": True, "format": True, "views": ":,.0f", "pub_dt": False},
                    color_discrete_sequence=["#6366F1", "#06B6D4", "#10B981"],
                    title="Views Over Time by Published Date (youtube_creator_A)",
                )
                fig_ts = apply_dark_layout(fig_ts, height=360, xaxis_title="Published Date", yaxis_title="Views")
                safe_chart(fig_ts)

            lpv_df = yt.dropna(subset=["likes_per_view"]).sort_values("likes_per_view", ascending=True)
            if not lpv_df.empty:
                excluded = len(yt) - len(lpv_df)
                fig_lpv = px.bar(
                    lpv_df,
                    x="likes_per_view",
                    y="video_id",
                    orientation="h",
                    color="likes_per_view",
                    color_continuous_scale="Sunset",
                    title=f"likes_per_view (n={len(lpv_df)}, {excluded} unknown excluded · No direct comparison with Instagram)",
                )
                fig_lpv = apply_dark_layout(fig_lpv, height=500, xaxis_title="likes_per_view", yaxis_title="")
                fig_lpv.update_yaxes(dtick=1)
                fig_lpv.update_layout(coloraxis_showscale=False)
                safe_chart(fig_lpv)
            else:
                st.markdown('<div class="empty-box">No valid <code>likes_per_view</code> values in the current selection.</div>', unsafe_allow_html=True)

    with y2:
        if yt_raw_filt.empty:
            st.markdown('<div class="empty-box">No YouTube videos match your active filters.</div>', unsafe_allow_html=True)
        else:
            safe_df(yt_raw_filt, hide_index=True)
            st.download_button(
                "Download Filtered YouTube CSV",
                data=yt_raw_filt.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig"),
                file_name="youtube_videos_filtered.csv",
                mime="text/csv",
            )

    with y3:
        cl, cr = st.columns(2)
        with cl:
            unk_rows = []
            for c in yt_raw_filt.columns:
                cnt = int((yt_raw_filt[c].astype(str).str.strip().str.lower() == "unknown").sum())
                if cnt > 0:
                    unk_rows.append({"column": c, "unknown_count": cnt})
            st.markdown('<div class="panel-glass"><div class="kpi-label">Unknown Counts by Column</div></div>', unsafe_allow_html=True)
            if unk_rows:
                safe_df(pd.DataFrame(unk_rows), hide_index=True)
            else:
                st.success("No unknown values in the current selection.")

        with cr:
            url_hits = int(
                sum(
                    yt_raw_filt[c].astype(str).str.lower().str.contains("http://|https://", regex=True).sum()
                    for c in yt_raw_filt.columns
                )
            )
            labels = sorted(yt_raw_filt["creator_label"].unique().tolist()) if "creator_label" in yt_raw_filt.columns else []
            has_cid = "channel_id" in yt_raw_filt.columns
            st.markdown(f"""
            <div class="panel-glass">
                <div class="kpi-label">Privacy &amp; Compliance Checks</div>
                <div style="font-size:0.90rem; color:#E2E8F0; line-height:1.9;">
                    creator_label values: <strong>{labels}</strong><br>
                    channel_id column present: <strong>{has_cid}</strong><br>
                    Cells containing URLs: <strong>{url_hits}</strong><br>
                    API key source: <strong>YOUTUBE_API_KEY env var only</strong><br>
                    Instagram viral_score applied: <strong>False</strong><br>
                    Extra library: <strong>google-api-python-client</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with y4:
        st.caption(
            "Read-only live check using YouTube Data API v3 (1 quota unit per call). "
            "Does not modify outputs/youtube_videos.csv or Instagram files. "
            "No title, channel name, channel_id, or URL is displayed or saved."
        )
        with st.form("yt_live_form"):
            live_input = st.text_input(
                "Paste a YouTube video link or 11-character video_id",
                placeholder="e.g. abc123DEF45",
                key="yt_live_input",
            )
            live_submitted = st.form_submit_button("Fetch Live Metrics")
        if live_submitted:
            live_vid = extract_video_id(live_input)
            api_key = os.environ.get("YOUTUBE_API_KEY")
            if not api_key:
                st.error("YOUTUBE_API_KEY is not set in this terminal. Set it in PowerShell and restart Streamlit.")
            elif not live_vid:
                st.warning("Please enter a valid YouTube link or 11-character video_id.")
            else:
                try:
                    from googleapiclient.discovery import build
                    from googleapiclient.errors import HttpError

                    yt_client = build("youtube", "v3", developerKey=api_key)
                    res = yt_client.videos().list(
                        part="snippet,contentDetails,statistics",
                        id=live_vid,
                    ).execute()
                    items = res.get("items", [])
                    if not items:
                        st.warning(f"Video not found ({live_vid}): private, deleted, or invalid ID.")
                    else:
                        item = items[0]
                        snip = item.get("snippet", {})
                        det = item.get("contentDetails", {})
                        stat = item.get("statistics", {})

                        pub_raw = snip.get("publishedAt", "")
                        pub_date = pub_raw[:10] if isinstance(pub_raw, str) and len(pub_raw) >= 10 else "unknown"
                        d_sec = parse_iso_duration(det.get("duration", ""))
                        d_sec_disp = str(d_sec) if d_sec is not None else "unknown"
                        fmt_disp = classify_yt_format(d_sec)

                        lv = to_optional_int(stat.get("viewCount"))
                        ll = to_optional_int(stat.get("likeCount"))
                        lc = to_optional_int(stat.get("commentCount"))
                        llpv = round(ll / lv, 6) if (ll is not None and lv is not None and lv > 0) else None

                        mc1, mc2, mc3, mc4, mc5 = st.columns(5)
                        mc1.metric("Views", f"{lv:,}" if lv is not None else "unknown")
                        mc2.metric("Likes", f"{ll:,}" if ll is not None else "unknown")
                        mc3.metric("Comments", f"{lc:,}" if lc is not None else "unknown")
                        mc4.metric("Duration (s)", d_sec_disp)
                        mc5.metric("likes_per_view", f"{llpv:.6f}" if llpv is not None else "unknown")

                        st.markdown(f"""
                        <div class="panel-glass" style="margin-top:12px;">
                            <div class="kpi-label">Live API Snapshot (Not Saved to CSV)</div>
                            <div style="font-size:0.88rem; color:#E2E8F0; line-height:1.8;">
                                video_id: <strong>{live_vid}</strong> &nbsp;|&nbsp;
                                Published: <strong>{pub_date}</strong> &nbsp;|&nbsp;
                                Format: <strong>{fmt_disp}</strong><br>
                                shares: <strong>unknown</strong> &nbsp;|&nbsp;
                                saves: <strong>unknown</strong> &nbsp;|&nbsp;
                                avg_watch_time_sec: <strong>unknown</strong>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                        ds_lpv = yt_all["likes_per_view"].dropna()
                        if llpv is not None and not ds_lpv.empty:
                            ds_med = float(ds_lpv.median())
                            cmp_df = pd.DataFrame({
                                "item": [f"Live ({live_vid})", "Dataset Median (youtube_creator_A)"],
                                "likes_per_view": [llpv, ds_med],
                            })
                            fig_live = px.bar(
                                cmp_df,
                                x="item",
                                y="likes_per_view",
                                color="item",
                                text=cmp_df["likes_per_view"].map(lambda x: f"{x:.4f}"),
                                color_discrete_sequence=["#F28E2B", "#38BDF8"],
                                title="Live likes_per_view vs Saved Dataset Median (YouTube Only · No direct comparison with Instagram)",
                            )
                            fig_live.update_traces(textposition="outside")
                            fig_live = apply_dark_layout(fig_live, height=340, xaxis_title="", yaxis_title="likes_per_view")
                            fig_live.update_layout(showlegend=False)
                            safe_chart(fig_live)
                except ImportError:
                    st.error("Missing library: install google-api-python-client using pip.")
                except HttpError as err:
                    body = ""
                    try:
                        body = err.content.decode("utf-8", errors="ignore").lower()
                    except Exception:
                        body = str(err).lower()
                    if "quotaexceeded" in body or "quota" in body:
                        st.error("YouTube API quota exceeded (10,000 units/day limit).")
                    elif "keyinvalid" in body or "api key not valid" in body:
                        st.error("Invalid YOUTUBE_API_KEY.")
                    else:
                        st.error(f"YouTube API error (HTTP {getattr(err.resp, 'status', 'unknown')}).")
                except Exception as err:
                    st.error(f"Request failed: {err}")

    st.markdown(
        f'<div class="foot-note">youtube_creator_A · {len(yt_all)} Videos · Separate from Instagram · '
        f'No direct comparison · Format cut-offs pending formal teacher approval</div>',
        unsafe_allow_html=True,
    )
    st.stop()


# ==============================================================================
# INSTAGRAM VIEW (Original creator_B dashboard unchanged)
# ==============================================================================
df_all, err = load_posts(POSTS_PATH, file_mtime(POSTS_PATH))
if err:
    st.error(err)
    st.stop()

long_n = int((df_all["format_display"] == "Long (60s+)").sum())
day_n = int((df_all["time_slot"] == "Day").sum())
night_n = int((df_all["time_slot"] == "Night").sum())

topics = sorted(df_all["topic"].unique().tolist())
hooks = sorted(df_all["hook"].unique().tolist())
valid_v = df_all["views"].dropna()
min_v = int(valid_v.min()) if not valid_v.empty else 0
max_v = int(valid_v.max()) if not valid_v.empty else 0

if "f_topics" not in st.session_state:
    st.session_state["f_topics"] = topics
if "f_hooks" not in st.session_state:
    st.session_state["f_hooks"] = hooks
if "f_min_v" not in st.session_state:
    st.session_state["f_min_v"] = min_v


def reset_all():
    st.session_state["f_topics"] = topics
    st.session_state["f_hooks"] = hooks
    st.session_state["f_min_v"] = min_v


sel_topics = st.sidebar.multiselect("Topics", options=topics, key="f_topics")
sel_hooks = st.sidebar.multiselect("Hooks", options=hooks, key="f_hooks")
sel_min_v = st.sidebar.slider("Minimum Views", min_v, max_v, key="f_min_v") if max_v > min_v else min_v
safe_button("Reset Filters", on_click=reset_all)

mask = (
    (df_all["topic"].isin(sel_topics) if sel_topics else True)
    & (df_all["hook"].isin(sel_hooks) if sel_hooks else True)
    & (df_all["views"].isna() | (df_all["views"] >= sel_min_v))
)
df = df_all[mask].copy()
is_filtered = len(df) < len(df_all)

_, p_info = file_info(POSTS_PATH)
st.markdown(f"""
<div class="hero-wrap">
    <div class="hero-badge">creator_B · Instagram Reels Intelligence</div>
    <div class="hero-title">Relyx - Instagram Engagement Analytics</div>
    <div class="hero-meta">{p_info} &nbsp;·&nbsp; Showing {len(df)} of {len(df_all)} posts &nbsp;·&nbsp; Manual Insights Dataset</div>
</div>
<div class="notice-bar">
    All metrics and format cut-offs (Short 1-30s, Medium 31-59s, Long 60s+) are <strong>pending teacher approval</strong>.
    &nbsp;|&nbsp; Long format sample: <strong>{long_n}</strong> (Short vs Long A/B invalid)
    &nbsp;|&nbsp; Day vs Night: <strong>{day_n} vs {night_n}</strong> (skewed)
</div>
""", unsafe_allow_html=True)

n_filt = len(df)
k_cols = st.columns(5)
kpis = [
    ("Total Views", fmt_i(df["views"].sum(min_count=1)), *kpi_sub(df["views"].mean(), df_all["views"].mean(), is_filtered, n_filt, True, df["views"].sum(min_count=1), df_all["views"].sum(min_count=1))),
    ("Total Shares", fmt_i(df["shares"].sum(min_count=1)), *kpi_sub(df["shares"].mean(), df_all["shares"].mean(), is_filtered, n_filt, True, df["shares"].sum(min_count=1), df_all["shares"].sum(min_count=1))),
    ("Total Saves", fmt_i(df["saves"].sum(min_count=1)), *kpi_sub(df["saves"].mean(), df_all["saves"].mean(), is_filtered, n_filt, True, df["saves"].sum(min_count=1), df_all["saves"].sum(min_count=1))),
    ("Avg Viral Score", fmt_f(df["viral_score"].mean(), 4), *kpi_sub(df["viral_score"].mean(), df_all["viral_score"].mean(), is_filtered, n_filt, False)),
    ("Total Follows", fmt_i(df["follows"].sum(min_count=1)), *kpi_sub(df["follows"].mean(), df_all["follows"].mean(), is_filtered, n_filt, True, df["follows"].sum(min_count=1), df_all["follows"].sum(min_count=1))),
]
for col, (lbl, val, dt, dc) in zip(k_cols, kpis):
    with col:
        st.markdown(f"""
        <div class="kpi-glass">
            <div class="kpi-topbar"></div>
            <div class="kpi-label">{lbl}</div>
            <div class="kpi-value">{val}</div>
            <div class="kpi-sub" style="color:{dc};">{dt}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)
t1, t2, t3, t4, t5, t6 = st.tabs([
    "Overview", "Reels", "Pipeline", "Simulator", "ML Baseline", "NLP & Trends"
])

with t1:
    if df.empty:
        st.markdown('<div class="empty-box">No Reels match your active filters. Click <strong>Reset Filters</strong> in the sidebar.</div>', unsafe_allow_html=True)
    else:
        c1, c2 = st.columns(2)
        with c1:
            t_agg = (
                df.groupby("topic", as_index=False)
                .agg(viral_score=("viral_score", "mean"), n=("post_id", "count"))
                .dropna(subset=["viral_score"])
                .sort_values("viral_score", ascending=True)
            )
            if not t_agg.empty:
                t_agg["label"] = t_agg.apply(
                    lambda r: f"{r['topic']} (n={int(r['n'])})" + (" âš " if r["n"] < 3 else ""), axis=1
                )
                fig_bar = px.bar(
                    t_agg,
                    x="viral_score",
                    y="label",
                    orientation="h",
                    color="viral_score",
                    color_continuous_scale="Tealgrn",
                    hover_data={"topic": True, "n": True, "viral_score": ":.4f", "label": False},
                    title="Average viral_score by Topic",
                )
                fig_bar = apply_dark_layout(fig_bar, height=360, xaxis_title="viral_score", yaxis_title="")
                fig_bar.update_layout(coloraxis_showscale=False)
                safe_chart(fig_bar)

                small = t_agg[t_agg["n"] < 3]
                if not small.empty:
                    items = ", ".join([f"{r['topic']} (n={int(r['n'])})" for _, r in small.iterrows()])
                    st.caption(f"âš  Small sample size (n < 3): {items}")

        with c2:
            scat = df.dropna(subset=["views", "viral_score"]).copy()
            if not scat.empty:
                use_log = st.toggle("Log-scale Views axis", value=False)
                top3 = set(scat.nlargest(3, "viral_score")["post_id"].tolist())
                scat["lbl"] = scat["post_id"].where(scat["post_id"].isin(top3), "")
                fig_s = px.scatter(
                    scat,
                    x="views",
                    y="viral_score",
                    size="viral_score",
                    color="viral_score",
                    color_continuous_scale="Tealgrn",
                    text="lbl",
                    hover_name="post_id",
                    hover_data={"topic": True, "hook": True, "shares": True, "saves": True, "likes": True, "lbl": False},
                    log_x=use_log,
                    title="Views vs viral_score (top 3 labeled)",
                )
                fig_s.update_traces(textposition="top center")
                fig_s.add_vline(x=float(scat["views"].median()), line_dash="dot", line_color="rgba(148,163,184,0.6)")
                fig_s.add_hline(y=float(scat["viral_score"].median()), line_dash="dot", line_color="rgba(148,163,184,0.6)")
                fig_s = apply_dark_layout(fig_s, height=360, xaxis_title="Views (log)" if use_log else "Views", yaxis_title="viral_score")
                fig_s.update_layout(coloraxis_showscale=False)
                safe_chart(fig_s)

        s1, s2, s3 = st.columns(3)
        top_v = df.dropna(subset=["viral_score"]).sort_values("viral_score", ascending=False).head(1)
        top_s = df.dropna(subset=["save_to_share"]).sort_values("save_to_share", ascending=False).head(1)
        s1.markdown(f'<div class="panel-glass"><div class="kpi-label">Peak viral_score</div><div class="kpi-value" style="font-size:1.35rem;">{top_v["post_id"].iloc[0] + " · " + fmt_f(top_v["viral_score"].iloc[0]) if not top_v.empty else "unknown"}</div></div>', unsafe_allow_html=True)
        s2.markdown(f'<div class="panel-glass"><div class="kpi-label">Peak save_to_share</div><div class="kpi-value" style="font-size:1.35rem;">{top_s["post_id"].iloc[0] + " · " + fmt_f(top_s["save_to_share"].iloc[0], 2) if not top_s.empty else "unknown"}</div></div>', unsafe_allow_html=True)
        s3.markdown(f'<div class="panel-glass"><div class="kpi-label">Mean watch_ratio</div><div class="kpi-value" style="font-size:1.35rem;">{fmt_f(df["watch_ratio"].mean(), 2)}</div></div>', unsafe_allow_html=True)

with t2:
    if df.empty:
        st.markdown('<div class="empty-box">No Reels match the active filters.</div>', unsafe_allow_html=True)
    else:
        cols = [
            "post_id", "date", "time_slot", "topic", "hook", "format_display",
            "duration_sec", "views", "likes", "shares", "saves", "reposts",
            "follows", "viral_score", "save_to_share", "watch_ratio"
        ]
        safe_cols = [c for c in cols if c in df.columns and c not in HIDDEN_COLS]
        tbl = df[safe_cols].sort_values("viral_score", ascending=False, na_position="last")
        max_vs = float(df_all["viral_score"].max()) if pd.notna(df_all["viral_score"].max()) and df_all["viral_score"].max() > 0 else 1.0

        safe_df(
            tbl,
            hide_index=True,
            column_config={
                "viral_score": st.column_config.ProgressColumn("viral_score", format="%.4f", min_value=0.0, max_value=max_vs),
                "save_to_share": st.column_config.NumberColumn("save_to_share", format="%.2f"),
                "watch_ratio": st.column_config.NumberColumn("watch_ratio", format="%.2f"),
                "format_display": st.column_config.TextColumn("Format"),
            },
        )
        st.download_button(
            "Download Filtered CSV",
            data=tbl.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig"),
            file_name="creator_b_reels.csv",
            mime="text/csv",
        )

        st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)
        pid = st.selectbox("Inspect Reel Details", options=tbl["post_id"].tolist())
        r = df[df["post_id"] == pid].iloc[0]
        st.markdown(f"""
        <div class="panel-glass" style="border-left:3px solid #38BDF8;">
            <div style="font-size:1.1rem; font-weight:700; color:#F8FAFC; margin-bottom:6px;">
                {r['post_id']} &nbsp;·&nbsp; {r['topic']} &nbsp;·&nbsp; {r['hook']}
            </div>
            <div style="font-size:0.86rem; color:#CBD5E1; line-height:1.7;">
                Date: <strong>{r['date']}</strong> ({r['time_slot']}) &nbsp;|&nbsp; Format: <strong>{r['format_display']}</strong> ({fmt_i(r['duration_sec'])}s)<br>
                Views: <strong>{fmt_i(r['views'])}</strong> &nbsp;|&nbsp; Likes: <strong>{fmt_i(r['likes'])}</strong> &nbsp;|&nbsp; Shares: <strong>{fmt_i(r['shares'])}</strong> &nbsp;|&nbsp; Saves: <strong>{fmt_i(r['saves'])}</strong> &nbsp;|&nbsp; Reposts: <strong>{fmt_i(r['reposts'])}</strong> &nbsp;|&nbsp; Follows: <strong>{fmt_i(r['follows'])}</strong><br>
                viral_score: <strong>{fmt_f(r['viral_score'], 4)}</strong> &nbsp;|&nbsp; save_to_share: <strong>{fmt_f(r['save_to_share'], 2)}</strong> &nbsp;|&nbsp; watch_ratio: <strong>{fmt_f(r['watch_ratio'], 2)}</strong>
            </div>
        </div>
        """, unsafe_allow_html=True)

with t3:
    stages = [
        ("Posts Dataset", POSTS_PATH, False),
        ("Comments Dataset", COMMENTS_PATH, False),
        ("Hand Labels", HAND_LABELS_PATH, False),
        ("MySQL Export", MYSQL_PATH, False),
        ("ML Predictions", ML_PATH, False),
        ("Trends Data", TRENDS_PATH, False),
        ("relatability_by_post.csv", RELATABILITY_PATH, False),
        ("comments_tagged.csv", COMMENTS_TAGGED_PATH, False),
        ("Relyx - YouTube Public Metrics (Separate)", YOUTUBE_PATH, False),
    ]
    for name, path, invalid in stages:
        ok, info = file_info(path)
        if invalid:
            pill = '<span class="pill pill-warn">Invalid · Regenerate</span>'
        elif ok:
            pill = '<span class="pill pill-ok">File Found</span>'
        else:
            pill = '<span class="pill pill-no">Missing</span>'
        st.markdown(f"""
        <div class="pipe-row">
            <div>
                <div style="font-weight:600; color:#F8FAFC; font-size:0.92rem;">{name}</div>
                <div style="font-size:0.78rem; color:#64748B;">{path} · {info}</div>
            </div>
            <div>{pill}</div>
        </div>
        """, unsafe_allow_html=True)

with t4:
    st.caption("What-if Simulator (illustrative only)")
    if df.empty or pd.isna(df["viral_score"].mean()):
        st.markdown('<div class="empty-box">No valid data available for simulation.</div>', unsafe_allow_html=True)
    else:
        t_sel = st.selectbox("Select Topic", options=sorted(df["topic"].unique().tolist()))
        sub = df[df["topic"] == t_sel]
        base_t = float(sub["viral_score"].mean()) if not sub["viral_score"].dropna().empty else float(df["viral_score"].mean())
        chg = st.slider("Scenario Adjustment (%)", -50, 100, 0, 5)
        est = max(0.0, base_t * (1.0 + chg / 100.0))
        ref = float(df["viral_score"].mean())

        fig_g = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=est,
            delta={"reference": ref, "valueformat": ".4f"},
            title={"text": f"{t_sel} (illustrative only)", "font": {"color": "#E2E8F0", "size": 16}},
            gauge={
                "axis": {"range": [0, max(ref * 2.5, est * 1.2, 0.2)], "tickcolor": "#64748B"},
                "bar": {"color": "#38BDF8"},
                "bgcolor": "rgba(15, 23, 42, 0.6)",
                "borderwidth": 0,
            },
        ))
        fig_g.update_layout(paper_bgcolor="rgba(0,0,0,0)", font={"color": "#F8FAFC"}, height=300)
        safe_chart(fig_g)
        warn_n = " · small sample" if len(sub) < 3 else ""
        st.caption(f"Baseline avg ({t_sel}, n={len(sub)}{warn_n}): {base_t:.4f} | Scenario ({chg:+d}%): {est:.4f}")

with t5:
    ml_df = load_csv(ML_PATH, file_mtime(ML_PATH))
    if ml_df is None or ml_df.empty:
        st.markdown(f'<div class="empty-box">Missing file: <code>{ML_PATH}</code> not found or empty.</div>', unsafe_allow_html=True)
    else:
        mf = ml_df[ml_df["post_id"].astype(str).isin(df["post_id"].astype(str))] if "post_id" in ml_df.columns else ml_df
        if mf.empty:
            st.markdown('<div class="empty-box">No ML predictions match the current filters.</div>', unsafe_allow_html=True)
        else:
            y_cols = [c for c in ["actual_viral_score", "ml_pred_viral_score"] if c in mf.columns]
            if "post_id" in mf.columns and y_cols:
                fig_m = px.line(mf, x="post_id", y=y_cols, markers=True, title="Actual vs Predicted viral_score")
                fig_m = apply_dark_layout(fig_m, height=340)
                safe_chart(fig_m)
            safe_df(mf, hide_index=True)

with t6:
    cl, cr = st.columns(2)
    with cl:
        st.success("relatability_by_post.csv and comments_tagged.csv loaded from outputs/.")
        cs, g_df = load_comments_g_stats(COMMENTS_PATH, file_mtime(COMMENTS_PATH))
        if cs is None:
            st.markdown('<div class="empty-box">Missing file: <code>comments.csv</code> not found.</div>', unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="panel-glass">
                <div class="kpi-label">Comments Mapping Summary</div>
                <div style="font-size:0.90rem; color:#E2E8F0; line-height:1.8;">
                    Total comments: <strong>{cs['total']}</strong><br>
                    Mapped (valid post_id): <strong>{cs['mapped']}</strong><br>
                    G_ labels (<strong>mapping pending</strong>): <strong>{cs['g_total']}</strong><br>
                    Blank / unknown: <strong>{cs['missing']}</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)
            if not g_df.empty:
                safe_df(g_df, hide_index=True)

    with cr:
        tr_df = load_csv(TRENDS_PATH, file_mtime(TRENDS_PATH))
        if tr_df is None or tr_df.empty:
            st.markdown(f'<div class="empty-box">Missing file: <code>{TRENDS_PATH}</code> not found or empty.</div>', unsafe_allow_html=True)
        else:
            dcol = None
            for cand in ["date", "Date", "week", "Week", tr_df.columns[0]]:
                if cand in tr_df.columns:
                    p = pd.to_datetime(tr_df[cand], errors="coerce")
                    if p.notna().sum() > 0:
                        dcol = cand
                        tr_df = tr_df.copy()
                        tr_df[dcol] = p
                        tr_df = tr_df.dropna(subset=[dcol]).sort_values(dcol)
                        break
            vcols = [c for c in tr_df.columns if c != dcol and pd.api.types.is_numeric_dtype(tr_df[c])]
            if dcol and vcols:
                fig_t = px.line(tr_df, x=dcol, y=vcols, title="Google Trends")
                fig_t = apply_dark_layout(fig_t, height=340)
                safe_chart(fig_t)
            else:
                st.info("No valid date or numeric column found in trends.csv.")

st.markdown(
    f'<div class="foot-note">creator_B · {len(df_all)} Reels · Long sample: {long_n} · '
    f'Day vs Night: {day_n} vs {night_n} · pending teacher approval</div>',
    unsafe_allow_html=True,
)