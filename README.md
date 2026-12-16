# 🎯 SkillMatch — Resume Keyword Analyzer


[![Live Demo](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://resumeskillsmatcher.streamlit.app/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)


A modern, interactive web application that helps job
seekers compare their resumes against job descriptions
and identify technical keyword gaps.

## Features

- Case-insensitive technical keyword extraction
- Resume and job description comparison
- Keyword match percentage calculation
- Interactive circular score visualization
- Matching and missing skill tags
- Custom dark theme and gradient styling
- Downloadable analysis reports
- Session State management
- Automatic invalidation of outdated results
- Input validation and duplicate keyword handling

## Technology Stack

- Python
- Streamlit
- Regular Expressions (Regex)
- HTML and CSS
- Python Sets
- Git and GitHub

## Installation

Clone the repository:

    git clone https://github.com/niharikareddyy/resume-keyword-analyzer.git

Navigate to the project directory:

    cd resume-keyword-analyzer

Create a virtual environment:

    python -m venv .venv

Activate the environment on Windows:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Run the application:

    python -m streamlit run app.py

## How It Works

1. Paste your resume and target job description.
2. Click Analyze My Resume.
3. Extract supported technical skills using regex.
4. Compare unique skills using Python set operations.
5. Calculate and visualize keyword alignment.
6. Download the analysis report.


## Testing and Quality Assurance

| Test Category | Passed | Total |
|---|---:|---:|
| Functional Testing | 9 | 9 |
| Regression Testing | 6 | 6 |
| Cloud Deployment Testing | 9 | 9 |
| Total | 24 | 24 |

All 24 manual test checks passed successfully.

Testing covered input validation, keyword extraction,
duplicate handling, score calculations, UI rendering,
session state, report downloads and cloud deployment.


## Privacy

The application does not require external AI APIs
or permanent database storage. When hosted online,
resume text is processed on the hosting server.
Users are encouraged to use anonymized resumes.

## Limitations

- Recognizes only predefined technical keywords.
- Does not evaluate experience or skill proficiency.
- Does not perform semantic analysis.
- The percentage is not an official ATS score.

## Future Enhancements

- PDF and DOCX resume uploads
- Custom skill dictionaries
- Skill synonym recognition
- AI-powered resume recommendations


## Application Preview

### Home Page
![SkillMatch Home](screenshot/home.png)

### Resume and Job Description Analysis
![Resume Analysis](screenshot/analysis_screen_firsthalf.png)

### Keyword Match and Skill Gap Results
![Skill Gap Analysis](screenshot/analysis_screen_secondhalf.png)

### Complete Application View
![Full Application](screenshot/analysisfullscreen.png)



## Try It Yourself

Open the live application:
https://resumeskillsmatcher.streamlit.app/

Sample Resume:
Software Engineer experienced in Java, Spring Boot,
React and SQL.

Sample Job Description:
Seeking a developer with Java, Spring Boot, React,
SQL, Docker and AWS experience.

Expected Results:
- Keyword Match: 66.7%
- Required Skills: 6
- Matching Skills: 4
- Missing Skills: Docker and AWS



## Author

Niharika Reddy Bommireddy
