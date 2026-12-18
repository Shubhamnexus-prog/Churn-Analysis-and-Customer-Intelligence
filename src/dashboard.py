from pathlib import Path
import sqlite3
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT/"database"/"customer_churn.db"
st.set_page_config(page_title="Customer Churn Intelligence", layout="wide")
st.title("Customer Churn & Customer Intelligence")
st.caption("Exploratory dashboard using the included illustrative sample dataset.")

if not DB.exists():
    st.warning("Database not found. Run: python src/build_database.py")
    st.stop()

with sqlite3.connect(DB) as con:
    df = pd.read_sql_query('''
        SELECT c.state, s.plan_type, s.contract_type, s.cancellation_date,
               s.monthly_charges, s.churn_score,
               COALESCE(sp.Escalations,0) AS escalations
        FROM db_customer c JOIN db_subscription s USING(customerid)
        LEFT JOIN db_support sp USING(customerid)
    ''', con)

df["churned"] = df["cancellation_date"].fillna("").ne("").astype(int)
state_options = ["All"] + sorted(df["state"].dropna().unique().tolist())
selected = st.sidebar.selectbox("State", state_options)
view = df if selected == "All" else df[df["state"] == selected]
rate = view["churned"].mean()*100 if len(view) else 0
a,b,c = st.columns(3)
a.metric("Customers", f"{len(view):,}")
b.metric("Churn rate", f"{rate:.1f}%")
c.metric("Monthly charges at risk", f"₹{view.loc[view.churn_score>70,'monthly_charges'].sum():,.0f}")
st.subheader("Churn by plan")
st.bar_chart(view.groupby("plan_type")["churned"].mean()*100)
st.subheader("Churn by contract")
st.bar_chart(view.groupby("contract_type")["churned"].mean()*100)
st.subheader("Customer records")
st.dataframe(view, use_container_width=True)
