
import streamlit as st
import requests
from datetime import date

st.title("Income Management")

with st.form("Add Income"):

    source = st.selectbox(
        "Income Source",
        ["Salary", "Freelancing", "Business", "Other"]
    )

    amount = st.number_input("Amount", min_value=0.0)
    income_date = st.date_input("Income Date")

    save = st.form_submit_button("Save")

if save:

    data = {
        "user_email": st.session_state["email"],
        "source": source,
        "amount": amount,
        "income_date": str(income_date)
    }

    res = requests.post("https://ai-personal-finance-agent-1600.onrender.com/AddIncome", json=data)
    st.success(res.json()["message"])
    st.rerun()

st.subheader("Your Income Records")

res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetIncome/{st.session_state['email']}"
)

income_data = res.json()

for i in income_data:

    c1, c2, c3, c4, c5 = st.columns([2, 1, 2, 1, 1])

    c1.write(i["source"])
    c2.write(f"₹ {i['amount']}")
    c3.write(i["income_date"])

    if c4.button("Edit", key="edit_" + i["id"]):
        st.session_state["edit_id"] = i["id"]
        st.session_state["edit_source"] = i["source"]
        st.session_state["edit_amount"] = float(i["amount"])
        st.session_state["edit_date"] = date.fromisoformat(i["income_date"])
        st.rerun()

    if c5.button("Delete", key="delete_" + i["id"]):
        st.session_state["delete_id"] = i["id"]
        st.rerun()

    st.divider()

if "edit_id" in st.session_state:

    @st.dialog("Edit Income")
    def edit_income():

        source = st.selectbox(
            "Income Source",
            ["Salary", "Freelancing", "Business", "Other"],
            index=["Salary", "Freelancing", "Business", "Other"].index(
                st.session_state["edit_source"]
            )
        )

        amount = st.number_input(
            "Amount",
            min_value=0.0,
            value=st.session_state["edit_amount"]
        )

        income_date = st.date_input(
            "Income Date",
            value=st.session_state["edit_date"]
        )

        if st.button("Update Income"):

            data = {
                "source": source,
                "amount": amount,
                "income_date": str(income_date)
            }

            res = requests.put(
                f"https://ai-personal-finance-agent-1600.onrender.com/UpdateIncome/{st.session_state['edit_id']}",
                json=data
            )

            st.success(res.json()["message"])

            del st.session_state["edit_id"]
            del st.session_state["edit_source"]
            del st.session_state["edit_amount"]
            del st.session_state["edit_date"]

            st.rerun()

    edit_income()

if "delete_id" in st.session_state:

    @st.dialog("Confirm Delete")
    def delete_income():

        st.write("Are you sure you want to delete this income record?")

        if st.button("Yes, Delete"):

            res = requests.delete(
                f"https://ai-personal-finance-agent-1600.onrender.com/DeleteIncome/{st.session_state['delete_id']}"
            )

            st.success(res.json()["message"])

            del st.session_state["delete_id"]

            st.rerun()

        if st.button("Cancel"):

            del st.session_state["delete_id"]

            st.rerun()

    delete_income()