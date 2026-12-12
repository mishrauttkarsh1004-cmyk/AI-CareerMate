import os, re, json
from pathlib import Path
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title='AI CareerMate', page_icon='🎓', layout='wide')

CAREERS = {
    'Data Analyst': {'skills':['python','sql','excel','power bi','statistics','pandas','data visualization'], 'learn':['Excel & data cleaning','SQL: joins, grouping and subqueries','Python with Pandas and NumPy','Statistics and exploratory analysis','Power BI dashboard project','Portfolio and interview practice']},
    'Data Scientist': {'skills':['python','sql','statistics','machine learning','pandas','numpy','scikit-learn'], 'learn':['Python and scientific stack','Probability and statistics','Data cleaning and EDA','Supervised machine learning','Model evaluation and feature engineering','End-to-end portfolio project']},
    'AI/ML Engineer': {'skills':['python','machine learning','deep learning','tensorflow','pytorch','algorithms','git'], 'learn':['Python and software fundamentals','Linear algebra and probability','Machine learning foundations','Neural networks and deep learning','Model deployment and APIs','Build and document an AI project']},
    'Business Analyst': {'skills':['excel','sql','power bi','communication','requirements','process mapping','statistics'], 'learn':['Advanced Excel','Business metrics and KPIs','SQL for business data','Power BI reporting','Requirements and process mapping','Case studies and stakeholder communication']},
    'Frontend Developer': {'skills':['html','css','javascript','react','git','api','ui'], 'learn':['HTML semantic structure','CSS and responsive layouts','JavaScript fundamentals','React components and state','API integration and testing','Deploy a portfolio application']}
}

