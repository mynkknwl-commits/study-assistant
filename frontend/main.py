import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Assistant")
st.write("Upload your notes and start learning with AI.")
uploaded_file = st.file_uploader(
    "Upload your study notes",
    type = ["pdf"]
)

if uploaded_file is not None:
    if st.button("Extract Notes"):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }

        response = requests.post(
            f"{API_URL}/pdf/upload",
            files=files,
            timeout=60
        )

        if response.status_code == 200:
            data = response.json()

            st.session_state["notes"] = data["text"]

            st.success("PDF extracted successfully!")

        else:
            st.error("Failed to extract PDF")


if "notes" in st.session_state:
    st.text_area(
        "Extracted Notes",
        value=st.session_state["notes"],
        height=300,
        disabled=True
    )

if "notes" in st.session_state:

    st.divider()
    st.subheader("Generate Flashcards")

    count = st.slider(
        "Number of flashcards",
        min_value=1,
        max_value=20,
        value=5
    )

    if st.button("Generate Flashcards"):

        payload = {
            "notes": st.session_state["notes"],
            "count": count
        }

        with st.spinner("Generating flashcards..."):

            response = requests.post(
                f"{API_URL}/flashcards/generate",
                json=payload,
                timeout=120
            )

            if response.status_code == 200:
                st.session_state["flashcards"] = response.json()
            else:
                st.error("Failed to generate flashcards")

    if "flashcards" in st.session_state:

        data = st.session_state["flashcards"]

        st.subheader(data["topic"])

        for i, card in enumerate(data["flashcards"], start=1):

            with st.expander(f"{i}. {card['question']}"):
                st.write(card["answer"])