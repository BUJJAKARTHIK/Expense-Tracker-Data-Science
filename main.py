import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# STEP 1: CREATE SYNTHETIC DATA
# -----------------------------
np.random.seed(42)

dates = pd.date_range(start="2024-01-01", periods=200)

categories = ["Food", "Rent", "Travel", "Shopping", "Bills", "Entertainment"]
payment_methods = ["Cash", "Card", "UPI"]

data = pd.DataFrame({
    "Date": np.random.choice(dates, 200),
    "Category": np.random.choice(categories, 200),
    "Amount": np.random.randint(100, 5000, 200),
    "Payment_Method": np.random.choice(payment_methods, 200)
})

data.to_csv("data/expenses.csv", index=False)

# -----------------------------
# STEP 2: LOAD DATA
# -----------------------------
df = pd.read_csv("data/expenses.csv")

# -----------------------------
# STEP 3: CLEANING
# -----------------------------
df["Date"] = pd.to_datetime(df["Date"])
df.dropna(inplace=True)

# -----------------------------
# STEP 4: FEATURE ENGINEERING
# -----------------------------
df["Month"] = df["Date"].dt.to_period("M")

# -----------------------------
# STEP 5: ANALYSIS
# -----------------------------
category_spending = df.groupby("Category")["Amount"].sum()
monthly_spending = df.groupby("Month")["Amount"].sum()

print("\nCategory Spending:\n", category_spending)
print("\nMonthly Spending:\n", monthly_spending)

# -----------------------------
# STEP 6: VISUALIZATION
# -----------------------------
plt.figure()
category_spending.plot(kind='bar')
plt.title("Category-wise Spending")
plt.savefig("outputs/category_spending.png")

plt.figure()
category_spending.plot(kind='pie', autopct='%1.1f%%')
plt.title("Spending Distribution")
plt.savefig("outputs/pie_chart.png")

plt.figure()
monthly_spending.plot()
plt.title("Monthly Spending Trend")
plt.savefig("outputs/monthly_trend.png")

# -----------------------------
# STEP 7: INSIGHTS
# -----------------------------
max_category = category_spending.idxmax()
print(f"\nHighest spending category: {max_category}")