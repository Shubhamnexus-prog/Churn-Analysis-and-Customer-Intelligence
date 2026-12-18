from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "database" / "customer_churn.db"

def main():
    with sqlite3.connect(DB) as con:
        con.execute("PRAGMA foreign_keys = ON")
        for table, file in {
            "db_customer": ROOT/"data"/"customers.csv",
            "db_subscription": ROOT/"data"/"subscriptions.csv",
            "db_support": ROOT/"data"/"support.csv",
        }.items():
            df = pd.read_csv(file)
            df.to_sql(table, con, if_exists="replace", index=False)
            print(f"Loaded {len(df):,} rows into {table}")
    print(f"Database created: {DB}")

if __name__ == "__main__":
    main()
