# Customer Churn Analysis

An end-to-end **Customer Churn Analysis** portfolio project using
Python, Pandas, Matplotlib, and MySQL Workbench. The project cleans
customer data, creates analytical features, explores churn patterns,
visualizes business metrics, and prepares the data for SQL-based
analysis.

> **Project status:** Python data cleaning, feature engineering,
> exploratory data analysis (EDA), and chart generation have been
> completed. MySQL database integration is the next implementation
> stage; the SQL schema and example analysis queries below are provided
> as the integration guide.

------------------------------------------------------------------------

## Table of Contents

-   [Project Overview](#project-overview)
-   [Business Objectives](#business-objectives)
-   [Technology Stack](#technology-stack)
-   [Project Structure](#project-structure)
-   [Dataset Description](#dataset-description)
-   [Workflow](#workflow)
-   [Setup and Run](#setup-and-run)
-   [Exploratory Data Analysis
    Results](#exploratory-data-analysis-results)
-   [Visualizations](#visualizations)
-   [MySQL Workbench Integration](#mysql-workbench-integration)
-   [Key SQL Analysis Queries](#key-sql-analysis-queries)
-   [Business Recommendations](#business-recommendations)
-   [Limitations and Assumptions](#limitations-and-assumptions)
-   [Future Improvements](#future-improvements)

------------------------------------------------------------------------

## Project Overview

Customer churn occurs when a customer stops using or renewing a
company's service. High churn can reduce recurring revenue and increase
the cost of acquiring replacement customers.

This project analyzes a practice dataset containing **1,000 customers**,
**1,000 subscription records**, and **1,000 customer-support records**.
It examines churn and retention, contract and plan performance,
geographic differences, customer risk segments, revenue, and
customer-support metrics.

The dataset is synthetic/practice data and should not be interpreted as
real company or market performance.

## Business Objectives

1.  Measure the overall customer churn and retention rates.
2.  Compare churn across subscription channels, contract types, and
    plans.
3.  Identify states with relatively high observed churn.
4.  Segment customers using the available churn score.
5.  Estimate active monthly revenue and monthly revenue associated with
    active high-risk customers.
6.  Compare support escalations and customer satisfaction between active
    and churned customers.
7.  Prepare an integrated dataset for SQL analysis and a future Power BI
    dashboard.

## Technology Stack

  Tool / Technology   Purpose
  ------------------- ----------------------------------------------
  Python              Data processing and analysis
  Pandas              CSV loading, cleaning, merging, aggregation
  NumPy               Feature calculations and conditional logic
  Matplotlib          Chart generation
  MySQL Workbench     Planned relational database and SQL analysis
  Git / GitHub        Version control and portfolio publishing
  VS Code             Development environment

## Project Structure

The project is developed on Windows. The working directory used during
development is `E:\Customer_Churn_Analysis`.

``` text
Customer_Churn_Analysis/
│
├── data/
│   ├── customers.csv
│   ├── subscriptions.csv
│   ├── support.csv
│   └── cleaned/
│       ├── customers_clean.csv
│       ├── subscriptions_clean.csv
│       └── support_clean.csv
│
├── reports/
│   ├── customers_features.csv
│   ├── subscriptions_features.csv
│   ├── support_features.csv
│   ├── overall_churn_summary.csv
│   ├── churn_by_subscription_type.csv
│   ├── churn_by_contract_type.csv
│   ├── churn_by_plan_type.csv
│   ├── churn_by_state.csv
│   ├── risk_segment_analysis.csv
│   ├── support_churn_analysis.csv
│   └── figures/
│       ├── churn_retention.png
│       ├── contract_churn.png
│       ├── plan_churn.png
│       ├── state_churn.png
│       ├── risk_segments.png
│       ├── revenue_analysis.png
│       └── customer_satisfaction.png
│
├── src/
│   ├── __init__.py
│   ├── clean_data.py
│   ├── feature_engineering.py
│   ├── analyze.py
│   └── visualization.py
│
├── sql/
│   └── customer_churn_analysis.sql
│
├── assets/
│   ├── churn_retention.webp
│   ├── contract_churn.webp
│   ├── customer_satisfaction.webp
│   ├── churn_by_contract.webp
│   ├── churn_by_plan.webp
│   └── churn_by_state.webp
│
└── README.md
```

The `sql/` directory and SQL script are part of the planned integration
structure. Create them when completing the MySQL stage. The `assets/`
directory in this README package contains the three chart images
supplied for documentation; the Python visualization script generates
its own PNG charts in `reports/figures/`.

## Dataset Description

The project uses three CSV files:

### 1. `customers.csv`

Customer profile information, including:

-   `customerid`
-   `name`
-   `country`
-   `state`
-   `gender`
-   `dob`
-   `interests`
-   `pincode`

The feature-engineering stage adds `age` and `age_group`.

### 2. `subscriptions.csv`

Subscription and billing information, including:

-   `customerid`
-   `subscription_start_date`
-   `subscription_type`
-   `renewal_date`
-   `plan_type`
-   `contract_type`
-   `cancellation_date`
-   `cancellation_reason`
-   `monthly_charges`
-   `cltv`
-   `churn_score`

The feature-engineering stage adds `churn_status`, `tenure_days`,
`tenure_months`, `risk_segment`, `monthly_revenue`, and
`revenue_at_risk`.

### 3. `support.csv`

Customer-support information, including:

-   `customerid`
-   `complaint_date`
-   `escalations`
-   `csat_score`
-   `col_1`
-   `comment`

The feature-engineering stage adds `escalated`.

## Workflow

### Step 1 --- Data Cleaning

Run:

``` powershell
python -m src.clean_data
```

The cleaning script:

-   Loads the three source CSV files.
-   Normalizes column names.
-   Removes duplicate rows.
-   Checks missing values.
-   Converts date columns.
-   Saves cleaned datasets under `data/cleaned/`.

Observed cleaning results:

  Dataset           Input rows   Rows after duplicate removal
  --------------- ------------ ------------------------------
  Customers              1,000                          1,000
  Subscriptions          1,000                          1,000
  Support                1,000                          1,000

There were 661 missing values each in `cancellation_date` and
`cancellation_reason`. These were retained rather than blindly filled;
in this project, a missing cancellation date is treated as an active
subscription when deriving churn status.

### Step 2 --- Feature Engineering

Run:

``` powershell
python -m src.feature_engineering
```

The script creates:

  -----------------------------------------------------------------------
  Feature                             Meaning
  ----------------------------------- -----------------------------------
  `age`                               Customer age calculated from date
                                      of birth

  `age_group`                         Age category

  `churn_status`                      `Churned` when cancellation date
                                      exists; otherwise `Active`

  `tenure_days`                       Days between subscription start and
                                      cancellation/current processing
                                      date

  `tenure_months`                     Tenure days converted approximately
                                      to months

  `risk_segment`                      Risk category derived from
                                      `churn_score`

  `monthly_revenue`                   Monthly charges for active
                                      subscriptions; zero for churned
                                      subscriptions

  `revenue_at_risk`                   Monthly charges for active
                                      subscriptions with a high-risk
                                      score

  `escalated`                         1 when escalation count is greater
                                      than zero; otherwise 0
  -----------------------------------------------------------------------

The current risk-segment rules are:

-   High Risk: `churn_score >= 70`
-   Medium Risk: `churn_score >= 40` and below 70
-   Low Risk: below 40

These are project-defined thresholds, not calibrated machine-learning
probabilities.

### Step 3 --- Exploratory Data Analysis

Run:

``` powershell
python -m src.analyze
```

The analysis script merges the three feature datasets by `customerid`
and generates summary reports for overall churn, subscription type,
contract type, plan type, state, risk segments, and support metrics.

### Step 4 --- Data Visualization

Install Matplotlib if required:

``` powershell
python -m pip install matplotlib
```

Run:

``` powershell
python -m src.visualization
```

The script saves seven charts under `reports/figures/`.

## Setup and Run

### Prerequisites

-   Windows 10/11
-   Python 3.10 or newer (use a Python version compatible with your
    installed packages)
-   VS Code or another Python editor
-   MySQL Server and MySQL Workbench for the database integration stage

### 1. Open the project folder

``` powershell
cd "E:\Customer_Churn_Analysis"
```

### 2. Create and activate a virtual environment (recommended)

``` powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use the appropriate execution policy
for your environment or run the Python executable inside `.venv`
directly.

### 3. Install Python dependencies

``` powershell
python -m pip install --upgrade pip
python -m pip install pandas numpy matplotlib
```

### 4. Run the pipeline in order

``` powershell
python -m src.clean_data
python -m src.feature_engineering
python -m src.analyze
python -m src.visualization
```

Run commands from the project root directory. Use
`python -m src.module_name`; do not execute `src/__init__.py` directly.

## Exploratory Data Analysis Results

The following figures are based on the 1,000-row practice dataset and
the analysis output generated during development.

### Overall Churn and Retention

  Metric                Result
  ------------------- --------
  Total customers        1,000
  Churned customers        339
  Active customers         661
  Churn rate            33.90%
  Retention rate        66.10%

### Churn by Subscription Type

  Subscription type     Customers   Churned   Churn rate
  ------------------- ----------- --------- ------------
  Partner                     350       124       35.43%
  Direct                      336       119       35.42%
  App Store                   314        96       30.57%

### Churn by Contract Type

  Contract type     Customers   Churned   Churn rate
  --------------- ----------- --------- ------------
  Monthly                 649       275       42.37%
  Annual                  351        64       18.23%

### Churn by Plan Type

  Plan type     Customers   Churned   Churn rate
  ----------- ----------- --------- ------------
  Basic               484       180       37.19%
  Premium             174        56       32.18%
  Standard            342       103       30.12%

### Churn by State

  State             Customers   Churned   Churn rate
  --------------- ----------- --------- ------------
  Maharashtra             192        76       39.58%
  Telangana               146        56       38.36%
  Delhi                   143        49       34.27%
  Karnataka               233        74       31.76%
  Uttar Pradesh           126        39       30.95%
  Tamil Nadu              160        45       28.12%

### Revenue Analysis

  Metric                          Result
  ------------------------- ------------
  Active monthly revenue      226,098.12
  Monthly revenue at risk      27,745.69
  Average monthly charges         336.37

The dataset does not explicitly document the currency, so these values
are reported in the dataset's currency units.

### Risk Segment Analysis

  Risk segment     Customers   Active customers
  -------------- ----------- ------------------
  High Risk              367                 80
  Medium Risk            294                242
  Low Risk               339                339

### Customer Support Analysis

  -----------------------------------------------------------------------
  Churn status         Average CSAT  Total escalations            Average
                                                              escalations
  -------------- ------------------ ------------------ ------------------
  Active                       3.08                187               0.28

  Churned                      3.15                146               0.43
  -----------------------------------------------------------------------

## Visualizations

The following chart previews were supplied for this project.

### Customer Churn vs Retention

![Customer Churn vs Retention](reports/figures/churn_retention.png)

The chart shows 33.9% churn and 66.1% active customers.

### Churn Rate by Contract Type

![Churn Rate by Contract Type](reports/figures/contract_churn.png)

Monthly contracts show a higher observed churn rate (42.37%) than annual
contracts (18.23%).

### Average Customer Satisfaction

![Average Customer Satisfaction](reports/figures/customer_satisfaction.png)

The average CSAT values are close: 3.08 for active customers and 3.15
for churned customers. This comparison alone does not establish that
satisfaction causes churn.

### Churn Rate by Contract Type (Additional Chart)

![Churn Rate by Contract Type](visuals/churn_by_contract.png)

Monthly contracts have an observed churn rate of approximately 42.37%,
compared with 18.23% for annual contracts. This is a difference of
24.14 percentage points and makes monthly-contract retention a useful
area for further investigation.

### Churn Rate by Subscription Plan (Additional Chart)

![Churn Rate by Subscription Plan](visuals/churn_by_plan.png)

The Basic plan has the highest observed churn rate (37.19%), followed by
Premium (32.18%) and Standard (30.12%). Review plan value, customer
expectations, and feature usage before deciding on changes.

### Churn Rate by State (Additional Chart)

![Top States by Churn Rate](visuals/churn_by_state.png)

Maharashtra has the highest observed churn rate (39.58%) among the six
states in this dataset, followed by Telangana (38.36%) and Delhi
(34.27%). These are state-level rates from the supplied practice data;
they should be interpreted alongside each state's customer count.

The additional charts above were supplied for README documentation.
The Python visualization script also generates its own charts under
`reports/figures/`, including risk-segment and revenue analysis.

## MySQL Workbench Integration

The next stage is to import the feature-engineered CSV files into MySQL
Workbench.

### 1. Create the database

``` sql
CREATE DATABASE IF NOT EXISTS customer_churn_db;
USE customer_churn_db;
```

### 2. Create the customer table

``` sql
CREATE TABLE db_customer (
    customerid INT PRIMARY KEY,
    name VARCHAR(100),
    country VARCHAR(100),
    state VARCHAR(100),
    gender VARCHAR(20),
    dob DATE,
    interests VARCHAR(100),
    pincode INT,
    age DECIMAL(5,1),
    age_group VARCHAR(30)
);
```

### 3. Create the subscription table

``` sql
CREATE TABLE db_subscription (
    customerid INT PRIMARY KEY,
    subscription_start_date DATE,
    subscription_type VARCHAR(50),
    renewal_date DATE,
    plan_type VARCHAR(50),
    contract_type VARCHAR(50),
    cancellation_date DATE,
    cancellation_reason VARCHAR(255),
    monthly_charges DECIMAL(10,2),
    cltv DECIMAL(12,2),
    churn_score INT,
    churn_status VARCHAR(20),
    tenure_days INT,
    tenure_months DECIMAL(10,1),
    risk_segment VARCHAR(30),
    monthly_revenue DECIMAL(10,2),
    revenue_at_risk DECIMAL(10,2),
    CONSTRAINT fk_subscription_customer
        FOREIGN KEY (customerid)
        REFERENCES db_customer(customerid)
);
```

### 4. Create the support table

``` sql
CREATE TABLE db_support (
    customerid INT PRIMARY KEY,
    complaint_date DATE,
    escalations INT,
    csat_score DECIMAL(5,2),
    col_1 VARCHAR(100),
    `comment` TEXT,
    escalated INT,
    CONSTRAINT fk_support_customer
        FOREIGN KEY (customerid)
        REFERENCES db_customer(customerid)
);
```

### 5. Import the CSV files

Use MySQL Workbench's **Table Data Import Wizard**. Import in this order
because the subscription and support tables reference the customer
table:

1.  `reports/customers_features.csv` → `db_customer`
2.  `reports/subscriptions_features.csv` → `db_subscription`
3.  `reports/support_features.csv` → `db_support`

Check the column mapping in the wizard. Empty cancellation dates should
be loaded as SQL `NULL` values. Avoid importing a file twice because
`customerid` is a primary key in each table.

### 6. Verify the imports

``` sql
SELECT COUNT(*) AS total_customers FROM db_customer;
SELECT COUNT(*) AS total_subscriptions FROM db_subscription;
SELECT COUNT(*) AS total_support_records FROM db_support;
```

Expected counts are 1,000 rows in each table.

## Key SQL Analysis Queries

### Overall churn rate

``` sql
SELECT
    COUNT(*) AS total_customers,
    SUM(churn_status = 'Churned') AS churned_customers,
    SUM(churn_status = 'Active') AS active_customers,
    ROUND(100 * SUM(churn_status = 'Churned') / COUNT(*), 2) AS churn_rate
FROM db_subscription;
```

### Churn by contract type

``` sql
SELECT
    contract_type,
    COUNT(*) AS total_customers,
    SUM(churn_status = 'Churned') AS churned_customers,
    ROUND(100 * SUM(churn_status = 'Churned') / COUNT(*), 2) AS churn_rate
FROM db_subscription
GROUP BY contract_type
ORDER BY churn_rate DESC;
```

### Churn by plan type

``` sql
SELECT
    plan_type,
    COUNT(*) AS total_customers,
    SUM(churn_status = 'Churned') AS churned_customers,
    ROUND(100 * SUM(churn_status = 'Churned') / COUNT(*), 2) AS churn_rate
FROM db_subscription
GROUP BY plan_type
ORDER BY churn_rate DESC;
```

### State-wise churn

``` sql
SELECT
    c.state,
    COUNT(*) AS total_customers,
    SUM(s.churn_status = 'Churned') AS churned_customers,
    ROUND(100 * SUM(s.churn_status = 'Churned') / COUNT(*), 2) AS churn_rate
FROM db_customer AS c
JOIN db_subscription AS s
    ON c.customerid = s.customerid
GROUP BY c.state
ORDER BY churn_rate DESC;
```

### High-risk active customers

``` sql
SELECT
    c.customerid,
    c.name,
    c.state,
    s.plan_type,
    s.contract_type,
    s.monthly_charges,
    s.churn_score,
    s.risk_segment
FROM db_customer AS c
JOIN db_subscription AS s
    ON c.customerid = s.customerid
WHERE s.churn_status = 'Active'
  AND s.risk_segment = 'High Risk'
ORDER BY s.churn_score DESC;
```

### Customer satisfaction by churn status

``` sql
SELECT
    s.churn_status,
    ROUND(AVG(cs.csat_score), 2) AS average_csat,
    SUM(cs.escalations) AS total_escalations,
    ROUND(AVG(cs.escalations), 2) AS average_escalations
FROM db_subscription AS s
JOIN db_support AS cs
    ON s.customerid = cs.customerid
GROUP BY s.churn_status;
```

## Business Recommendations

Based on the observed results in this practice dataset:

1.  **Review monthly contracts:** Their observed churn rate is 42.37%,
    substantially higher than the annual-contract rate. Investigate
    renewal experience, pricing, and customer feedback before deciding
    on retention offers.
2.  **Investigate the Basic plan:** It has the highest plan-level churn
    rate (37.19%). Review feature usage, perceived value, and support
    needs for Basic customers.
3.  **Prioritize high-risk active customers:** The current heuristic
    risk segmentation identifies 80 active customers in the High Risk
    segment. They may be candidates for proactive outreach.
4.  **Review state-level differences:** Maharashtra and Telangana have
    the highest observed state churn rates. Check whether these
    differences are consistent and whether sample sizes or service
    conditions explain them.
5.  **Investigate support escalations:** Churned customers have a higher
    average escalation count (0.43) than active customers (0.28). Review
    escalation reasons and resolution times.
6.  **Do not rely on CSAT alone:** The average CSAT values are similar
    in both groups. Analyze additional factors before drawing
    conclusions.

These are investigation priorities, not proof of causation.

## Limitations and Assumptions

-   The dataset is synthetic/practice data, not verified
    production-company data.
-   The analysis contains 1,000 customer records and one subscription
    and support record per customer in the current dataset.
-   Churn is defined as a non-null `cancellation_date`; a missing
    cancellation date is treated as active.
-   The risk segments use project-defined score thresholds and are not
    calibrated probabilities.
-   Revenue at risk is a proxy: monthly charges for active customers
    with a high-risk score. It is not a forecast of realized revenue
    loss.
-   The currency unit is not specified in the dataset.
-   The CSAT comparison is descriptive and does not prove that
    satisfaction causes or prevents churn.
-   The tenure calculation for active customers uses the processing
    date, so results can change when the project is rerun at a later
    date.

## Future Improvements

-   Complete MySQL Workbench imports and validate row counts and data
    types.
-   Save all database creation and analysis statements in
    `sql/customer_churn_analysis.sql`.
-   Build an interactive Power BI dashboard with churn, revenue,
    contract, plan, state, and risk filters.
-   Add automated data-quality checks and reproducible project
    configuration.
-   Explore statistical analysis and a properly evaluated
    machine-learning churn model.
-   Add model validation, precision/recall, ROC-AUC, and explainability
    if predictive modelling is implemented.
-   Add screenshots of all seven generated charts and the final Power BI
    dashboard.
-   Publish the finished project to GitHub with clear setup instructions
    and a documented dataset source.

------------------------------------------------------------------------

## Author

**Shubham Gupta**\
Aspiring Data Analyst \| Python \| SQL \| Power BI \| AI/ML

For portfolio use, update this section with your preferred GitHub and
LinkedIn profile links before publishing.