st.markdown("<style>.main{background:#f7f9fc}.hero{padding:1.3rem 1.5rem;border-radius:18px;background:linear-gradient(110deg,#102a43,#245b86);color:white}.hero h1{color:white;margin:0}.muted{color:#62748a}</style>", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🎓 AI CareerMate</h1><p>One place to understand your strengths, explore careers and plan your next step.</p></div>', unsafe_allow_html=True)
st.caption('SVC BUILDATHON 2026 · Problem Statement 01 · AI-Powered Education & Career Intelligence Platform')

with st.sidebar:
    st.title('CareerMate')
    page = st.radio('Workspace', ['Overview','Resume Analyzer','Career Matcher','Learning Roadmap','Interview Prep','Student Insights'])
    st.divider()
    st.caption('Demo mode works without an API key. Add GEMINI_API_KEY in .env to enable Gemini assistance.')

if page == 'Overview':
    st.subheader('Your career command centre')
    a,b,c = st.columns(3)
    a.metric('Career pathways','5','Curated role profiles')
    b.metric('Core modules','5','Connected workflows')
    c.metric('Learning plans','Personalized','Based on skill gaps')
    st.info('Start with your resume or enter your skills in Career Matcher. Your roadmap updates around the selected career.')
    st.markdown('### What you can do')
    cols=st.columns(3)
    for col,icon,title,desc in zip(cols,['📄','🧭','🗺️'],['Analyze a resume','Explore career fit','Build a learning plan'],['Extract skills and identify missing keywords.','Compare your skills with entry-level role requirements.','Turn skill gaps into an actionable sequence.']):
        with col:
            st.markdown(f'#### {icon} {title}')
            st.write(desc)
    st.markdown('### Suggested workflow')
    st.write('1. Paste resume text → 2. Review detected skills → 3. Select a target role → 4. Follow the roadmap → 5. Practice interview questions.')

elif page == 'Resume Analyzer':
    st.subheader('Resume Analyzer')
    st.write('Paste resume text to extract skills and receive a transparent, rule-based profile review. No file is uploaded to a third-party service.')
    resume = st.text_area('Resume text', height=240, placeholder='Paste your resume summary, skills, education and projects here...')
    if st.button('Analyze resume', type='primary'):
        if len(resume.strip()) < 30: st.warning('Please paste at least a few sentences of resume text.')
        else:
            terms=sorted({s for role in CAREERS.values() for s in role['skills']})
            found=[s for s in terms if re.search(r'\b'+re.escape(s)+r'\b',resume.lower())]
            st.success(f'Found {len(found)} relevant skills/keywords.')
            st.write('**Detected skills:**', ', '.join(found) if found else 'No predefined skills detected. Add specific tools and technologies.')
            st.write('**Suggestions:** quantify project outcomes, mention tools used, add links to projects, and tailor keywords to each job description.')
            st.caption('This is a guidance score, not an ATS guarantee or hiring decision.')

elif page == 'Career Matcher':
    st.subheader('Career Recommendation Engine')
    st.write('Choose skills you already have. Match scores are calculated using overlap with transparent role skill profiles.')
    all_skills=sorted({s for role in CAREERS.values() for s in role['skills']})
    selected=st.multiselect('Your skills',all_skills,default=['python','sql','excel','pandas'])
    if st.button('Find my career matches',type='primary'):
        scores=[]
        for name,info in CAREERS.items():
            matched=sorted(set(selected)&set(info['skills']))
            score=round(100*len(matched)/len(info['skills']))
            scores.append((name,score,matched,sorted(set(info['skills'])-set(selected))))
        scores.sort(key=lambda x:x[1],reverse=True)
        for name,score,matched,gaps in scores:
            with st.container(border=True):
                st.markdown(f'#### {name} · {score}% skill coverage')
                st.progress(score)
                st.write('**Matched:** '+(', '.join(matched) if matched else 'Build foundational skills'))
                st.write('**Skill gaps:** '+(', '.join(gaps) if gaps else 'No gaps in this starter profile'))
        st.caption('Scores indicate skill overlap only. They are not probabilities of getting a job.')

elif page == 'Learning Roadmap':
    st.subheader('Personalized Learning Path Generator')
    role=st.selectbox('Target career',list(CAREERS.keys()))
    existing=st.multiselect('Skills you already know',sorted({s for r in CAREERS.values() for s in r['skills']}),default=['python','sql'])
    weeks=st.slider('Planning horizon (weeks)',4,24,12)
    if st.button('Generate my roadmap',type='primary'):
        info=CAREERS[role]
        gaps=[x for x in info['skills'] if x not in existing]
        st.markdown(f'### {role}: {weeks}-week plan')
        tasks=info['learn']
        for i,task in enumerate(tasks,1):
            with st.expander(f'Week block {i}: {task}',expanded=(i==1)):
                st.write('**Goal:** '+task+'.')
                st.write('**Suggested output:** notes, a small practice exercise and one portfolio artifact.')
        st.write('**Priority skill gaps:** '+(', '.join(gaps) if gaps else 'Strengthen your portfolio with projects.'))
        st.download_button('Download roadmap (TXT)', '\n'.join(f'{i+1}. {x}' for i,x in enumerate(tasks)), file_name='career_roadmap.txt')

elif page == 'Interview Prep':
    st.subheader('AI Interview Preparation Assistant')
    role=st.selectbox('Interview role',list(CAREERS.keys()))
    bank={
      'Data Analyst':[('What is the difference between WHERE and HAVING?','WHERE filters rows before aggregation; HAVING filters grouped results after aggregation.'),('How would you handle missing values?','First inspect the amount and pattern of missingness, then decide whether to remove, impute or flag values based on context.'),('What is an INNER JOIN?','It returns rows with matching keys in both joined tables.')],
      'Data Scientist':[('What is overfitting?','A model learns training-specific noise and performs poorly on unseen data; use validation, regularization and simpler models.'),('Why split data?','To estimate how well a model generalizes to unseen examples.'),('Precision vs recall?','Precision measures correctness among positive predictions; recall measures how many actual positives were found.')],
      'AI/ML Engineer':[('What is a train/validation/test split?','Training fits parameters, validation supports model selection, and test estimates final generalization.'),('What is an embedding?','A learned numeric representation that places semantically similar items near each other.'),('Why monitor a deployed model?','Data drift, performance changes, latency and failures can degrade real-world behavior.')],
      'Business Analyst':[('What is a KPI?','A measurable indicator linked to a business objective.'),('How do you gather requirements?','Interview stakeholders, observe workflows, document needs and validate acceptance criteria.'),('What is a process bottleneck?','A step that limits overall process throughput.')],
      'Frontend Developer':[('What is the DOM?','The browser representation of an HTML document as a tree of objects.'),('What is React state?','Data managed by a component that can trigger re-rendering when updated.'),('Why use semantic HTML?','It improves accessibility, structure and browser/tool understanding.')]
    }
    questions=bank[role]
    idx=st.selectbox('Choose a practice question',range(len(questions)),format_func=lambda i:f'Question {i+1}')
    st.markdown(f'### {questions[idx][0]}')
    answer=st.text_area('Your answer',height=130)
    if st.button('Show guidance'):
        if not answer.strip(): st.warning('Write your answer first, then compare it with the guidance.')
        else:
            st.write('**Answer guidance:** '+questions[idx][1])
            st.write('**Self-review:** Did you define the concept, explain why it matters and give a practical example?')

elif page == 'Student Insights':
    st.subheader('Student Performance Insights')
    st.write('Enter academic indicators to receive a simple, explainable support signal. This is not a validated predictive model and must not be used for admissions or high-stakes decisions.')
    attendance=st.slider('Attendance (%)',0,100,75)
    assignment=st.slider('Assignments completed (%)',0,100,80)
    study=st.slider('Weekly self-study hours',0,50,8)
    score=0.4*attendance+0.4*assignment+min(study,20)*1.0
    band='Strong engagement' if score>=75 else ('Developing engagement' if score>=50 else 'Needs support')
    st.metric('Engagement indicator',f'{score:.0f}/100')
    st.progress(int(min(100,score)))
    st.info(f'{band}. Consider reviewing attendance, assignment completion and a consistent study routine.')
    st.caption('Transparent heuristic indicator for demonstration only; not a trained ML prediction.')

st.divider()
st.caption('AI CareerMate · Prototype for SVC BUILDATHON 2026 · Educational guidance only · Demo data is not stored.')
