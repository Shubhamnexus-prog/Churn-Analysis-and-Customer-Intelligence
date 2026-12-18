
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------------
# PROJECT PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"
FIGURE_DIR = REPORT_DIR / "figures"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------
# LOAD DATA
# --------------------------------

def load_data():

    customers = pd.read_csv(
        REPORT_DIR / "customers_features.csv"
    )

    subscriptions = pd.read_csv(
        REPORT_DIR / "subscriptions_features.csv"
    )

    support = pd.read_csv(
        REPORT_DIR / "support_features.csv"
    )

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
# 1. CHURN VS RETENTION
# --------------------------------

def plot_churn_retention(data):

    counts = data["churn_status"].value_counts()

    plt.figure(figsize=(7, 5))

    plt.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Customer Churn vs Retention")
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "churn_retention.png",
        dpi=300
    )

    plt.close()


# --------------------------------
# 2. CHURN BY CONTRACT TYPE
# --------------------------------

def plot_contract_churn(data):

    result = (
        data.groupby("contract_type")["churn_status"]
        .apply(lambda x: (x == "Churned").mean() * 100)
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))

    result.plot(kind="bar")

    plt.title("Churn Rate by Contract Type")
    plt.xlabel("Contract Type")
    plt.ylabel("Churn Rate (%)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "contract_churn.png",
        dpi=300
    )

    plt.close()


# --------------------------------
# 3. CHURN BY PLAN TYPE
# --------------------------------

def plot_plan_churn(data):

    result = (
        data.groupby("plan_type")["churn_status"]
        .apply(lambda x: (x == "Churned").mean() * 100)
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))

    result.plot(kind="bar")

    plt.title("Churn Rate by Subscription Plan")
    plt.xlabel("Plan Type")
    plt.ylabel("Churn Rate (%)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "plan_churn.png",
        dpi=300
    )

    plt.close()


# --------------------------------
# 4. CHURN BY STATE
# --------------------------------

def plot_state_churn(data):

    result = (
        data.groupby("state")["churn_status"]
        .apply(lambda x: (x == "Churned").mean() * 100)
        .sort_values()
    )

    plt.figure(figsize=(9, 6))

    result.plot(kind="barh")

    plt.title("Churn Rate by State")
    plt.xlabel("Churn Rate (%)")
    plt.ylabel("State")
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "state_churn.png",
        dpi=300
    )

    plt.close()


# --------------------------------
# 5. CUSTOMER RISK SEGMENTS
# --------------------------------

def plot_risk_segments(data):

    counts = data["risk_segment"].value_counts()

    plt.figure(figsize=(8, 5))

    counts.plot(kind="bar")

    plt.title("Customer Risk Segments")
    plt.xlabel("Risk Segment")
    plt.ylabel("Number of Customers")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "risk_segments.png",
        dpi=300
    )

    plt.close()


# --------------------------------
# 6. REVENUE ANALYSIS
# --------------------------------

def plot_revenue(data):

    active_revenue = data.loc[
        data["churn_status"] == "Active",
        "monthly_charges"
    ].sum()

    revenue_at_risk = data["revenue_at_risk"].sum()

    values = [
        active_revenue,
        revenue_at_risk
    ]

    labels = [
        "Active Monthly Revenue",
        "Revenue at Risk"
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(labels, values)

    plt.title("Monthly Revenue Analysis")
    plt.ylabel("Revenue (dataset currency units)")
    plt.xticks(rotation=10)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "revenue_analysis.png",
        dpi=300
    )

    plt.close()


# --------------------------------
# 7. CUSTOMER SATISFACTION
# --------------------------------

def plot_customer_satisfaction(data):

    result = (
        data.groupby("churn_status")["csat_score"]
        .mean()
    )

    plt.figure(figsize=(7, 5))

    result.plot(kind="bar")

    plt.title("Average Customer Satisfaction")
    plt.xlabel("Customer Status")
    plt.ylabel("Average CSAT Score")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        FIGURE_DIR / "customer_satisfaction.png",
        dpi=300
    )

    plt.close()


# --------------------------------
# MAIN FUNCTION
# --------------------------------

def main():

    print("\nCUSTOMER CHURN VISUALIZATION STARTED")

    data = load_data()

    print("Dataset loaded:", data.shape)

    plot_churn_retention(data)
    plot_contract_churn(data)
    plot_plan_churn(data)
    plot_state_churn(data)
    plot_risk_segments(data)
    plot_revenue(data)
    plot_customer_satisfaction(data)

    print("\nAll charts generated successfully!")

    print("Charts saved in:", FIGURE_DIR)


if __name__ == "__main__":
    main()
