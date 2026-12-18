
USE customer_churn;

-- 1. Total customers
SELECT COUNT(DISTINCT customerid) AS total_customers
FROM db_customer;

-- 2. Active customers
SELECT COUNT(DISTINCT customerid) AS active_customers
FROM db_subscription
WHERE cancellation_date IS NULL;

-- 3. Churned customers
SELECT COUNT(DISTINCT customerid) AS churned_customers
FROM db_subscription
WHERE cancellation_date IS NOT NULL;

-- 4. Churn rate
SELECT
    ROUND(
        COUNT(DISTINCT CASE
            WHEN cancellation_date IS NOT NULL THEN customerid
        END) * 100.0 /
        NULLIF(COUNT(DISTINCT customerid), 0), 2
    ) AS churn_rate_percentage
FROM db_subscription;

-- 5. Retention rate
SELECT
    ROUND(
        COUNT(DISTINCT CASE
            WHEN cancellation_date IS NULL THEN customerid
        END) * 100.0 /
        NULLIF(COUNT(DISTINCT customerid), 0), 2
    ) AS retention_rate_percentage
FROM db_subscription;

-- 6. Average monthly charges
SELECT ROUND(AVG(monthly_charges), 2) AS avg_monthly_charges
FROM db_subscription;

-- 7. Average CLTV
SELECT ROUND(AVG(cltv), 2) AS average_cltv
FROM db_subscription;

-- 8. Revenue from active customers
SELECT ROUND(SUM(monthly_charges), 2) AS active_monthly_revenue
FROM db_subscription
WHERE cancellation_date IS NULL;

-- 9. Revenue at risk (churn score above 70)
SELECT ROUND(SUM(monthly_charges), 2) AS revenue_at_risk
FROM db_subscription
WHERE churn_score > 70
  AND cancellation_date IS NULL;

-- 10. Average customer tenure in days
SELECT ROUND(
    AVG(DATEDIFF(
        COALESCE(cancellation_date, CURDATE()),
        subscription_start_date
    )), 2
) AS average_tenure_days
FROM db_subscription;

-- 11. Support escalation rate
SELECT
    ROUND(
        SUM(CASE
            WHEN LOWER(CAST(Escalations AS CHAR)) IN ('yes', '1', 'true')
            THEN 1 ELSE 0
        END) * 100.0 / NULLIF(COUNT(*), 0), 2
    ) AS escalation_rate_percentage
FROM db_support;

-- 12. Average CSAT score
SELECT ROUND(AVG(csat_score), 2) AS average_csat
FROM db_support;

-- 13. Average complaints per customer
SELECT ROUND(
    COUNT(*) * 1.0 /
    NULLIF(COUNT(DISTINCT customerid), 0), 2
) AS avg_complaints_per_customer
FROM db_support;

-- 14. Revenue lost from churned customers
SELECT ROUND(SUM(monthly_charges), 2) AS monthly_revenue_lost
FROM db_subscription
WHERE cancellation_date IS NOT NULL;

-- 15. CLTV lost from churned customers
SELECT ROUND(SUM(cltv), 2) AS total_cltv_lost
FROM db_subscription
WHERE cancellation_date IS NOT NULL;
