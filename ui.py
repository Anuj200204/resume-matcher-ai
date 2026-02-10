import streamlit as st
import requests

st.set_page_config(page_title="AI Resume Screening", layout="centered")

st.title("📄 AI Resume Screening System")
st.write("Upload a resume and paste a job description to get a match score.")

resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

if st.button("Check Match"):
    if resume and job_desc:
        files = {"resume": resume}
        data = {"job_description": job_desc}

        response = requests.post(
            "http://127.0.0.1:8000/match",
            files=files,
            data=data
        )

        result = response.json()
        st.success(f"Match Score: {result['match_score']}%")
        st.info(result["status"])
    else:
        st.warning("Please upload a resume and enter a job description.")
