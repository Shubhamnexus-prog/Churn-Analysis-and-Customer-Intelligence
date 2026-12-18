
USE customer_churn;

-- 1. Total customers
SELECT COUNT(DISTINCT customerid) AS total_customers
FROM db_customer;

-- 2. Total churned customers
SELECT COUNT(DISTINCT customerid) AS churned_customers
FROM db_subscription
WHERE cancellation_date IS NOT NULL;

-- 3. Overall churn rate
SELECT
    COUNT(DISTINCT CASE
        WHEN cancellation_date IS NOT NULL THEN customerid
    END) * 100.0 /
    NULLIF(COUNT(DISTINCT customerid), 0) AS churn_rate_percentage
FROM db_subscription;

-- 4. Churn by subscription plan
SELECT
    plan_type,
    COUNT(DISTINCT customerid) AS total_customers,
    COUNT(DISTINCT CASE
        WHEN cancellation_date IS NOT NULL THEN customerid
    END) AS churned_customers
FROM db_subscription
GROUP BY plan_type
ORDER BY churned_customers DESC;

-- 5. Churn by contract type
SELECT
    contract_type,
    COUNT(DISTINCT customerid) AS total_customers,
    COUNT(DISTINCT CASE
        WHEN cancellation_date IS NOT NULL THEN customerid
    END) AS churned_customers,
    ROUND(
        COUNT(DISTINCT CASE
            WHEN cancellation_date IS NOT NULL THEN customerid
        END) * 100.0 /
        NULLIF(COUNT(DISTINCT customerid), 0), 2
    ) AS churn_rate
FROM db_subscription
GROUP BY contract_type;

-- 6. Churn by state
SELECT
    c.state,
    COUNT(DISTINCT s.customerid) AS total_customers,
    COUNT(DISTINCT CASE
        WHEN s.cancellation_date IS NOT NULL THEN s.customerid
    END) AS churned_customers
FROM db_customer c
JOIN db_subscription s
    ON c.customerid = s.customerid
GROUP BY c.state
ORDER BY churned_customers DESC;

-- 7. Cancellation reason analysis
SELECT
    cancellation_reason,
    COUNT(*) AS total_cancellations
FROM db_subscription
WHERE cancellation_date IS NOT NULL
GROUP BY cancellation_reason
ORDER BY total_cancellations DESC;

-- 8. Churn by gender
SELECT
    c.gender,
    COUNT(DISTINCT s.customerid) AS total_customers,
    COUNT(DISTINCT CASE
        WHEN s.cancellation_date IS NOT NULL THEN s.customerid
    END) AS churned_customers
FROM db_customer c
JOIN db_subscription s
    ON c.customerid = s.customerid
GROUP BY c.gender;

-- 9. Churn by country
SELECT
    c.country,
    COUNT(DISTINCT s.customerid) AS total_customers,
    COUNT(DISTINCT CASE
        WHEN s.cancellation_date IS NOT NULL THEN s.customerid
    END) AS churned_customers
FROM db_customer c
JOIN db_subscription s
    ON c.customerid = s.customerid
GROUP BY c.country;
