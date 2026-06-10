import streamlit as st
import pdfplumber

from skill_extractor import extract_skills, find_missing_skills
from ats_matcher import calculate_ats_score
from suggestion_engine import generate_suggestions
from ai_suggestions import get_ai_feedback
from report_generator import generate_report

# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.stMetric {
    background-color: #1E293B;
    padding: 15px;
    border-radius: 12px;
}

h1, h2, h3 {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------

st.title("🤖 AI Resume Analyzer")

st.markdown("""
Upload your resume, compare it with a job description,
and receive AI-powered career insights.
""")

st.divider()

# -----------------------------
# SIDEBAR
# -----------------------------

with st.sidebar:

    st.title("📌 Dashboard")

    st.info("""
    Features

    ✅ Resume Upload

    ✅ Skill Extraction

    ✅ ATS Score

    ✅ Missing Skills Detection

    ✅ AI Feedback

    ✅ Download Report
    """)

# -----------------------------
# JOB DESCRIPTION
# -----------------------------

st.subheader("📋 Job Description")

job_description = st.text_area(
    "Paste Job Description Here",
    height=200
)

# -----------------------------
# RESUME UPLOAD
# -----------------------------

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# -----------------------------
# PROCESS RESUME
# -----------------------------

if uploaded_file is not None:

    resume_text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                resume_text += text + "\n"

    st.success("✅ Resume Uploaded Successfully")

    # -----------------------------
    # RESUME CONTENT
    # -----------------------------

    with st.expander("📄 View Extracted Resume"):

        st.text_area(
            "Resume Content",
            resume_text,
            height=300
        )

    # -----------------------------
    # SKILLS
    # -----------------------------

    skills = extract_skills(resume_text)

    st.subheader("🛠 Extracted Skills")

    if skills:

        for skill in skills:
            st.success(skill)

    else:

        st.warning("No skills detected.")

    # -----------------------------
    # ATS SECTION
    # -----------------------------

    if job_description:

        score = calculate_ats_score(
            resume_text,
            job_description
        )

        missing_skills = find_missing_skills(
            resume_text,
            job_description
        )

        # -----------------------------
        # DASHBOARD METRICS
        # -----------------------------

        st.subheader("📊 Resume Dashboard")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "ATS Score",
                f"{score}%"
            )

        with col2:
            st.metric(
                "Skills Found",
                len(skills)
            )

        with col3:
            st.metric(
                "Missing Skills",
                len(missing_skills)
            )

        # -----------------------------
        # ATS SCORE
        # -----------------------------

        st.subheader("📈 ATS Match Score")

        st.progress(int(score))

        st.markdown(
            f"### 🎯 ATS Score: {score}%"
        )

        if score >= 80:

            st.success("🚀 Excellent Match")

        elif score >= 60:

            st.warning("👍 Good Match")

        else:

            st.error("📌 Needs Improvement")

        # -----------------------------
        # MISSING SKILLS
        # -----------------------------

        st.subheader("❌ Missing Skills")

        if missing_skills:

            for skill in missing_skills:
                st.error(skill)

        else:

            st.success(
                "No missing skills detected!"
            )

        # -----------------------------
        # SUGGESTIONS
        # -----------------------------

        suggestions = generate_suggestions(
            missing_skills
        )

        st.subheader(
            "💡 Resume Improvement Suggestions"
        )

        for suggestion in suggestions:
            st.info(suggestion)

        # -----------------------------
        # AI FEEDBACK
        # -----------------------------

        if st.button(
            "🤖 Generate AI Feedback"
        ):

            with st.spinner(
                "Analyzing Resume..."
            ):

                feedback = get_ai_feedback(
                    resume_text,
                    job_description
                )

            st.subheader(
                "🤖 AI Career Coach"
            )

            st.write(feedback)

            # -----------------------------
            # REPORT DOWNLOAD
            # -----------------------------

            report = generate_report(
                score,
                skills,
                missing_skills,
                feedback
            )

            st.download_button(
                label="📄 Download Analysis Report",
                data=report,
                file_name="resume_analysis_report.txt",
                mime="text/plain"
            )

    else:

        st.warning(
            "Please paste a Job Description first."
        )

# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.markdown(
    """
    <center>
    Made with ❤️ using Streamlit + Gemini AI
    </center>
    """,
    unsafe_allow_html=True
)
    