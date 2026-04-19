# AI Interviewer System

An AI-powered mock interview tool built with Streamlit and Google Gemini.
Upload your resume (PDF) and get personalized interview questions across 7 categories — then receive instant feedback on your answers.

## Features
- PDF resume parsing
- Auto-generated questions: Basic, Technical, Behavioral, Situational, Cultural Fit, Leadership & Teamwork, Candidate Questions
- Per-answer AI evaluation with score, strengths, weaknesses, and improvement tips
- Progress tracking across questions

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/your-username/ai-interviewer.git
   cd ai-interviewer
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Add your Gemini API key in a `.env` file:
   ```
   GEMINI_API_KEY=your_key_here
   ```

4. Run the app
   ```bash
   streamlit run app.py
   ```

## Project Structure
```
ai-interviewer/
├── app.py               # Main Streamlit app
├── requirements.txt     # Python dependencies
├── .gitignore           # Files excluded from Git
└── README.md            # This file
```

## Warning
Never commit your API key to GitHub. Always use environment variables.
