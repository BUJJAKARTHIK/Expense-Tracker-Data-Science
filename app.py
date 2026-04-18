import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Expense Tracker Dashboard", layout="wide")

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/expenses.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    return df

df = load_data()

st.title("💰 Expense Tracker Dashboard")

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

df_filtered = df[df["Category"].isin(category_filter)]

# -----------------------------
# KPIs
# -----------------------------
total_spending = df_filtered["Amount"].sum()
avg_spending = df_filtered["Amount"].mean()
max_spending = df_filtered["Amount"].max()

col1, col2, col3 = st.columns(3)

col1.metric("Total Spending", f"₹{total_spending}")
col2.metric("Average Spending", f"₹{round(avg_spending, 2)}")
col3.metric("Max Transaction", f"₹{max_spending}")

# -----------------------------
# CATEGORY ANALYSIS
# -----------------------------
st.subheader("Category-wise Spending")

category_data = df_filtered.groupby("Category")["Amount"].sum()

fig1, ax1 = plt.subplots()
category_data.plot(kind="bar", ax=ax1)
st.pyplot(fig1)

# -----------------------------
# PIE CHART
# -----------------------------
st.subheader("Spending Distribution")

fig2, ax2 = plt.subplots()
category_data.plot(kind="pie", autopct="%1.1f%%", ax=ax2)
st.pyplot(fig2)

# -----------------------------
# MONTHLY TREND
# -----------------------------
st.subheader("Monthly Trend")

monthly_data = df_filtered.groupby("Month")["Amount"].sum()

fig3, ax3 = plt.subplots()
monthly_data.plot(ax=ax3)
st.pyplot(fig3)

# -----------------------------
# INSIGHTS
# -----------------------------
st.subheader("Insights")

top_category = category_data.idxmax()

st.write(f"📌 Highest spending category: **{top_category}**")

if total_spending > 200000:
    st.warning("⚠️ High spending detected! Consider reducing expenses.")
else:
    st.success("✅ Spending is under control.")


payment_analysis = df.groupby("Payment_Method")["Amount"].sum()
print(payment_analysis)