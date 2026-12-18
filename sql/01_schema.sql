CREATE TABLE IF NOT EXISTS db_customer (
 customerid INTEGER PRIMARY KEY, name TEXT, country TEXT, state TEXT, gender TEXT,
 dob DATE, interests TEXT, pincode INTEGER
);
CREATE TABLE IF NOT EXISTS db_subscription (
 customerid INTEGER, subscription_start_date DATE, subscription_type TEXT,
 renewal_date DATE, plan_type TEXT, contract_type TEXT, cancellation_date DATE,
 cancellation_reason TEXT, monthly_charges REAL, cltv REAL, churn_score INTEGER,
 FOREIGN KEY(customerid) REFERENCES db_customer(customerid)
);
CREATE TABLE IF NOT EXISTS db_support (
 customerid INTEGER, complaint_date DATE, Escalations INTEGER, csat_score INTEGER,
 col_1 TEXT, comment TEXT,
 FOREIGN KEY(customerid) REFERENCES db_customer(customerid)
);
