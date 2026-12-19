
import streamlit as st
import requests

st.title("🤖 AI Personal Finance Assistant")

st.write("Ask me anything about personal finance or your uploaded PDF!")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

if "pdf_processed" not in st.session_state:
    st.session_state["pdf_processed"] = False


uploaded_pdf = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_pdf is not None:

    if st.button("Process PDF"):

        try:
            response = requests.post(
                "https://ai-personal-finance-agent-1600.onrender.com/upload_pdf",
                files={
                    "file": (
                        uploaded_pdf.name,
                        uploaded_pdf.getvalue(),
                        "application/pdf"
                    )
                }
            )

            if response.status_code == 200:

                result = response.json()

                st.session_state["pdf_processed"] = True

                st.success(result["message"])
                st.write("Filename:", result["filename"])
                st.write("Total chunks:", result["total_chunks"])

            else:
                st.session_state["pdf_processed"] = False
                st.error("Unable to process PDF.")
                st.write(response.text)

        except requests.exceptions.ConnectionError:
            st.error("Unable to connect to the backend. Start your FastAPI server.")


if st.session_state["pdf_processed"]:
    st.success("Your PDF is ready for questions.")


for message in st.session_state["messages"]:

    with st.chat_message(message["role"]):
        st.write(message["content"])


user_question = st.chat_input("Ask your finance question...")


if user_question:

    st.session_state["messages"].append({
        "role": "user",
        "content": user_question
    })

    try:
        response = requests.post(
            "https://ai-personal-finance-agent-1600.onrender.com/ai_assistant",
            json={
                "question": user_question,
                "user_email": st.session_state["email"]
            }
        )

        if response.status_code == 200:

            answer = response.json()["answer"]

            st.session_state["messages"].append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()

        else:
            st.error("Unable to get a response from the AI Assistant.")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error("Unable to connect to the backend. Start your FastAPI server.")
