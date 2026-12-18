-- Overall churn rate
SELECT ROUND(100.0 * SUM(CASE WHEN cancellation_date IS NOT NULL AND cancellation_date <> '' THEN 1 ELSE 0 END)
 / COUNT(*), 2) AS churn_rate_pct
FROM db_subscription;

-- Churn by plan
SELECT plan_type,
       COUNT(*) AS customers,
       SUM(CASE WHEN cancellation_date IS NOT NULL AND cancellation_date <> '' THEN 1 ELSE 0 END) AS churned,
       ROUND(100.0 * SUM(CASE WHEN cancellation_date IS NOT NULL AND cancellation_date <> '' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM db_subscription GROUP BY plan_type ORDER BY churn_rate_pct DESC;

-- Churn by contract
SELECT contract_type, COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN cancellation_date IS NOT NULL AND cancellation_date <> '' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM db_subscription GROUP BY contract_type;

-- Churn and escalations
SELECT CASE WHEN COALESCE(s.Escalations,0) > 0 THEN 'Escalated' ELSE 'Not escalated' END AS support_group,
       COUNT(*) AS customers,
       ROUND(100.0 * SUM(CASE WHEN sub.cancellation_date IS NOT NULL AND sub.cancellation_date <> '' THEN 1 ELSE 0 END)/COUNT(*),2) AS churn_rate_pct
FROM db_subscription sub LEFT JOIN db_support s USING(customerid)
GROUP BY support_group;
