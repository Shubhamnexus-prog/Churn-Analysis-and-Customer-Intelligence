
USE customer_churn;

-- 1. Check all tables
SHOW TABLES;

-- 2. Customers table
SELECT * FROM db_customer LIMIT 10;

-- 3. Subscriptions table
SELECT * FROM db_subscription LIMIT 10;

-- 4. Support table
SELECT * FROM db_support LIMIT 10;

-- 5. Total records in each table
SELECT 'Customers' AS table_name, COUNT(*) AS total_records
FROM db_customer
UNION ALL
SELECT 'Subscriptions', COUNT(*)
FROM db_subscription
UNION ALL
SELECT 'Support', COUNT(*)
FROM db_support;

-- 6. Check unique customers
SELECT COUNT(DISTINCT customerid) AS unique_customers
FROM db_customer;

-- 7. Check duplicate customer IDs
SELECT customerid, COUNT(*) AS total
FROM db_customer
GROUP BY customerid
HAVING COUNT(*) > 1;

-- 8. Check subscription types
SELECT subscription_type, COUNT(*) AS total
FROM db_subscription
GROUP BY subscription_type;

-- 9. Check plan types
SELECT plan_type, COUNT(*) AS total
FROM db_subscription
GROUP BY plan_type;

-- 10. Check contract types
SELECT contract_type, COUNT(*) AS total
FROM db_subscription
GROUP BY contract_type;

-- 11. Check cancellation reasons
SELECT cancellation_reason, COUNT(*) AS total
FROM db_subscription
GROUP BY cancellation_reason
ORDER BY total DESC;

-- 12. Check support escalations
SELECT Escalations, COUNT(*) AS total
FROM db_support
GROUP BY Escalations;
