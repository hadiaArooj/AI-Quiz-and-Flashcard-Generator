import json
import streamlit as st
from google import genai
MODEL = "gemini-3.5-flash-lite"
st.set_page_config(page_title="AI Quiz Generator", page_icon="📝")
st.title("📝 AI Quiz and Flashcard Generator")
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = st.sidebar.text_input("Gemini API Key", type="password")
if "quiz" not in st.session_state:
    st.session_state.quiz = []
    st.session_state.submitted = False
notes = st.text_area("Paste your lesson notes", height=200)
col1, col2 = st.columns(2)
difficulty = col1.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
count = col2.slider("Number of questions", 3, 10, 5)
if st.button("Generate Quiz"):
    if not api_key:
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not notes.strip():
        st.warning("Please paste some lesson notes first.")
    else:
        prompt = f"""Create {count} {difficulty.lower()} multiple-choice questions from the lesson notes below.
Reply with a JSON list only. Each item must have these keys:
"question": the question text
"options": a list of exactly 4 answer strings
"answer": the correct option, copied exactly from options
"explanation": one or two sentences explaining why the answer is correct
Lesson notes:
{notes}"""
        with st.spinner("Generating quiz..."):
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(model=MODEL, contents=prompt, config={"response_mime_type": "application/json"})
                st.session_state.quiz = json.loads(response.text)
                st.session_state.submitted = False
            except Exception as e:
                st.error(f"Error: {e}")
quiz = st.session_state.quiz
if quiz:
    quiz_tab, card_tab = st.tabs(["Quiz", "Flashcards"])
    with quiz_tab:
        answers = []
        for i, q in enumerate(quiz):
            st.markdown(f"**Q{i + 1}. {q['question']}**")
            answers.append(st.radio("Choose one", q["options"], index=None, key=f"q{i}", label_visibility="collapsed"))
            if st.session_state.submitted:
                if answers[i] == q["answer"]:
                    st.success(f"Correct! {q['explanation']}")
                else:
                    st.error(f"Wrong. Correct answer: {q['answer']}. {q['explanation']}")
        if not st.session_state.submitted:
            if st.button("Submit Answers"):
                st.session_state.submitted = True
                st.rerun()
        else:
            score = sum(1 for i, q in enumerate(quiz) if answers[i] == q["answer"])
            st.metric("Your Score", f"{score} / {len(quiz)}", f"{score * 100 // len(quiz)}%")
            if st.button("Try Again"):
                st.session_state.submitted = False
                for i in range(len(quiz)):
                    st.session_state.pop(f"q{i}", None)
                st.rerun()
    with card_tab:
        for i, q in enumerate(quiz):
            with st.expander(f"Card {i + 1}: {q['question']}"):
                st.write(f"**Answer:** {q['answer']}")
                st.caption(q["explanation"])
