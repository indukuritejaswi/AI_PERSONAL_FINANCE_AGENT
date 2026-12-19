
import streamlit as st
import requests
from datetime import date

st.title("Expense Management")


with st.form("Add Expense"):

    category = st.selectbox(
        "Expense Category",
        ["Food", "Transportation", "Shopping", "Rent",
         "Bills", "Healthcare", "Education", "Entertainment", "Other"]
    )

    amount = st.number_input("Amount", min_value=0.0)

    expense_date = st.date_input("Expense Date")

    save = st.form_submit_button("Save")

if save:

    data = {
        "user_email": st.session_state["email"],
        "category": category,
        "amount": amount,
        "expense_date": str(expense_date)
    }

    res = requests.post(
        "https://ai-personal-finance-agent-1600.onrender.com/AddExpense",
        json=data
    )

    st.success(res.json()["message"])
    st.rerun()


st.subheader("Your Expense Records")

res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetExpense/{st.session_state['email']}"
)

expense_data = res.json()

for i in expense_data:

    c1, c2, c3, c4, c5 = st.columns([2, 1, 2, 1, 1])

    c1.write(i["category"])
    c2.write(f"₹ {i['amount']}")
    c3.write(i["expense_date"])

    if c4.button("Edit", key="edit_" + i["id"]):

        st.session_state["edit_id"] = i["id"]
        st.session_state["edit_category"] = i["category"]
        st.session_state["edit_amount"] = float(i["amount"])
        st.session_state["edit_date"] = date.fromisoformat(i["expense_date"])

        st.rerun()

    if c5.button("Delete", key="delete_" + i["id"]):

        st.session_state["delete_id"] = i["id"]
        st.rerun()

    st.divider()

if "edit_id" in st.session_state:

    @st.dialog("Edit Expense")
    def edit_expense():

        categories = [
            "Food", "Transportation", "Shopping", "Rent",
            "Bills", "Healthcare", "Education", "Entertainment", "Other"
        ]

        category = st.selectbox(
            "Expense Category",
            categories,
            index=categories.index(st.session_state["edit_category"])
        )

        amount = st.number_input(
            "Amount",
            min_value=0.0,
            value=st.session_state["edit_amount"]
        )

        expense_date = st.date_input(
            "Expense Date",
            value=st.session_state["edit_date"]
        )

        if st.button("Update Expense"):

            data = {
                "category": category,
                "amount": amount,
                "expense_date": str(expense_date)
            }

            res = requests.put(
                f"https://ai-personal-finance-agent-1600.onrender.com/UpdateExpense/{st.session_state['edit_id']}",
                json=data
            )

            st.success(res.json()["message"])

            del st.session_state["edit_id"]
            del st.session_state["edit_category"]
            del st.session_state["edit_amount"]
            del st.session_state["edit_date"]

            st.rerun()

    edit_expense()



if "delete_id" in st.session_state:

    @st.dialog("Confirm Delete")
    def delete_expense():

        st.write("Are you sure you want to delete this expense?")

        if st.button("Yes, Delete"):

            res = requests.delete(
                f"https://ai-personal-finance-agent-1600.onrender.com/DeleteExpense/{st.session_state['delete_id']}"
            )

            st.success(res.json()["message"])

            del st.session_state["delete_id"]

            st.rerun()

        if st.button("Cancel"):

            del st.session_state["delete_id"]

            st.rerun()

    delete_expense()
