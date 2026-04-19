import streamlit as st
import pdfplumber
import google.generativeai as genai

# =========================
# CONFIG
# =========================
genai.configure(api_key="YOUR_API_KEY_HERE")

model = genai.GenerativeModel("gemini-3-flash-preview")

# =========================
# PAGE SETUP
# =========================
st.set_page_config(page_title="AI Interviewer", layout="centered")
st.title("🤖 AI Interviewer System (Gemini)")

# =========================
# FUNCTIONS
# =========================

def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
    return text


def generate_questions(resume_text):
    prompt = f"""
You are a professional AI interviewer.

Analyze this resume carefully and generate high-quality interview questions.

Resume:
{resume_text}

Rules:
- About itsself
- Questions must be relevant to the candidate's skills and experience
- Avoid generic or repetitive questions
- Keep them realistic and slightly detailed
- Maintain professional tone

Format:

=== Are you ready for "BASIC QUESTIONS" ===
1.
2.
3.

=== Are you ready for "TECHNICAL QUESTIONS" ===
1.
2.
3.

=== Are you ready for "BEHAVIORAL QUESTIONS" ===
1.
2.
3.

=== Are you ready for "SITUATIONAL QUESTIONS" ===
1.
2.
3.

=== Are you ready for "CULTURAL FIT" ===
1.
2.
3.

=== Are you ready for "LEADERSHIP & TEAMWORK" ===
1.
2.
3.

=== Are you ready for "CANDIDATE QUESTIONS" ===
1.
2.
3.
"""

    response = model.generate_content(prompt)
    return response.text


def evaluate_answer(question, answer):
    prompt = f"""
You are a professional interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate properly:

- Score (out of 10)
- Strengths
- Weaknesses
- How to improve
- Final short feedback (2 lines)

Be honest and constructive.
"""

    response = model.generate_content(prompt)
    return response.text


# =========================
# SESSION STATE
# =========================
if "questions" not in st.session_state:
    st.session_state.questions = []

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "current_q" not in st.session_state:
    st.session_state.current_q = 0


# =========================
# UI
# =========================

uploaded_file = st.file_uploader("📄 Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    st.success("Resume uploaded successfully!")

    st.session_state.resume_text = extract_text(uploaded_file)

    st.subheader("📄 Resume Preview")
    st.text_area("", st.session_state.resume_text[:1500], height=200)

    if st.button("🎯 Generate Interview Questions"):
        with st.spinner("Generating questions..."):
            output = generate_questions(st.session_state.resume_text)

            # Clean splitting
            st.session_state.questions = [
                q.strip() for q in output.split("\n") if q.strip()
            ]

            # Reset question index
            st.session_state.current_q = 0


# =========================
# INTERVIEW SECTION
# =========================

if st.session_state.questions:
    st.subheader("🧠 Interview Round")

    i = st.session_state.current_q
    q = st.session_state.questions[i]

    st.markdown(f"### Q{i+1}: {q}")

    answer = st.text_area("Your Answer", key=f"ans_{i}")

    # ===== Evaluate Button =====
    if st.button("✅ Evaluate Answer"):
        if answer.strip() == "":
            st.warning("Please write an answer first!")
        else:
            with st.spinner("Evaluating..."):
                result = evaluate_answer(q, answer)
            st.success(result)

    # ===== Next Question Button =====
    if st.button("➡️ Next Question"):
        if st.session_state.current_q < len(st.session_state.questions) - 1:
            st.session_state.current_q += 1
        else:
            st.success("🎉 Interview Completed!")


# =========================
# OPTIONAL: PROGRESS BAR
# =========================
if st.session_state.questions:
    progress = (st.session_state.current_q + 1) / len(st.session_state.questions)
    st.progress(progress)