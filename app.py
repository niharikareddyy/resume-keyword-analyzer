
import streamlit as st
import re

st.set_page_config(
    page_title="SkillMatch",
    page_icon="🎯",
    layout="wide"
)

# ---------------------------------
# 1. Skill dictionary
# ---------------------------------

SKILLS = [
    "C#", ".NET", ".NET Core", "ASP.NET",
    "Java", "Spring Boot", "Python",
    "React", "Angular", "JavaScript",
    "TypeScript", "HTML", "CSS",
    "SQL", "Oracle", "PostgreSQL",
    "MongoDB", "Docker", "Kubernetes",
    "Azure", "AWS", "Git", "Jenkins",
    "REST API", "Microservices",
    "Selenium", "Agile"
]


def extract_skills(text):
    found_skills = set()

    for skill in SKILLS:
        pattern = (
            r"(?<!\w)" +
            re.escape(skill) +
            r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.add(skill)

    return found_skills


# ---------------------------------
# 2. Custom CSS styling
# ---------------------------------

st.markdown("""
<style>

    .hero {
        background: linear-gradient(
            135deg, #1E293B, #312E81
        );
        padding: 32px;
        border-radius: 18px;
        margin-bottom: 24px;
        border: 1px solid #475569;
    }

    .hero h1 {
        font-size: 38px;
        color: white;
        margin: 0;
    }

    .hero p {
        color: #CBD5E1;
        font-size: 16px;
    }

    .brand {
        color: #A5B4FC;
        font-size: 13px;
        letter-spacing: 3px;
        font-weight: bold;
    }

    .skill-tag {
        display: inline-block;
        padding: 8px 14px;
        margin: 5px;
        border-radius: 20px;
        font-size: 14px;
    }

    .matched {
        background: #064E3B;
        color: #A7F3D0;
    }

    .missing {
        background: #78350F;
        color: #FDE68A;
    }

    .footer {
        text-align: center;
        color: #94A3B8;
        font-size: 13px;
        padding: 24px;
    }

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# 3. Application header
# ---------------------------------

st.markdown("""
<div class="hero">
    <div class="brand">SKILLMATCH</div>
    <h1>Find your next career match.</h1>
    <p>Discover how your skills align
       with your next opportunity.</p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# 4. Initialize session state
# ---------------------------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None


def clear_analysis():
    st.session_state.analysis = None

st.caption(
    "Privacy notice: Text is processed on the hosting server. "
    "Please use anonymized resumes and avoid sensitive information."
)

# ---------------------------------
# 5. Input section
# ---------------------------------

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📄 Your Resume")

        resume = st.text_area(
            "Resume content",
            placeholder="Paste your resume here...",
            height=300,
            key="resume_input",
            on_change=clear_analysis
        )

    with col2:
        st.subheader("💼 Job Description")

        job_description = st.text_area(
            "Target opportunity",
            placeholder="Paste the job description...",
            height=300,
            key="jd_input",
            on_change=clear_analysis
        )

    analyze = st.button(
        "Analyze My Resume",
        type="primary",
        use_container_width=True
    )



# ---------------------------------
# 6. Analyze resume
# ---------------------------------

if analyze:

    st.session_state.analysis = None

    if not resume.strip() or not job_description.strip():
        st.warning("Please enter both input fields.")

    else:
        resume_skills = extract_skills(resume)
        jd_skills = extract_skills(job_description)

        if not jd_skills:
            st.warning(
                "No supported technical skills found "
                "in the job description."
            )

        else:
            matching = resume_skills & jd_skills
            missing = jd_skills - resume_skills

            score = len(matching) / len(jd_skills) * 100

            st.session_state.analysis = {
                "score": score,
                "matching": sorted(matching),
                "missing": sorted(missing),
                "required": len(jd_skills)
            }


# ---------------------------------
# 7. Display analysis results
# ---------------------------------

if st.session_state.analysis is not None:

    result = st.session_state.analysis

    score = result["score"]
    matching = result["matching"]
    missing = result["missing"]

    st.divider()
    st.header("Your Match Report")

    # Circular score indicator

    with st.container(border=True):

        left, right = st.columns([1, 2])
        with left:
            circle_html = (
                f'<div style="width:150px;height:150px;'
                f'border-radius:50%;'
                f'background:conic-gradient('
                f'#8B80FF {score}%, #334155 {score}%);'
                f'display:grid;place-items:center;'
                f'margin:15px auto;">'

                '<div style="width:125px;height:125px;'
                'border-radius:50%;background:#172136;'
                'display:grid;place-content:center;'
                'text-align:center;">'

                f'<span style="font-size:30px;'
                f'font-weight:bold;color:white;">'
                f'{score:.1f}%</span>'

                '<span style="font-size:12px;'
                'color:#94A3B8;">MATCH</span>'

                '</div></div>'
            )

            st.markdown(
                circle_html,
                unsafe_allow_html=True
            )

        with right:
            st.subheader("Keyword Alignment")

            st.write(
                f"Your resume contains {len(matching)} "
                f"of the {result['required']} recognized "
                "skills in the job description."
            )

            st.progress(score / 100)

    # Metrics

    m1, m2, m3 = st.columns(3)

    m1.metric("Required Skills", result["required"])
    m2.metric("Matched Skills", len(matching))
    m3.metric("Missing Keywords", len(missing))

    # Skill cards

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("✅ Matching Skills")

            if matching:
                tags = "".join(
                    f'<span class="skill-tag matched">'
                    f'{skill}</span>'
                    for skill in matching
                )

                st.markdown(
                    tags,
                    unsafe_allow_html=True
                )

            else:
                st.info("No matching skills found.")

    with col2:
        with st.container(border=True):
            st.subheader("🎯 Missing Keywords")

            if missing:
                tags = "".join(
                    f'<span class="skill-tag missing">'
                    f'{skill}</span>'
                    for skill in missing
                )

                st.markdown(
                    tags,
                    unsafe_allow_html=True
                )

            else:
                st.success("All recognized skills matched!")

            st.caption(
                "Only add skills you genuinely possess."
            )

    # ---------------------------------
    # 8. Downloadable report
    # ---------------------------------

    report = (
        "SkillMatch Analysis Report\n\n"
        f"Keyword Match: {score:.1f}%\n"
        f"Required Skills: {result['required']}\n"
        f"Matched Skills: {len(matching)}\n"
        f"Missing Skills: {len(missing)}\n\n"
        "Matching Skills:\n"
        + ", ".join(matching)
        + "\n\nMissing Keywords:\n"
        + ", ".join(missing)
        + "\n\nThis is not an official ATS score."
    )

    st.download_button(
        "📥 Download Analysis Report",
        data=report,
        file_name="skillmatch_report.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.caption(
        "This is a keyword comparison, "
        "not an official ATS score."
    )

elif not analyze:
    st.info(
        "Enter your resume and job description "
        "to begin your analysis."
    )


# ---------------------------------
# 9. Footer
# ---------------------------------

st.markdown("""
<div class="footer">
    SkillMatch | Built with Python & Streamlit
    <br>
    Keyword-based resume analysis
</div>
""", unsafe_allow_html=True)
