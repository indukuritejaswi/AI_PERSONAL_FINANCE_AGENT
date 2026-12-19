
import streamlit as st
import requests

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if "user" not in st.session_state:
    st.session_state["user"] = ""

if "email" not in st.session_state:
    st.session_state["email"] = ""


def login_page():

    st.title("AI Personal Finance Agent")
    st.divider()

    t1, t2 = st.tabs(["Login", "Register"])

    with t1:

        with st.form("Login Form"):

            email = st.text_input("Email")
            password = st.text_input("Password", type="password")

            login_btn = st.form_submit_button("Login")

        if login_btn:

            payload = {
                "email": email,
                "password": password
            }

            response = requests.post(
                "https://ai-personal-finance-agent-1600.onrender.com/login",
                json=payload
            )

            result = response.json()

            if result["message"] == "login successful":

                st.session_state["logged_in"] = True
                st.session_state["user"] = result["user"]
                st.session_state["email"] = result["email"]

                st.rerun()

            else:
                st.error(result["message"])

    with t2:

        with st.form("Register Form"):

            name = st.text_input("Name")
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            reg_btn = st.form_submit_button("Register")

        if reg_btn:

            if not name:
                st.error("Please enter your name")

            elif not email:
                st.error("Please enter your email")

            elif not password:
                st.error("Please enter your password")

            elif password != confirm_password:
                st.error("Passwords do not match")

            else:

                payload = {
                    "name": name,
                    "email": email,
                    "password": password
                }

                response = requests.post(
                    "https://ai-personal-finance-agent-1600.onrender.com/registration",
                    json=payload
                )

                result = response.json()

                if result["message"] == "successfully registered":
                    st.success(result["message"])
                else:
                    st.error(result["message"])


ai_assistant = st.Page(
    "../pages/ai_assistant.py",
    title="AI Assistant",
    icon="🤖"
)

budget = st.Page(
    "../pages/budget.py",
    title="Budget",
    icon="📊"
)

savings = st.Page(
    "../pages/savings.py",
    title="Savings",
    icon="🎯"
)

expenses = st.Page(
    "../pages/expenses.py",
    title="Expenses",
    icon="💸"
)

dashboard = st.Page(
    "../pages/dashboard.py",
    title="Dashboard",
    icon="🏠",
    default=True
)

income = st.Page(
    "../pages/income.py",
    title="Income",
    icon="💰"
)

login = st.Page(
    login_page,
    title="Login / Register"
)


if st.session_state["logged_in"]:

    pg = st.navigation([
        dashboard,
        income,
        expenses,
        budget,
        savings,
        ai_assistant
    ])

else:

    pg = st.navigation([
        login
    ])

pg.run()
