import streamlit as st
from scraper import scrape_job_description
from resume_parser import read_resume_from_file_object
from llm_client import generate_suggestions
import os

# Set page config
st.set_page_config(page_title="Job Application Assistant", page_icon="🚀")

st.title("🚀 Job Application Assistant")
st.markdown("Paste a job description and upload your resume to get tailored suggestions.")

# --- Section 1: Job Description ---
st.header("1. Job Description")
job_url = st.text_input("Paste Job URL (e.g. https://www.python.org/jobs/...)")

# Initialize session state for JD if not exists
if "job_description" not in st.session_state:
    st.session_state.job_description = ""

if st.button("Scrape Job Description"):
    if job_url:
        with st.spinner("Scraping..."):
            scraped_text = scrape_job_description(job_url)
            st.session_state.job_description = scraped_text
            st.success("Scraping complete!")
    else:
        st.warning("Please enter a URL first.")

# Text area for JD (user can edit or paste manually)
job_description = st.text_area("Job Description Text", value=st.session_state.job_description, height=300)


# --- Section 2: Resume ---
st.header("2. Your Resume")
uploaded_file = st.file_uploader("Upload your resume (PDF, DOCX, TXT)", type=["txt", "pdf", "docx"])

resume_text = ""
if uploaded_file is not None:
    resume_text = read_resume_from_file_object(uploaded_file)
    st.success("Resume uploaded successfully!")
    with st.expander("Show Resume Content"):
        st.text(resume_text[:500] + "...")


# --- Section 3: Analysis ---
st.header("3. AI Suggestions")

if st.button("Generate Suggestions"):
    if not job_description:
        st.error("Please provide a Job Description (scrape or paste).")
    elif not resume_text:
        st.error("Please upload a resume.")
    else:
        with st.spinner("Analyzing..."):
            # Check for API key
            if not os.getenv("OPENAI_API_KEY"):
                st.warning("⚠️ OPENAI_API_KEY not found in environment. Using mock response.")
            
            suggestions = generate_suggestions(job_description, resume_text)
            st.markdown("### Results")
            st.markdown(suggestions)
