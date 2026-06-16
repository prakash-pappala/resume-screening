# AI Resume Screener

Paste a job description and a resume — get a match score and AI feedback instantly.

## Setup

pip install -r requirements.txt

Set your Groq API key:

set GROQ_API_KEY=your_key_here

Then run:

streamlit run app.py

## How it works

1. Resume and job description are embedded using sentence-transformers
2. Cosine similarity gives a match score (0-100%)
3. Groq Llama3 analyzes the match and gives feedback

## Stack

- Sentence Transformers
- Groq API (Llama3)
- Streamlit
