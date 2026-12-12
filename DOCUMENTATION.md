# AI CareerMate — Project Documentation

**Event:** SVC BUILDATHON 2026  
**Selected challenge:** Problem Statement 01 — AI-Powered Education & Career Intelligence Platform  
**Project title:** AI CareerMate — AI-Powered Education, Career Guidance & Intelligence Platform  
**Author:** Uttkarsh Mishra  
**Submission type:** Individual prototype

## 1. Project Overview
AI CareerMate is a student-focused web application that brings resume keyword review, career-skill matching, personalized learning milestones, interview practice and student engagement insights into one interface. It aims to help learners move from uncertainty to a practical next-step plan.

## 2. Problem Statement
Students often struggle to connect their current skills, academic progress and resumes with realistic career paths. Career information, learning resources and interview preparation are fragmented. This makes it difficult to identify skill gaps and decide what to learn next.

## 3. Proposed Solution
The platform provides five connected modules: (1) Resume Analyzer, (2) Career Recommendation Engine, (3) Personalized Learning Path Generator, (4) Interview Preparation Assistant, and (5) Student Performance/Engagement Insights. Results are explainable and the prototype avoids making hiring or admissions decisions.

## 4. System Architecture
The application follows a lightweight modular architecture:
- Presentation layer: Streamlit pages, forms, controls and results.
- Input layer: resume text, selected skills, target role and student-entered indicators.
- Logic layer: keyword matching, role-skill overlap, roadmap templates, interview question bank and engagement heuristic.
- Output layer: match explanations, skill gaps, learning milestones, answer guidance and downloadable roadmap.
- Configuration/security: environment variables template; no secrets committed; no external storage of submitted resume text.

## 5. Technologies and Tools Used
Python 3.10+, Streamlit, Pandas, python-dotenv, regular expressions, Git and GitHub. The prototype is designed to run locally with a small dependency footprint.

## 6. Implementation Methodology
1. Identify common student career-planning needs.
2. Define a curated set of entry-level role skill profiles.
3. Build a Streamlit navigation shell.
4. Implement keyword extraction and transparent skill-overlap calculations.
5. Add role-based roadmap and interview guidance.
6. Add a clearly labelled engagement heuristic.
7. Document setup, limitations, privacy and future improvements.
8. Run the application locally and capture genuine application screenshots before final submission.

## 7. AI/ML Model Details
The current submission is an explainable AI-assisted prototype, not a trained ML model. Career match score = (number of selected skills matching the role profile ÷ total skills in that role profile) × 100. Resume analysis uses case-insensitive keyword detection. Student Insights uses a transparent weighted heuristic: 40% attendance + 40% assignment completion + capped study-hours contribution. It is not validated and must not be described as a prediction of grades or employability. This honest scope avoids unsupported model claims. A future trained model would require a consented dataset, documented target labels, baseline comparisons, stratified evaluation where appropriate, precision/recall or MAE as relevant, calibration and fairness analysis.

## 8. Dataset Information
No external or personal dataset is used in the current prototype. Career skill profiles and interview question examples are manually curated starter content embedded in the source. The Student Insights module uses only values entered during the session. No resume or student input is persisted. Future dataset collection must be consent-based, anonymized and governed by a clear retention policy.

## 9. API Integrations
No external API is required for the current build. This ensures the application can be demonstrated without API credentials and prevents student information from being transmitted to a third party. Gemini integration is a future enhancement and is not claimed as active in this version. `.env.example` is included for safe future configuration.

## 10. Screenshots of the Application
Insert up to eight genuine screenshots after running `streamlit run app.py`: (a) Overview dashboard, (b) Resume Analyzer with sample text, (c) Career Matcher results, (d) Learning Roadmap, (e) Interview Prep, and (f) Student Insights. Do not submit mockups as screenshots of a running application.

## 11. Challenges Faced
- Combining multiple student workflows into a simple interface.
- Keeping recommendations explainable rather than presenting opaque scores.
- Avoiding unsupported claims about trained AI models or guaranteed ATS performance.
- Designing a usable offline-capable demo that does not require paid API access.
- Protecting resume and student data by avoiding persistence in the prototype.

## 12. Future Enhancements
- Optional Gemini-based conversational career assistant with explicit user consent.
- PDF/DOCX resume parsing and job-description comparison.
- Larger, regularly reviewed skill and occupation taxonomy.
- Course recommendations linked to verified learning providers.
- Mentor review, multilingual support and accessibility improvements.
- Consent-based, independently validated student-support model with bias and privacy audits.

## Conclusion
AI CareerMate demonstrates a practical, explainable starting point for education and career intelligence. It helps students understand skill coverage, see gaps and organize next steps while clearly communicating the limits of its prototype scoring methods.
