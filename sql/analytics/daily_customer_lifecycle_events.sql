WITH activity_date AS (
SELECT
    -- DATE '2020-05-18' AS activity_date
    -- DATE '2021-07-13' AS activity_date
    :'activity_date'::DATE AS activity_date  
),
new_subscriptions AS (
 SELECT
    *
FROM dw.dim_subscription AS ds
CROSS JOIN activity_date AS ad
WHERE ds.registration_date = ad.activity_date
)
-- SELECT * FROM new_subscriptions;
,
new_customer_events AS (
-- Un nouveau client à une date D est un client qui a enegistre sa toute premeire ligne telephonique a la date D
SELECT
    DISTINCT customer_id, -- DISTINCT to avoid considering the same new customer twice in case he has subscribed two more than one phone line on his reg date
    -- activity_date AS event_date,
    'NEW' AS event_type
FROM new_subscriptions AS ns
WHERE NOT EXISTS (
    SELECT 1 FROM dw.dim_subscription AS ds WHERE ds.customer_id = ns.customer_id AND  ds.registration_date < activity_date
)   
)
-- SELECT * FROM new_customer_events;
,
customer_churn AS (
SELECT
    customer_id,
    bool_and(
        termination_date IS NOT NULL AND termination_date <= ad.activity_date
    ) AS all_terminated
FROM dw.dim_subscription
CROSS JOIN activity_date AS ad
WHERE registration_date <= ad.activity_date
GROUP BY customer_id
),
customer_churn_events AS (
SELECT
    customer_id,
    -- ad.activity_date AS event_date,
    'CHURN' AS event_type
FROM customer_churn
-- CROSS JOIN activity_date AS ad
WHERE all_terminated
)
-- SELECT * FROM customer_churn_events;
,
is_customer_inactive_until_today AS(
SELECT
    customer_id,
    COALESCE(
        bool_and(
            termination_date < activity_date
            ) ,
            FALSE -- if termination_date IS NULL for any new subscription, that means that the customr has at least one currently active subscription, the bool_and will return NULL, so let us return FALSE
    ) AS inactive_until_today
FROM new_subscriptions
GROUP BY customer_id
),
customer_reactivation_events
 AS (
SELECT
    customer_id,
    'REACTIVATED' AS event_type
FROM is_customer_inactive_until_today WHERE inactive_until_today
)
-- SELECT * FROM customer_reactivation_events;
,
grouped_events AS (
SELECT
    customer_id,
    event_type
FROM new_customer_events
UNION ALL
SELECT
    customer_id,
    event_type
FROM customer_churn_events
UNION ALL
SELECT
    customer_id,
    event_type
FROM customer_reactivation_events
),
customer_lifecycle_events AS (
SELECT
    ad.activity_date AS event_date,
    customer_id,
    event_type    
FROM grouped_events
CROSS JOIN activity_date AS ad
)
INSERT INTO analytics.daily_customer_lifecycle_events(event_date, customer_id, event_type, customer_department)
SELECT
    cle.event_date,
    cle.customer_id,
    cle.event_type,

    dc.customer_department
FROM customer_lifecycle_events AS cle
JOIN dw.dim_customer AS dc
    ON dc.customer_id = cle.customer_id
        AND (dc.valid_from::DATE <= cle.event_date AND cle.event_date < valid_to::DATE)
ON CONFLICT (event_date, customer_id, event_type) DO NOTHING
;