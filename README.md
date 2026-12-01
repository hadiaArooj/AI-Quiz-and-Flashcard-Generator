# 📝 AI Quiz and Flashcard Generator

An AI-powered study tool built with **Streamlit** and **Google Gemini**. Students paste lesson notes, choose a difficulty, and get multiple-choice questions with explanations. The app checks answers, shows a score, and creates flashcards.

## Features
- Paste any lesson notes
- Choose difficulty (Easy, Medium, Hard) and number of questions (3 to 10)
- AI generates MCQs with 4 options each
- Answers are checked with an explanation for every question
- Score shown as marks and percentage
- Flashcards tab for quick revision
- Try the quiz again anytime

## Tech Stack
- Python
- Streamlit
- Google Gemini API (`google-genai`)

## How to Run
1. Clone the repository
   ```
   git clone https://github.com/<your-username>/ai-quiz-flashcard-generator.git
   cd ai-quiz-flashcard-generator
   ```
2. Install dependencies
   ```
   pip install -r requirements.txt
   ```
3. Run the app
   ```
   streamlit run app.py
   ```
4. Paste your Gemini API key (from [Google AI Studio](https://aistudio.google.com)) into the sidebar.

## How It Works
1. The user pastes notes and selects difficulty and question count.
2. Gemini returns the quiz as JSON (question, options, answer, explanation).
3. The user answers and submits; the app compares answers and calculates the score.
4. The same questions are shown as flashcards for revision.
