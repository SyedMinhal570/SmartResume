import streamlit as st
from utils.text_extractor import extract_text_from_pdf
from utils.matcher import compute_match

st.set_page_config(page_title="SmartResume", page_icon="📄", layout="centered")

st.title("📄 SmartResume — AI Resume Analyzer")
st.markdown("### Upload your resume (PDF) and paste the job description to see how well you match!")

# Sidebar with instructions
with st.sidebar:
    st.header("How it works")
    st.write("""
    1. Upload your resume (PDF).
    2. Paste the job description.
    3. Click **Analyze Match**.
    4. Get a match percentage and recommendations!
    """)
    st.markdown("---")
    st.caption("Built with ❤️ by [SyedMinhal570](https://github.com/SyedMinhal570)")

# Main area
col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])
    if uploaded_file is not None:
        with st.spinner("Extracting text..."):
            resume_text = extract_text_from_pdf(uploaded_file)
        st.success("Text extracted successfully!")
        with st.expander("Preview extracted text (first 1000 characters)"):
            st.text(resume_text[:1000])
    else:
        resume_text = None

with col2:
    job_description = st.text_area("Paste Job Description", height=300, placeholder="Paste the job description here...")

if st.button("🔍 Analyze Match"):
    if uploaded_file is None:
        st.warning("Please upload a resume.")
    elif not job_description.strip():
        st.warning("Please paste a job description.")
    else:
        with st.spinner("Computing match score..."):
            result = compute_match(resume_text, job_description)
        st.markdown("---")
        st.subheader("Results")
        # Display match percentage with a progress bar
        st.metric(label="Match Percentage", value=f"{result['match_percent']}%")
        st.progress(result['match_percent'] / 100)
        st.info(result['recommendation'])
        # Additional tips
        if result['match_percent'] < 70:
            st.write("**Suggestions to improve:**")
            st.write("- Add missing keywords from the job description (e.g., specific tools, languages, frameworks).")
            st.write("- Quantify your achievements with numbers.")
            st.write("- Use a clean, ATS-friendly format (no tables or images).")
        else:
            st.balloons()