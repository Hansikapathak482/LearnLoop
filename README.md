LearnLoop – Your Personal Learning Space

LearnLoop is a bilingual learning platform designed to help students in Classes 8–10 understand concepts, practice questions, and learn at their own pace.

Features

- Bilingual learning: Choose English or Hindi.
- Class and topic selection: Explore lessons across Classes 8, 9, and 10.
- Step-by-step explanations: Learn concepts one at a time with simple explanations and worked examples.
- Interactive quizzes: Attempt five-question quizzes and receive immediate feedback.
- Adaptive practice: Get additional predefined practice questions based on concepts answered incorrectly.
- Progress tracking: View your learning and quiz progress during the current session.

Topics Available

Class| Subject| Topic
8| Mathematics| Square and Cube Numbers
8| Science    | Journey Inside the Atom
9| Mathematics| Linear Equations in Two Variables
9| Science    | Motion
9| Mathematics| Algebraic Identities
10 | Mathematics| Quadratic Equations
10 | Science   | Electricity
10 | Science   | Life Processes

Technology Used:

- Python
- Streamlit

Run Locally

1. Clone the repository

git clone https://github.com/Hansikapathak482/LearnLoop.git
cd LearnLoop

2. Create a virtual environment

py -3.14 -m venv .venv

3. Install dependencies

.venv\Scripts\python.exe -m pip install streamlit

4. Run the application

.venv\Scripts\python.exe -m streamlit run app.py

The application will open in your browser.

Current Implementation Notes

- Lessons and quiz questions are curated and predefined.
- Adaptive practice selects additional questions from predefined question banks based on incorrect concepts.
- The current version does not use live AI API calls or generate questions dynamically.
- Progress is maintained during the current session and is not stored permanently.

Testing

The application has been manually tested across all eight available topics in both English and Hindi, including lesson navigation, quiz scoring, feedback, and adaptive practice.

Project Goal

To make learning more accessible, understandable, and interactive through simple explanations and focused practice.

---

LearnLoop – Learn. Practice. Grow.
