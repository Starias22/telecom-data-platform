\echo '------------------------------------------------------------'

\echo 'Refreshing Materialized views:\n'

\echo 'Refreshing view mv_offer_purchase'
REFRESH MATERIALIZED VIEW analytics.mv_offer_purchase;
\echo '------------------------------------------------------------'


\echo 'Refreshing view mv_offer_consumption'
REFRESH MATERIALIZED VIEW analytics.mv_offer_consumption;
\echo '------------------------------------------------------------'

\echo 'Refreshing view mv_daily_service_usage_by_customer'
REFRESH MATERIALIZED VIEW analytics.mv_daily_service_usage_by_customer;

\echo '------------------------------------------------------------'
