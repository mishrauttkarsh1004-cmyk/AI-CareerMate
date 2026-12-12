# AI CareerMate

**SVC BUILDATHON 2026 — Problem Statement 01: AI-Powered Education & Career Intelligence Platform**

AI CareerMate is a student-facing career intelligence prototype combining resume keyword analysis, explainable career matching, personalized learning roadmaps, interview practice, and a transparent student engagement indicator.

## Features
- Resume Analyzer: detects a curated set of skill keywords from pasted resume text and gives practical improvement suggestions.
- Career Matcher: compares user-selected skills against five starter career profiles and displays skill coverage plus gaps.
- Learning Roadmap: creates a role-specific sequence of learning milestones and allows a TXT export.
- Interview Prep: provides role-specific practice questions and answer guidance.
- Student Insights: calculates an explainable engagement heuristic from attendance, assignment completion and self-study hours. It is explicitly not a validated predictive model.

## Run locally
1. Install Python 3.10 or later.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` (optional; the current prototype does not require an API key).
5. Start: `streamlit run app.py`
6. Open the local URL printed by Streamlit (normally `http://localhost:8501`).

## Repository structure
```
AI-CareerMate/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── DOCUMENTATION.md
└── assets/
```

## Architecture
Streamlit UI → input validation → feature modules (keyword extraction, role-skill overlap, roadmap templates, interview question bank, engagement heuristic) → results and optional local download. The prototype is self-contained and does not send student data to an external service.

## AI/ML and data transparency
The current build uses explainable rules and curated role knowledge rather than claiming a trained predictive model. Career match is skill overlap: `matched required skills / total skills in role × 100`. The student engagement indicator is a demonstration heuristic, not a trained model. No personal dataset is collected or stored. A future validated ML version would require consented, anonymized, representative data, documented labels, bias checks, train/validation/test splits and independent evaluation.

## Security
Never commit `.env`, API keys, passwords, student records or private resume files. `.env.example` contains placeholders only. The current version requires no secret and does not persist pasted resume text.

## Limitations
- Resume analysis is keyword-based, not a commercial ATS score.
- Career recommendations depend on a small manually curated skill catalogue.
- Learning plans are template-based and should be reviewed by mentors.
- Interview answers are guidance, not a substitute for expert feedback.
- Student Insights is a heuristic, not a validated prediction of academic outcomes.

## Future enhancements
Gemini-powered conversational guidance with user consent; PDF/DOCX resume parsing; richer occupation and course catalogue; verified job/course APIs; mentor feedback; multilingual interface; privacy controls; and a properly validated student-support model.

## Author
Submitted by: **Uttkarsh Mishra**  
Team: Individual submission (add other members only with their consent and details).


## 📸 Application Screenshots

### 1. Homepage
![AI CareerMate Homepage](assets/screenshots/homepage.png)

### 2. Resume Analyzer
![Resume Analyzer](assets/screenshots/resume-analyzer.png)

### 3. Career Recommendations
![Career Recommendations](assets/screenshots/career-recommendations.png)

### 4. Personalized Learning Path
![Learning Path](assets/screenshots/learning-path.png)

### 5. Student Insights Dashboard
![Student Insights](assets/screenshots/student-insights.png)

### 6. AI Interview Preparation
![AI Interview Preparation](assets/screenshots/AI-Interview-Preparation-Assistant.png)
