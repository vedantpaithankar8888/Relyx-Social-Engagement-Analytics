import os
import pandas as pd

os.makedirs("outputs", exist_ok=True)
posts = pd.read_csv("posts.csv", encoding="utf-8-sig")
comments = pd.read_csv("outputs/comments_tagged.csv", encoding="utf-8-sig")

def sql_val(v):
    if pd.isna(v):
        return "NULL"
    if isinstance(v, (int, float)):
        return str(v)
    s = str(v).replace("\\", "\\\\").replace("'", "''")
    return f"'{s}'"

lines = [
    "CREATE DATABASE IF NOT EXISTS social_engagement;",
    "USE social_engagement;",
    "",
    "DROP TABLE IF EXISTS comments_tagged;",
    "DROP TABLE IF EXISTS posts;",
    "",
    """CREATE TABLE posts (
    post_id VARCHAR(20) PRIMARY KEY,
    creator VARCHAR(50),
    platform VARCHAR(30),
    content_type VARCHAR(30),
    format VARCHAR(30),
    post_date DATE,
    post_time VARCHAR(10),
    topic VARCHAR(50),
    hook VARCHAR(50),
    duration_sec INT,
    caption_words INT,
    views INT,
    reach INT,
    likes INT,
    comments INT,
    saves INT,
    shares INT,
    avg_watch_time_sec FLOAT,
    skip_rate_pct FLOAT,
    follows INT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;""",
    "",
    """CREATE TABLE comments_tagged (
    id INT AUTO_INCREMENT PRIMARY KEY,
    post_id VARCHAR(20),
    comment_text TEXT,
    predicted_label VARCHAR(20)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;""",
    ""
]

post_cols = [
    "post_id", "creator", "platform", "content_type", "format",
    "date", "post_time", "topic", "hook", "duration_sec",
    "caption_words", "views", "reach", "likes", "comments",
    "saves", "shares", "avg_watch_time_sec", "skip_rate_pct", "follows"
]

for _, r in posts.iterrows():
    vals = [r.get(c) for c in post_cols]
    lines.append("INSERT INTO posts VALUES (" + ", ".join(sql_val(v) for v in vals) + ");")

lines.append("")
for _, r in comments.iterrows():
    vals = [r.get("post_id"), r.get("comment_text"), r.get("relatable")]
    lines.append("INSERT INTO comments_tagged (post_id, comment_text, predicted_label) VALUES (" + ", ".join(sql_val(v) for v in vals) + ");")

lines.extend([
    "",
    "-- Query 1: Topic-wise Average Views and Shares (creator_B Reels)",
    "SELECT topic, COUNT(*) AS reels, ROUND(AVG(views)) AS avg_views, ROUND(AVG(shares)) AS avg_shares FROM posts WHERE creator = 'creator_B' GROUP BY topic ORDER BY avg_views DESC;",
    "",
    "-- Query 2: Relatability Summary by Post ID",
    "SELECT post_id, COUNT(*) AS total_comments, SUM(CASE WHEN predicted_label = 'Yes' THEN 1 ELSE 0 END) AS relatable_count FROM comments_tagged GROUP BY post_id ORDER BY total_comments DESC;",
    "",
    "-- Query 3: Join Posts & Comments for Engagement View",
    "SELECT p.post_id, p.topic, p.views, p.shares, p.saves, COUNT(c.id) AS mapped_comments FROM posts p LEFT JOIN comments_tagged c ON p.post_id = c.post_id WHERE p.creator = 'creator_B' GROUP BY p.post_id, p.topic, p.views, p.shares, p.saves ORDER BY p.views DESC;"
])

out_path = "outputs/social_engagement_mysql.sql"
with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Success! MySQL file created: {out_path}")
