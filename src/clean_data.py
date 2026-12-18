
import pandas as pd
from pathlib import Path

# =====================================
# PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = DATA_DIR / "cleaned"

# Create cleaned folder automatically
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# =====================================
# LOAD DATA
# =====================================

def load_data(filename):

    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(file_path)

    print(f"\nLoaded {filename}: {df.shape}")

    return df


# =====================================
# CLEAN COLUMN NAMES
# =====================================

def clean_columns(df):

    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    return df


# =====================================
# REMOVE DUPLICATES
# =====================================

def remove_duplicates(df, name):

    before = len(df)

    df = df.drop_duplicates().copy()

    after = len(df)

    print(f"{name}: {before} rows -> {after} after duplicate removal")

    return df


# =====================================
# CONVERT DATE COLUMNS
# =====================================

def convert_dates(df, columns):

    df = df.copy()

    for col in columns:

        if col in df.columns:
            df[col] = pd.to_datetime(
                df[col],
                errors="coerce"
            )

    return df


# =====================================
# SAVE CLEANED DATA
# =====================================

def save_cleaned_data(df, filename):

    output_path = OUTPUT_DIR / filename

    df.to_csv(output_path, index=False)

    print(f"Saved: {output_path}")


# =====================================
# CLEAN CUSTOMERS
# =====================================

def clean_customers():

    df = load_data("customers.csv")

    df = clean_columns(df)

    df = remove_duplicates(df, "CUSTOMERS")

    df = convert_dates(df, ["dob"])

    print("\nCustomer Missing Values:")
    print(df.isnull().sum())

    save_cleaned_data(df, "customers_clean.csv")

    return df


# =====================================
# CLEAN SUBSCRIPTIONS
# =====================================

def clean_subscriptions():

    df = load_data("subscriptions.csv")

    df = clean_columns(df)

    df = remove_duplicates(df, "SUBSCRIPTIONS")

    date_columns = [
        "subscription_start_date",
        "renewal_date",
        "cancellation_date"
    ]

    df = convert_dates(df, date_columns)

    print("\nSubscription Missing Values:")
    print(df.isnull().sum())

    save_cleaned_data(df, "subscriptions_clean.csv")

    return df


# =====================================
# CLEAN SUPPORT
# =====================================

def clean_support():

    df = load_data("support.csv")

    df = clean_columns(df)

    df = remove_duplicates(df, "SUPPORT")

    df = convert_dates(df, ["complaint_date"])

    print("\nSupport Missing Values:")
    print(df.isnull().sum())

    save_cleaned_data(df, "support_clean.csv")

    return df


# =====================================
# MAIN FUNCTION
# =====================================

def main():

    print("\nCUSTOMER CHURN DATA CLEANING STARTED")

    customers = clean_customers()

    subscriptions = clean_subscriptions()

    support = clean_support()

    print("\n========== CLEANING COMPLETED ==========")

    print("Customers:", customers.shape)
    print("Subscriptions:", subscriptions.shape)
    print("Support:", support.shape)

    print("\nOutput folder:", OUTPUT_DIR)


if __name__ == "__main__":
    main()
