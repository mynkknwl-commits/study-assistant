import streamlit as st
import requests
import uuid

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

# Session state
defaults = {
    "notes": "",
    "flashcards": None,
    "quiz": None,
    "chat_history": [],
    "thread_id": str(uuid.uuid4())
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Sidebar
st.sidebar.title("📚 Study Assistant")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "PDF Notes", "Flashcards", "Quiz", "Summary", "AI Agent"]
)

st.sidebar.divider()
st.sidebar.caption("AI Powered Learning Platform")

# Dashboard
if page == "Dashboard":
    st.title("📚 AI Study Assistant")
    st.subheader("Your personal AI-powered learning companion.")

    col1, col2, col3 = st.columns(3)

    with col1:
        count = len(st.session_state.flashcards["flashcards"]) if st.session_state.flashcards else 0
        st.metric("Flashcards", count)

    with col2:
        st.metric("Notes Loaded", "Yes" if st.session_state.notes else "No")

    with col3:
        st.metric("Quiz Generated", "Yes" if st.session_state.quiz else "No")

    st.divider()
    st.info("Upload notes, generate flashcards, take quizzes and chat with your AI assistant.")

# PDF Notes
elif page == "PDF Notes":
    st.title("📄 Upload Study Notes")

    uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])

    if uploaded_file and st.button("Extract Notes"):
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }

        try:
            with st.spinner("Extracting notes..."):
                response = requests.post(
                    f"{API_URL}/pdf/upload",
                    files=files,
                    timeout=60
                )

            response.raise_for_status()
            data = response.json()

            st.session_state.notes = data["text"]
            st.session_state.flashcards = None
            st.session_state.quiz = None

            st.success("PDF extracted successfully!")

        except (requests.RequestException, KeyError, ValueError) as e:
            st.error(f"Error: {e}")

    if st.session_state.notes:
        st.subheader("Extracted Notes")
        st.text_area(
            "Your study material",
            value=st.session_state.notes,
            height=350,
            disabled=True
        )

# Flashcards
elif page == "Flashcards":
    st.title("🗂️ Flashcard Generator")

    if not st.session_state.notes:
        st.warning("Please upload your PDF notes first.")

    else:
        count = st.slider("Number of flashcards", 1, 20, 5)

        if st.button("Generate Flashcards"):
            payload = {
                "notes": st.session_state.notes,
                "count": count
            }

            try:
                with st.spinner("Generating flashcards..."):
                    response = requests.post(
                        f"{API_URL}/flashcards/generate",
                        json=payload,
                        timeout=120
                    )

                response.raise_for_status()
                st.session_state.flashcards = response.json()
                st.success("Flashcards generated!")

            except requests.RequestException as e:
                st.error(f"API Error: {e}")

        if st.session_state.flashcards:
            data = st.session_state.flashcards
            st.subheader(data["topic"])

            for i, card in enumerate(data["flashcards"], start=1):
                with st.expander(f"{i}. {card['question']}"):
                    st.write(card["answer"])

# Quiz
elif page == "Quiz":
    st.title("📝 Quiz Generator")

    if not st.session_state.notes:
        st.warning("Please upload your PDF notes first.")

    else:
        count = st.slider("Number of questions", 1, 20, 5)

        if st.button("Generate Quiz"):
            payload = {
                "notes": st.session_state.notes,
                "count": count
            }

            try:
                with st.spinner("Generating quiz..."):
                    response = requests.post(
                        f"{API_URL}/quiz/generate",
                        json=payload,
                        timeout=120
                    )

                response.raise_for_status()
                st.session_state.quiz = response.json()
                st.success("Quiz generated!")

            except requests.RequestException as e:
                st.error(f"API Error: {e}")

        if st.session_state.quiz:
            quiz = st.session_state.quiz
            st.subheader(quiz["topic"])

            with st.form("quiz_submission"):
                answers = []

                for i, question in enumerate(quiz["questions"]):
                    st.write(f"**Q{i+1}. {question['question']}**")

                    answer = st.radio(
                        "Choose your answer",
                        question["options"],
                        key=f"question_{i}",
                        index=None
                    )

                    answers.append(answer)

                submitted = st.form_submit_button("Submit Quiz")

                if submitted:
                    if any(answer is None for answer in answers):
                        st.warning("Please answer all questions.")
                    else:
                        st.session_state.quiz_answers = answers
                        st.success("Answers saved! Evaluation API integration is next.")

# Summary
elif page == "Summary":
    st.title("📖 Notes Summary")

    if not st.session_state.notes:
        st.warning("Please upload your PDF notes first.")

    elif st.button("Generate Summary"):
        try:
            with st.spinner("Generating summary..."):
                response = requests.post(
                    f"{API_URL}/summary/generate",
                    json={"notes": st.session_state.notes},
                    timeout=120
                )

            response.raise_for_status()
            summary = response.json()

            st.subheader(summary["topic"])
            st.write(summary["summary"])

            st.markdown("### Key Points")
            for point in summary["key_points"]:
                st.markdown(f"- {point}")

            st.markdown("### Keywords")
            st.write(", ".join(summary["keywords"]))

            st.caption(f"Difficulty: {summary['difficulty']}")

        except requests.RequestException as e:
            st.error(f"API Error: {e}")

# AI Agent
elif page == "AI Agent":
    st.title("🤖 AI Study Assistant Chat")

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask something about your notes...")

    if prompt:
        if not st.session_state.notes:
            st.warning("Please upload your notes first.")

        else:
            st.session_state.chat_history.append({
                "role": "user",
                "content": prompt
            })

            with st.chat_message("user"):
                st.write(prompt)

            payload = {
                "thread_id": st.session_state.thread_id,
                "message": prompt,
                "notes": st.session_state.notes
            }

            try:
                with st.spinner("AI is thinking..."):
                    response = requests.post(
                        f"{API_URL}/agent/chat",
                        json=payload,
                        timeout=120
                    )

                response.raise_for_status()
                answer = response.json()["response"]

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer
                })

                with st.chat_message("assistant"):
                    st.write(answer)

            except requests.RequestException as e:
                st.error(f"API Error: {e}")