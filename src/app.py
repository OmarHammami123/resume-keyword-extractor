import streamlit as st 
import io 
import PyPDF2
import pandas as pd
import altair as alt

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import from our modules
from extractor import load_skills_dictionary, extract_keywords, calculate_fit_score
from models.keyword_model import KeywordModel
from utils.text_processor import clean_text, expand_abbreviations_for_extraction
from utils.file_handler import extract_text

st.title("Resume Keyword Extractor")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Resume")
    st.caption("Upload your resume in PDF or TXT format. The app will extract skills using NLP.")
    resume_file=st.file_uploader("Upload your resume (PDF or text file)", type=["pdf", "txt"], help="Accepted formats: PDF, TXT")

with col2:
    st.subheader("Job Description")
    st.caption("Upload the job description in PDF or TXT format. The app will compare required skills to your resume.")
    job_file=st.file_uploader("Upload the job description (PDF or text file)", type=["pdf", "txt"], help="Accepted formats: PDF, TXT")
    
# Function to extract text from files (using our utility)
def extract_text_from_file(uploaded_file):
    """Extract text from uploaded files using our file_handler utility"""
    if uploaded_file is None:
        st.warning("No file uploaded. Please upload a PDF or text file.")
        logger.info("No file uploaded.")
        return ""
    try:
        # Save uploaded file for record-keeping
        save_path = "./uploads"
        from utils.file_handler import save_upload_file
        saved_file_path = save_upload_file(uploaded_file, save_path)
        logger.info(f"File saved to {saved_file_path}")
        text = extract_text(uploaded_file)
        if not text:
            st.error("No text could be extracted from the file. Please check the file format or content.")
            logger.warning("No text extracted from file.")
        else:
            logger.info("Text extracted from file.")
        return text
    except Exception as e:
        st.error(f"Error processing file: {e}")
        return ""
    


if resume_file or job_file:
    # Load all skills from dictionary
    skills = load_skills_dictionary()
    resume_skills = []
    job_skills = []
    
    # Add sidebar info
    with st.sidebar:
        st.subheader("About")
        st.info("This tool extracts skills from your resume and compares them to job descriptions to calculate a fit score.")
        st.caption("Upload files in PDF or TXT format. The app uses NLP to extract and compare skills.")
        st.subheader("Skills Dictionary")
        st.write(f"Total skills in database: {len(skills)}")
        st.caption("The skills dictionary is used for matching. You can customize it in skills_dictionary.json.")
    
    # Process resume
    logger.info("Processing resume file upload.")
    resume_text = extract_text_from_file(resume_file)
    if resume_text:
        # Extract skills using our keyword model
        resume_skills = extract_keywords(resume_text, skills)
        st.subheader("📄 Extracted Skills from Resume")
        if resume_skills:
            skills_per_col = len(resume_skills) // 3 + 1
            cols = st.columns(3)
            for i, skill in enumerate(sorted(resume_skills)):
                col_idx = i // skills_per_col
                cols[col_idx].markdown(f"- {skill}")
        else:
            st.warning("No skills found in resume. Try another file or check the content.")
    else:
        st.info("Please upload a resume file.")
    
    # Process job description
    logger.info("Processing job description file upload.")
    job_text = extract_text_from_file(job_file)
    if job_text:
        job_skills = extract_keywords(job_text, skills)
        st.subheader("💼 Skills Required for the Job")
        if job_skills:
            skills_per_col = len(job_skills) // 3 + 1
            cols = st.columns(3)
            for i, skill in enumerate(sorted(job_skills)):
                col_idx = i // skills_per_col
                cols[col_idx].markdown(f"- {skill}")
        else:
            st.warning("No skills found in job description. Try another file or check the content.")
    else:
        st.info("Please upload a job description file.")
    # Calculate fit score
    if resume_text and job_text and resume_skills and job_skills:
        score, matching_skills = calculate_fit_score(resume_skills, job_skills)
        st.subheader("Resume-Job Fit Analysis")
        if score >= 70:
            st.success(f"Match Score: {score}%")
        elif score >= 40:
            st.warning(f"Match Score: {score}%")
        else:
            st.error(f"Match Score: {score}%")
        missing_skills = [skill for skill in job_skills if skill not in resume_skills]
        chart_data = pd.DataFrame({
            'Category': ['Matching Skills', 'Missing Skills'],
            'Count': [len(matching_skills), len(missing_skills)]
        })
        chart = alt.Chart(chart_data).mark_bar().encode(
            x=alt.X('Category', axis=alt.Axis(title='')),
            y=alt.Y('Count', axis=alt.Axis(title='Number of Skills')),
            color=alt.Color('Category', scale=alt.Scale(domain=['Matching Skills', 'Missing Skills'], range=['#2ca02c', '#d62728']))
        ).properties(
            title='Matching vs. Missing Skills'
        )
        st.altair_chart(chart, use_container_width=True)
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Matching Skills")
            if matching_skills:
                for skill in matching_skills:
                    st.markdown(f"✅ {skill}")
            else:
                st.warning("No matching skills found.")
        with col2:
            st.subheader("Missing Skills")
            if missing_skills:
                for skill in missing_skills:
                    st.markdown(f"❌ {skill}")
            else:
                st.success("No missing skills! Great match!")