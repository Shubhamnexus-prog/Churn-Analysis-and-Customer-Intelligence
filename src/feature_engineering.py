
import pandas as pd
import numpy as np
from pathlib import Path

# =====================================
# PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "cleaned"
OUTPUT_DIR = BASE_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# =====================================
# LOAD CLEANED DATA
# =====================================

def load_cleaned_data():

    customers = pd.read_csv(
        DATA_DIR / "customers_clean.csv",
        parse_dates=["dob"]
    )

    subscriptions = pd.read_csv(
        DATA_DIR / "subscriptions_clean.csv",
        parse_dates=[
            "subscription_start_date",
            "renewal_date",
            "cancellation_date"
        ]
    )

    support = pd.read_csv(
        DATA_DIR / "support_clean.csv",
        parse_dates=["complaint_date"]
    )

    return customers, subscriptions, support


# =====================================
# CUSTOMER AGE
# =====================================

def calculate_age(customers):

    customers = customers.copy()

    today = pd.Timestamp.today().normalize()

    customers["age"] = (
        today.year
        - customers["dob"].dt.year
        - (
            (today.month < customers["dob"].dt.month)
            | (
                (today.month == customers["dob"].dt.month)
                & (today.day < customers["dob"].dt.day)
            )
        )
    )

    customers.loc[
        customers["age"].lt(0) | customers["age"].gt(120),
        "age"
    ] = np.nan

    customers["age_group"] = pd.cut(
        customers["age"],
        bins=[0, 25, 45, 120],
        labels=["Young", "Adult", "Senior"],
        include_lowest=True
    )

    return customers


# =====================================
# CHURN STATUS
# =====================================

def calculate_churn_status(subscriptions):

    subscriptions = subscriptions.copy()

    subscriptions["churn_status"] = np.where(
        subscriptions["cancellation_date"].notna(),
        "Churned",
        "Active"
    )

    return subscriptions


# =====================================
# TENURE CALCULATION
# =====================================

def calculate_tenure(subscriptions):

    subscriptions = subscriptions.copy()

    end_date = subscriptions["cancellation_date"].fillna(
        pd.Timestamp.today().normalize()
    )

    subscriptions["tenure_days"] = (
        end_date - subscriptions["subscription_start_date"]
    ).dt.days

    subscriptions["tenure_months"] = (
        subscriptions["tenure_days"] / 30.44
    ).round(1)

    return subscriptions


# =====================================
# RISK SEGMENTATION
# =====================================

def calculate_risk_segment(subscriptions):

    subscriptions = subscriptions.copy()

    subscriptions["risk_segment"] = np.select(
        [
            subscriptions["churn_score"] >= 70,
            subscriptions["churn_score"] >= 40
        ],
        [
            "High Risk",
            "Medium Risk"
        ],
        default="Low Risk"
    )

    return subscriptions


# =====================================
# MONTHLY REVENUE
# =====================================

def calculate_revenue(subscriptions):

    subscriptions = subscriptions.copy()

    subscriptions["monthly_revenue"] = np.where(
        subscriptions["churn_status"] == "Active",
        subscriptions["monthly_charges"],
        0
    )

    subscriptions["revenue_at_risk"] = np.where(
        (subscriptions["churn_score"] >= 70)
        & (subscriptions["churn_status"] == "Active"),
        subscriptions["monthly_charges"],
        0
    )

    return subscriptions


# =====================================
# SUPPORT FEATURES
# =====================================

def create_support_features(support):

    support = support.copy()

    support["escalated"] = np.where(
        support["escalations"] > 0,
        1,
        0
    )

    return support


# =====================================
# MAIN FUNCTION
# =====================================

def main():

    print("\nFEATURE ENGINEERING STARTED")

    customers, subscriptions, support = load_cleaned_data()

    customers = calculate_age(customers)

    subscriptions = calculate_churn_status(subscriptions)
    subscriptions = calculate_tenure(subscriptions)
    subscriptions = calculate_risk_segment(subscriptions)
    subscriptions = calculate_revenue(subscriptions)

    support = create_support_features(support)

    # Save feature-engineered datasets

    customers.to_csv(
        OUTPUT_DIR / "customers_features.csv",
        index=False
    )

    subscriptions.to_csv(
        OUTPUT_DIR / "subscriptions_features.csv",
        index=False
    )

    support.to_csv(
        OUTPUT_DIR / "support_features.csv",
        index=False
    )

    print("\nCUSTOMER FEATURES:")
    print(customers.head())

    print("\nSUBSCRIPTION FEATURES:")
    print(subscriptions[
        [
            "customerid",
            "churn_status",
            "tenure_days",
            "risk_segment",
            "monthly_revenue",
            "revenue_at_risk"
        ]
    ].head())

    print("\nSUPPORT FEATURES:")
    print(support.head())

    print("\nFEATURE ENGINEERING COMPLETED!")


if __name__ == "__main__":
    main()
