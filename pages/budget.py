
import streamlit as st
import requests

st.title("Budget Management")

# ADD BUDGET
st.subheader("Add Budget")

with st.form("Add Budget"):
    category = st.selectbox(
        "Budget Category",
        ["Food", "Transportation", "Shopping", "Rent",
         "Bills", "Healthcare", "Education", "Entertainment", "Other"]
    )

    amount = st.number_input("Budget Amount", min_value=0.0)

    period = st.selectbox(
        "Budget Period",
        ["Monthly", "Yearly"]
    )

    save = st.form_submit_button("Save Budget")

if save:
    data = {
        "user_email": st.session_state["email"],
        "category": category,
        "amount": amount,
        "period": period
    }

    res = requests.post(
        "https://ai-personal-finance-agent-1600.onrender.com/AddBudget",
        json=data
    )

    st.success(res.json()["message"])
    st.rerun()


# DISPLAY BUDGETS
st.subheader("Your Budgets")

res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetBudget/{st.session_state['email']}"
)

budget_data = res.json()

for i in budget_data:
    c1, c2, c3, c4, c5 = st.columns([2, 2, 1, 1, 1])

    c1.write(i["category"])
    c2.write(f"₹ {i['amount']}")
    c3.write(i["period"])

    if c4.button("Edit", key="edit_" + i["id"]):
        st.session_state["edit_budget_id"] = i["id"]
        st.session_state["edit_budget_category"] = i["category"]
        st.session_state["edit_budget_amount"] = float(i["amount"])
        st.session_state["edit_budget_period"] = i["period"]
        st.rerun()

    if c5.button("Delete", key="delete_" + i["id"]):
        st.session_state["delete_budget_id"] = i["id"]
        st.rerun()

    st.divider()


# EDIT BUDGET
if "edit_budget_id" in st.session_state:

    @st.dialog("Edit Budget")
    def edit_budget():
        categories = [
            "Food", "Transportation", "Shopping", "Rent",
            "Bills", "Healthcare", "Education", "Entertainment", "Other"
        ]

        category = st.selectbox(
            "Category",
            categories,
            index=categories.index(st.session_state["edit_budget_category"])
        )

        amount = st.number_input(
            "Budget Amount",
            min_value=0.0,
            value=st.session_state["edit_budget_amount"]
        )

        period = st.selectbox(
            "Budget Period",
            ["Monthly", "Yearly"],
            index=["Monthly", "Yearly"].index(
                st.session_state["edit_budget_period"]
            )
        )

        if st.button("Update Budget"):
            data = {
                "category": category,
                "amount": amount,
                "period": period
            }

            res = requests.put(
                f"https://ai-personal-finance-agent-1600.onrender.com/UpdateBudget/{st.session_state['edit_budget_id']}",
                json=data
            )

            st.success(res.json()["message"])

            del st.session_state["edit_budget_id"]
            del st.session_state["edit_budget_category"]
            del st.session_state["edit_budget_amount"]
            del st.session_state["edit_budget_period"]

            st.rerun()

    edit_budget()


# DELETE BUDGET
if "delete_budget_id" in st.session_state:

    @st.dialog("Confirm Delete")
    def delete_budget():
        st.write("Are you sure you want to delete this budget?")

        if st.button("Yes, Delete"):
            res = requests.delete(
                f"https://ai-personal-finance-agent-1600.onrender.com/DeleteBudget/{st.session_state['delete_budget_id']}"
            )

            st.success(res.json()["message"])
            del st.session_state["delete_budget_id"]
            st.rerun()

        if st.button("Cancel"):
            del st.session_state["delete_budget_id"]
            st.rerun()

    delete_budget()
