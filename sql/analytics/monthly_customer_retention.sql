WITH analysis_month AS (
SELECT
    -- DATE '2020-06-01' AS start_date
    :'analysis_month'::DATE AS start_date
),
analysis_month_boundaries AS (
SELECT
    start_date,
    (start_date + INTERVAL '1 month -1 day')::DATE AS end_date
FROM analysis_month
),
in_portfolio_at_month_start AS(
SELECT
    customer_id
FROM dw.dim_subscription AS s
JOIN analysis_month_boundaries AS am
    ON s.registration_date <= am.start_date
        AND (
            s.termination_date IS NULL 
            OR s.termination_date > am.start_date
        )
),
retained AS(
SELECT
    customer_id
FROM in_portfolio_at_month_start AS in_portfolio_at_start
WHERE EXISTS (
    SELECT 1 FROM dw.dim_subscription AS s
            JOIN analysis_month_boundaries AS am
                ON s.registration_date <= am.end_date
                    AND (
                        s.termination_date IS NULL 
                        OR s.termination_date > am.end_date
                    )
            WHERE s.customer_id = in_portfolio_at_start.customer_id
)
),
starting_customers AS (
SELECT COUNT(*) FROM in_portfolio_at_month_start
),
retained_customers AS (
SELECT COUNT(*) FROM retained
),
retention AS (
SELECT
    am.start_date AS analysis_month,
    sc.count AS starting_customers,
    rc.count AS retained_customers,
    --- ROUND(
         1.0 * rc.count / NULLIF(sc.count, 0) AS retention_rate
        --- 2
    --- ) AS retention_rate
FROM starting_customers AS sc
CROSS JOIN retained_customers AS rc
CROSS JOIN analysis_month_boundaries AS am
)
INSERT INTO analytics.monthly_customer_retention(analysis_month, starting_customers, retained_customers, retention_rate)
SELECT
    analysis_month,
    starting_customers,
    retained_customers,
    retention_rate
FROM retention
ON CONFLICT (analysis_month) DO NOTHING;