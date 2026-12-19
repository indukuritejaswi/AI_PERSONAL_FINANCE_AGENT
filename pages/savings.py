
import streamlit as st
import requests
from datetime import date

st.title("Savings Management")

st.subheader("Create Savings Goal")

with st.form("Add Savings"):
    goal_name = st.text_input("Goal Name")

    target_amount = st.number_input(
        "Target Amount",
        min_value=0.0
    )

    saved_amount = st.number_input(
        "Already Saved",
        min_value=0.0
    )

    target_date = st.date_input("Target Date")

    save = st.form_submit_button("Save Goal")

if save:
    if saved_amount > target_amount:
        st.error("Saved amount cannot exceed target amount.")
    elif not goal_name.strip():
        st.error("Please enter a goal name.")
    else:
        data = {
            "user_email": st.session_state["email"],
            "goal_name": goal_name,
            "target_amount": target_amount,
            "saved_amount": saved_amount,
            "target_date": str(target_date)
        }

        res = requests.post(
            "https://ai-personal-finance-agent-1600.onrender.com/AddSavings",
            json=data
        )

        st.success(res.json()["message"])
        st.rerun()


st.subheader("Your Savings Goals")

res = requests.get(
    f"https://ai-personal-finance-agent-1600.onrender.com/GetSavings/{st.session_state['email']}"
)

savings_data = res.json()

for i in savings_data:
    c1, c2, c3, c4, c5, c6 = st.columns([2, 2, 2, 1, 1, 1])

    c1.write(i["goal_name"])
    c2.write(f"Target: ₹ {i['target_amount']}")
    c3.write(f"Saved: ₹ {i['saved_amount']}")
    c4.write(i["target_date"])

    if c5.button("Edit", key="edit_" + i["id"]):
        st.session_state["edit_savings_id"] = i["id"]
        st.session_state["edit_goal_name"] = i["goal_name"]
        st.session_state["edit_target_amount"] = float(i["target_amount"])
        st.session_state["edit_saved_amount"] = float(i["saved_amount"])
        st.session_state["edit_target_date"] = date.fromisoformat(i["target_date"])
        st.rerun()

    if c6.button("Delete", key="delete_" + i["id"]):
        st.session_state["delete_savings_id"] = i["id"]
        st.rerun()

    st.progress(
        min(float(i["saved_amount"]) / float(i["target_amount"]), 1.0)
        if float(i["target_amount"]) > 0 else 0.0
    )

    st.divider()


if "edit_savings_id" in st.session_state:

    @st.dialog("Edit Savings Goal")
    def edit_savings():
        goal_name = st.text_input(
            "Goal Name",
            value=st.session_state["edit_goal_name"]
        )

        target_amount = st.number_input(
            "Target Amount",
            min_value=0.0,
            value=st.session_state["edit_target_amount"]
        )

        saved_amount = st.number_input(
            "Already Saved",
            min_value=0.0,
            value=st.session_state["edit_saved_amount"]
        )

        target_date = st.date_input(
            "Target Date",
            value=st.session_state["edit_target_date"]
        )

        if st.button("Update Goal"):
            if saved_amount > target_amount:
                st.error("Saved amount cannot exceed target amount.")
            elif not goal_name.strip():
                st.error("Please enter a goal name.")
            else:
                data = {
                    "goal_name": goal_name,
                    "target_amount": target_amount,
                    "saved_amount": saved_amount,
                    "target_date": str(target_date)
                }

                res = requests.put(
                    f"https://ai-personal-finance-agent-1600.onrender.com/UpdateSavings/{st.session_state['edit_savings_id']}",
                    json=data
                )

                st.success(res.json()["message"])

                del st.session_state["edit_savings_id"]
                del st.session_state["edit_goal_name"]
                del st.session_state["edit_target_amount"]
                del st.session_state["edit_saved_amount"]
                del st.session_state["edit_target_date"]

                st.rerun()

    edit_savings()


if "delete_savings_id" in st.session_state:

    @st.dialog("Confirm Delete")
    def delete_savings():
        st.write("Are you sure you want to delete this savings goal?")

        if st.button("Yes, Delete"):
            res = requests.delete(
                f"https://ai-personal-finance-agent-1600.onrender.com/DeleteSavings/{st.session_state['delete_savings_id']}"
            )

            st.success(res.json()["message"])
            del st.session_state["delete_savings_id"]
            st.rerun()

        if st.button("Cancel"):
            del st.session_state["delete_savings_id"]
            st.rerun()

    delete_savings()
