%%writefile app.py
import streamlit as st

st.title("AI Recruitment Agent")

job_desc = st.text_area("Enter Job Description")

uploaded_file = st.file_uploader("Upload Resume")

if uploaded_file:
    st.success("Resume Uploaded!")