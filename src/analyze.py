
import pandas as pd
from pathlib import Path

# --------------------------------
# PROJECT PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"

CUSTOMERS_FILE = REPORT_DIR / "customers_features.csv"
SUBSCRIPTIONS_FILE = REPORT_DIR / "subscriptions_features.csv"
SUPPORT_FILE = REPORT_DIR / "support_features.csv"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------
# LOAD DATA
# --------------------------------

def load_data():

    customers = pd.read_csv(CUSTOMERS_FILE)
    subscriptions = pd.read_csv(SUBSCRIPTIONS_FILE)
    support = pd.read_csv(SUPPORT_FILE)

    return customers, subscriptions, support


# --------------------------------
# MERGE DATA
# --------------------------------

def merge_data(customers, subscriptions, support):

    data = customers.merge(
        subscriptions,
        on="customerid",
        how="inner"
    )

    data = data.merge(
        support,
        on="customerid",
        how="left"
    )

    return data


# --------------------------------
# OVERALL CHURN ANALYSIS
# --------------------------------

def overall_churn_analysis(data):

    total_customers = data["customerid"].nunique()

    churned = (data["churn_status"] == "Churned").sum()
    active = (data["churn_status"] == "Active").sum()

    churn_rate = (churned / total_customers) * 100
    retention_rate = (active / total_customers) * 100

    print("\n========== OVERALL CHURN ANALYSIS ==========")

    print("Total Customers:", total_customers)
    print("Churned Customers:", churned)
    print("Active Customers:", active)
    print(f"Churn Rate: {churn_rate:.2f}%")
    print(f"Retention Rate: {retention_rate:.2f}%")

    summary = pd.DataFrame({
        "metric": [
            "Total Customers",
            "Churned Customers",
            "Active Customers",
            "Churn Rate",
            "Retention Rate"
        ],
        "value": [
            total_customers,
            churned,
            active,
            round(churn_rate, 2),
            round(retention_rate, 2)
        ]
    })

    summary.to_csv(
        REPORT_DIR / "overall_churn_summary.csv",
        index=False
    )


# --------------------------------
# CHURN BY CATEGORY
# --------------------------------

def churn_by_category(data, column):

    result = (
        data.groupby(column, dropna=False)
        .agg(
            total_customers=("customerid", "nunique"),
            churned_customers=(
                "churn_status",
                lambda x: (x == "Churned").sum()
            )
        )
        .reset_index()
    )

    result["churn_rate"] = (
        result["churned_customers"]
        / result["total_customers"]
        * 100
    ).round(2)

    result = result.sort_values(
        "churn_rate",
        ascending=False
    )

    print(f"\n========== CHURN BY {column.upper()} ==========")
    print(result.to_string(index=False))

    result.to_csv(
        REPORT_DIR / f"churn_by_{column}.csv",
        index=False
    )


# --------------------------------
# REVENUE ANALYSIS
# --------------------------------

def revenue_analysis(data):

    active_data = data[
        data["churn_status"] == "Active"
    ]

    total_revenue = active_data["monthly_charges"].sum()

    revenue_at_risk = data[
        data["revenue_at_risk"] > 0
    ]["revenue_at_risk"].sum()

    average_charge = data["monthly_charges"].mean()

    print("\n========== REVENUE ANALYSIS ==========")

    print(f"Active Monthly Revenue: {total_revenue:.2f}")
    print(f"Monthly Revenue at Risk: {revenue_at_risk:.2f}")
    print(f"Average Monthly Charges: {average_charge:.2f}")


# --------------------------------
# RISK ANALYSIS
# --------------------------------

def risk_analysis(data):

    result = (
        data.groupby("risk_segment")
        .agg(
            total_customers=("customerid", "nunique"),
            active_customers=(
                "churn_status",
                lambda x: (x == "Active").sum()
            )
        )
        .reset_index()
    )

    print("\n========== RISK SEGMENT ANALYSIS ==========")
    print(result.to_string(index=False))

    result.to_csv(
        REPORT_DIR / "risk_segment_analysis.csv",
        index=False
    )


# --------------------------------
# CUSTOMER SUPPORT ANALYSIS
# --------------------------------

def support_analysis(data):

    result = (
        data.groupby("churn_status")
        .agg(
            average_csat=("csat_score", "mean"),
            total_escalations=("escalations", "sum"),
            average_escalations=("escalations", "mean")
        )
        .round(2)
        .reset_index()
    )

    print("\n========== CUSTOMER SUPPORT ANALYSIS ==========")
    print(result.to_string(index=False))

    result.to_csv(
        REPORT_DIR / "support_churn_analysis.csv",
        index=False
    )


# --------------------------------
# MAIN FUNCTION
# --------------------------------

def main():

    print("\nCUSTOMER CHURN EDA STARTED")

    customers, subscriptions, support = load_data()

    data = merge_data(
        customers,
        subscriptions,
        support
    )

    print("\nMerged Dataset Shape:", data.shape)

    overall_churn_analysis(data)

    churn_by_category(data, "subscription_type")
    churn_by_category(data, "contract_type")
    churn_by_category(data, "plan_type")
    churn_by_category(data, "state")

    revenue_analysis(data)

    risk_analysis(data)

    support_analysis(data)

    print("\nEDA COMPLETED SUCCESSFULLY!")
    print("Reports saved in:", REPORT_DIR)


if __name__ == "__main__":
    main()

