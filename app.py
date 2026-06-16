import streamlit as st
from screener import similarity_score, analyze

st.set_page_config(page_title="Resume Screener", page_icon="📄")
st.title("📄 AI Resume Screener")
st.markdown("Paste a job description and a resume to see how well they match.")

col1, col2 = st.columns(2)

with col1:
    job = st.text_area("Job Description", height=300, placeholder="Paste job description here...")

with col2:
    resume = st.text_area("Resume", height=300, placeholder="Paste resume text here...")

if st.button("Screen Resume", use_container_width=True):
    if not job or not resume:
        st.warning("Please fill in both fields.")
    else:
        with st.spinner("Analyzing..."):
            score = similarity_score(resume, job)
            feedback = analyze(resume, job)

        st.markdown("---")

        col1, col2, col3 = st.columns(3)
        with col2:
            if score >= 70:
                st.success(f"Match Score: {score}%")
            elif score >= 50:
                st.warning(f"Match Score: {score}%")
            else:
                st.error(f"Match Score: {score}%")

        st.markdown("### AI Feedback")
        st.write(feedback)
