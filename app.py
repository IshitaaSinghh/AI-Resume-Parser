import json
import pandas as pd
from ats_score import extract_skills, calculate_ats_score
from gemini_parser import parse_resume_with_gemini
from parser import extract_text
import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Resume Parser",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("AI Resume Parser")

st.sidebar.markdown("""
### Features

- 📄 Resume Parsing
- 🤖 Gemini AI
- 🎯 ATS Score
- 💼 Job Matching
- 📊 Candidate Ranking
- 📥 Export JSON & CSV
""")

# -----------------------------
# Main Title
# -----------------------------
st.title("📄 AI Resume Parser")

st.write(
    "Upload a resume and a job description to extract candidate details "
    "and calculate ATS compatibility."
)

st.divider()

# -----------------------------
# Upload Section
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    resume = st.file_uploader(
        "Choose Resume",
        type=["pdf", "docx"]
    )

with col2:
    job_description = st.file_uploader(
        "Upload Job Description",
        type=["txt"]
    )

st.divider()

# -----------------------------
# Parse Button
# -----------------------------
if st.button("🚀 Parse Resume"):

    if resume is None:
        st.warning("Please upload a resume.")
        st.stop()

    # -----------------------------
    # Extract Resume Text
    # -----------------------------
    resume_text = extract_text(resume)

    st.success("Resume Parsed Successfully!")

    # -----------------------------
    # Gemini Parsing
    # -----------------------------
    data = parse_resume_with_gemini(resume_text)

    st.subheader("📋 Parsed Resume Data")
    st.json(data)

    # -----------------------------
    # Load Skills
    # -----------------------------
    skills_df = pd.read_csv("data/skills.csv")
    skills_list = skills_df.iloc[:, 0].dropna().tolist()

    # Resume Skills
    resume_skills = extract_skills(
        resume_text,
        skills_list
    )

    # Job Description
    jd_text = ""

    if job_description is not None:
        jd_text = job_description.read().decode("utf-8")

    jd_skills = extract_skills(
        jd_text,
        skills_list
    )

    # -----------------------------
    # ATS Score
    # -----------------------------
    score, matched, missing = calculate_ats_score(
        resume_skills,
        jd_skills
    )

    st.divider()

    st.subheader("🎯 ATS Score")

    st.metric(
        "Match Percentage",
        f"{score}%"
    )

    st.progress(score / 100)

    # -----------------------------
    # Skills Analysis
    # -----------------------------
    st.subheader("📊 Skills Analysis")

    chart_data = pd.DataFrame({
        "Category": ["Matching Skills", "Missing Skills"],
        "Count": [len(matched), len(missing)]
    })

    st.bar_chart(chart_data.set_index("Category"))

    # -----------------------------
    # Recommendation
    # -----------------------------
    st.subheader("💼 Candidate Recommendation")

    if score >= 80:
        st.success("✅ Highly Recommended")
    elif score >= 60:
        st.warning("⚠️ Recommended")
    else:
        st.error("❌ Not Recommended")

    # -----------------------------
    # Skills Display
    # -----------------------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("✅ Matching Skills")

        if matched:
            st.success(", ".join(matched))
        else:
            st.info("No matching skills found.")

    with col2:
        st.subheader("❌ Missing Skills")

        if missing:
            st.warning(", ".join(missing))
        else:
            st.success("No missing skills!")

    # -----------------------------
    # Download Results
    # -----------------------------
    st.divider()

    st.subheader("📥 Download Results")

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📄 Download Parsed JSON",
            data=json.dumps(data, indent=4),
            file_name="parsed_resume.json",
            mime="application/json"
        )

    with col2:
        csv_data = pd.DataFrame({
            "Matching Skills": pd.Series(matched),
            "Missing Skills": pd.Series(missing)
        })

        st.download_button(
            label="📊 Download Skills CSV",
            data=csv_data.to_csv(index=False),
            file_name="skills_report.csv",
            mime="text/csv"
        )

# -----------------------------
# Footer
# -----------------------------
st.caption("Made with ❤️ using Streamlit + Gemini AI")