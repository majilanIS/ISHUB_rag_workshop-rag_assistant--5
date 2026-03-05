import streamlit as st
import requests

BACKEND_URL = "https://ishub-rag-workshop-rag-assistant-5.onrender.com"

st.title("📚 RAG Assistant")

# ------------------- PDF Upload -------------------
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    files = {"file": uploaded_file.getvalue()}
    response = requests.post(f"{BACKEND_URL}/upload", files=files)
    try:
        data = response.json()
        st.success(data["message"])
    except Exception as e:
        st.error(f"Failed to parse JSON. Status: {response.status_code}\nRaw response: {response.text}")

# ------------------- Ask Question -------------------
question = st.text_input("Ask a question")

if st.button("Ask"):
    if question.strip() != "":
        response = requests.post(
            f"{BACKEND_URL}/ask",
            json={"question": question}
        )
        st.write("### Answer:")
        try:
            data = response.json()
            st.write(data["answer"])
        except Exception as e:
            st.error(f"Failed to parse JSON. Status: {response.status_code}\nRaw response: {response.text}")

# ------------------- Show History -------------------
if st.button("Show History"):
    history = requests.get(f"{BACKEND_URL}/history").json()
    st.write("### History (last 7 days):")
    if history:
        for h in history:
            st.markdown(f"**{h['timestamp']}**")
            st.markdown(f"**Q:** {h['question']}")
            st.markdown(f"**A:** {h['answer']}\n")
    else:
        st.write("No history yet.")
