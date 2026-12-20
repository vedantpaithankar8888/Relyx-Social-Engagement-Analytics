-- Advanced Analytics Queries for Social Engagement Initiative (MySQL 8.0+)
-- Demonstrates: CTEs, Window Functions (RANK / PERCENT_RANK), Aggregations, Views

-- 1. Rank Reels within each Topic using Window Functions
WITH reel_metrics AS (
    SELECT
        post_id,
        topic,
        views,
        shares,
        saves,
        ROUND((shares * 2.0 + saves * 1.5) / NULLIF(views, 0), 4) AS viral_score
    FROM posts
    WHERE creator = 'creator_B'
)
SELECT
    post_id,
    topic,
    views,
    viral_score,
    RANK() OVER (PARTITION BY topic ORDER BY viral_score DESC) AS topic_rank,
    ROUND(PERCENT_RANK() OVER (ORDER BY viral_score ASC) * 100, 1) AS overall_percentile
FROM reel_metrics
ORDER BY viral_score DESC;

-- 2. Save-to-Share Ratio & Engagement Efficiency by Topic
SELECT
    topic,
    COUNT(*) AS total_reels,
    ROUND(AVG(views), 0) AS avg_views,
    ROUND(AVG(shares), 0) AS avg_shares,
    ROUND(AVG(saves), 0) AS avg_saves,
    ROUND(SUM(saves) / NULLIF(SUM(shares), 0), 2) AS save_to_share_ratio
FROM posts
WHERE creator = 'creator_B'
GROUP BY topic
ORDER BY save_to_share_ratio DESC;

-- 3. Reusable View: Post Performance joined with Real Comment Relatability
CREATE OR REPLACE VIEW vw_creator_b_engagement_summary AS
SELECT
    p.post_id,
    p.topic,
    p.views,
    p.shares,
    p.saves,
    COUNT(c.id) AS total_mapped_comments,
    SUM(CASE WHEN c.predicted_label = 'Yes' THEN 1 ELSE 0 END) AS relatable_comments,
    ROUND(
        100.0 * SUM(CASE WHEN c.predicted_label = 'Yes' THEN 1 ELSE 0 END) / NULLIF(COUNT(c.id), 0),
        1
    ) AS relatability_pct
FROM posts p
LEFT JOIN comments_tagged c ON p.post_id = c.post_id
WHERE p.creator = 'creator_B'
GROUP BY p.post_id, p.topic, p.views, p.shares, p.saves;

SELECT * FROM vw_creator_b_engagement_summary ORDER BY views DESC;
