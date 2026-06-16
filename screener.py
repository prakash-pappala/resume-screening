import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer, util
from groq import Groq

load_dotenv()

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))


def similarity_score(resume_text, job_text):
    emb1 = model.encode(resume_text, convert_to_tensor=True)
    emb2 = model.encode(job_text, convert_to_tensor=True)
    score = util.cos_sim(emb1, emb2).item()
    return round(score * 100, 2)


def analyze(resume_text, job_text):
    prompt = f"""You are a resume screening assistant.

Job Description:
{job_text}

Resume:
{resume_text}

Give a short analysis (3-4 sentences) covering:
1. How well the resume matches the job
2. Key matching skills
3. What's missing

Be direct and concise."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip()
