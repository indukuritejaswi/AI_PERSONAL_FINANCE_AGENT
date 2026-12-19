
import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# Header and Logout
col1, col2 = st.columns([5, 1])

with col1:
    st.title("AI Personal Finance Agent")

with col2:
    if st.button("Logout"):
        st.session_state["logged_in"] = False
        st.session_state["user"] = ""
        st.session_state["email"] = ""
        st.rerun()

st.subheader("Financial Dashboard")
st.write("Welcome", st.session_state["user"])

# Filters
st.subheader("Filter Financial Data")

filter_type = st.selectbox(
    "Select Filter",
    ["Monthly", "Yearly"]
)

selected_year = st.selectbox(
    "Select Year",
    [2025, 2026, 2027]
)

if filter_type == "Monthly":
    selected_month = st.selectbox(
        "Select Month",
        ["January", "February", "March", "April", "May", "June",
         "July", "August", "September", "October", "November", "December"]
    )

    month_number = datetime.strptime(selected_month, "%B").month

# Fetch Income
income_res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetIncome/{st.session_state['email']}"
)
income_data = income_res.json()

# Fetch Expenses
expense_res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetExpense/{st.session_state['email']}"
)
expense_data = expense_res.json()

# Fetch Savings
savings_res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetSavings/{st.session_state['email']}"
)
savings_data = savings_res.json()

# Fetch Budgets
budget_res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetBudget/{st.session_state['email']}"
)
budget_data = budget_res.json()

# Filter Income
if filter_type == "Monthly":
    filtered_income = [
        i for i in income_data
        if datetime.strptime(i["income_date"], "%Y-%m-%d").month == month_number
        and datetime.strptime(i["income_date"], "%Y-%m-%d").year == selected_year
    ]
else:
    filtered_income = [
        i for i in income_data
        if datetime.strptime(i["income_date"], "%Y-%m-%d").year == selected_year
    ]

# Filter Expenses
if filter_type == "Monthly":
    filtered_expenses = [
        e for e in expense_data
        if datetime.strptime(e["expense_date"], "%Y-%m-%d").month == month_number
        and datetime.strptime(e["expense_date"], "%Y-%m-%d").year == selected_year
    ]
else:
    filtered_expenses = [
        e for e in expense_data
        if datetime.strptime(e["expense_date"], "%Y-%m-%d").year == selected_year
    ]

# Calculate Totals
total_income = sum(float(i["amount"]) for i in filtered_income)
total_expenses = sum(float(e["amount"]) for e in filtered_expenses)
available_balance = total_income - total_expenses

# Total Savings (All Time)
total_savings = sum(float(i["saved_amount"]) for i in savings_data)

st.divider()

# Financial Summary
st.subheader("Financial Summary")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Income", f"₹ {total_income:,.2f}")

with col2:
    st.metric("Total Expenses", f"₹ {total_expenses:,.2f}")

col3, col4 = st.columns(2)

with col3:
    st.metric("Available Balance", f"₹ {available_balance:,.2f}")

with col4:
    st.metric("Total Savings", f"₹ {total_savings:,.2f}")

st.divider()

# Income vs Expenses
st.subheader("Income vs Expenses")

chart_data = {
    "Category": ["Income", "Expenses"],
    "Amount": [total_income, total_expenses]
}

st.bar_chart(
    chart_data,
    x="Category",
    y="Amount"
)

st.divider()

# Expense Category Breakdown
category_totals = {}

for expense in filtered_expenses:
    category = expense["category"]
    amount = float(expense["amount"])

    if category in category_totals:
        category_totals[category] += amount
    else:
        category_totals[category] = amount

category_df = pd.DataFrame(
    list(category_totals.items()),
    columns=["Category", "Amount"]
)

st.subheader("Expense Category Breakdown")

if not category_df.empty:
    st.vega_lite_chart(category_df, {
        "mark": "arc",
        "encoding": {
            "theta": {"field": "Amount", "type": "quantitative"},
            "color": {"field": "Category", "type": "nominal"}
        }
    })
else:
    st.info("No expenses found for this period.")

st.divider()

# Spending Trend
if filter_type == "Monthly":
    st.subheader("Daily Spending Trend")
    trend_data = {}

    for expense in filtered_expenses:
        date = expense["expense_date"]
        amount = float(expense["amount"])

        if date in trend_data:
            trend_data[date] += amount
        else:
            trend_data[date] = amount

    trend_df = pd.DataFrame(
        list(trend_data.items()),
        columns=["Date", "Amount"]
    )

    if not trend_df.empty:
        trend_df = trend_df.sort_values("Date")
        st.line_chart(trend_df, x="Date", y="Amount")
    else:
        st.info("No expenses found for this month.")

else:
    st.subheader("Monthly Spending Trend")
    trend_data = {}

    for expense in filtered_expenses:
        month = expense["expense_date"][:7]
        amount = float(expense["amount"])

        if month in trend_data:
            trend_data[month] += amount
        else:
            trend_data[month] = amount

    trend_df = pd.DataFrame(
        list(trend_data.items()),
        columns=["Month", "Amount"]
    )

    if not trend_df.empty:
        trend_df = trend_df.sort_values("Month")
        st.line_chart(trend_df, x="Month", y="Amount")
    else:
        st.info("No expenses found for this year.")

st.divider()

# Budget vs Actual Spending
budget_comparison = []

for budget in budget_data:
    if budget["period"] == filter_type:
        category = budget["category"]

        budget_comparison.append({
            "Category": category,
            "Budget": float(budget["amount"]),
            "Actual": category_totals.get(category, 0)
        })

budget_df = pd.DataFrame(budget_comparison)

st.subheader("Budget vs Actual Spending")

if not budget_df.empty:
    st.bar_chart(
        budget_df,
        x="Category",
        y=["Budget", "Actual"]
    )
else:
    st.info(f"No {filter_type.lower()} budgets found.")

st.divider()

# Savings Goal Progress
st.subheader("Savings Goal Progress")

if savings_data:
    for goal in savings_data:
        st.write(goal["goal_name"])

        st.progress(
            min(
                float(goal["saved_amount"]) / float(goal["target_amount"]),
                1.0
            ) if float(goal["target_amount"]) > 0 else 0.0
        )

        st.write(
            f"₹ {goal['saved_amount']} / ₹ {goal['target_amount']}"
        )
else:
    st.info("No savings goals found.")
