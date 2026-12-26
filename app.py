"""A transparent interest matcher. No personal details, external API or persistence."""
from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).parent

personality_images = {
    "Management & Business": BASE_DIR / "images" / "The Leader.png",
    "Data & AI": BASE_DIR / "images" / "The Analyst.png",
    "Design & Creativity": BASE_DIR / "images" / "The Creator.png",
    "Software & Technology": BASE_DIR / "images" / "THE BUILDER.png"
}

career_paths = {
    "Software & Technology": [
        "Software Engineer",
        "Backend Developer",
        "Frontend Developer",
        "Full Stack Developer",
        "Mobile App Developer",
        "DevOps Engineer",
        "Cloud Engineer",
        "Cybersecurity Engineer"
    ],

    "Data & AI": [
        "AI Engineer",
        "Machine Learning Engineer",
        "Data Scientist",
        "Data Analyst",
        "Business Intelligence Analyst",
        "Research Engineer",
        "Computer Vision Engineer",
        "NLP Engineer"
    ],

    "Design & Creativity": [
        "UI/UX Designer",
        "Graphic Designer",
        "Product Designer",
        "Motion Designer",
        "Brand Designer",
        "Content Creator",
        "Video Editor",
        "Creative Director"
    ],

    "Management & Business": [
        "Product Manager",
        "Project Manager",
        "Business Analyst",
        "Operations Manager",
        "Entrepreneur",
        "Startup Founder",
        "Marketing Manager",
        "Consultant"
    ]
}
advice = {
    "Software & Technology":
        "Keep building projects, practice coding daily, and maintain a strong GitHub portfolio. Learning DSA and web development will make you internship-ready.",

    "Data & AI":
        "Strengthen your Python, statistics, and machine learning skills. Work on data analysis projects and participate in Kaggle competitions.",

    "Design & Creativity":
        "Build a visually appealing portfolio, master design tools like Figma, and create case studies to showcase your creativity.",

    "Management & Business":
        "Develop leadership and communication skills, learn project management fundamentals, and work on entrepreneurial or business-oriented projects."
}

roadmaps={
"Software & Technology": [
        "Python",
        "Git & GitHub",
        "Data Structures",
        "Databases",
        "Web Development",
        "Projects"
    ],

    "Data & AI": [
        "Python",
        "NumPy",
        "Pandas",
        "Machine Learning",
        "Deep Learning",
        "Generative AI"
    ],

    "Design & Creativity": [
        "Figma",
        "UI Principles",
        "UX Research",
        "Wireframing",
        "Prototyping",
        "Portfolio Building"
    ],

    "Management & Business": [
        "Communication",
        "Project Planning",
        "Leadership",
        "Finance Basics",
        "Marketing",
        "Strategy"
    ]

}

QUESTIONS = ('Preferred activity', 'Favourite subject', 'What you enjoy',
             'Work environment', 'Weekend project')
OPTIONS = [
    ["Building apps and software","Analyzing data and finding patterns","Designing creative things","Managing people and projects"],
    ["Computer Science","Mathematics","Arts","Business Studies"],
    ["Solving problems","Working with data","Creating designs","Leading teams"],
    ["Technology","Data and Research","Creative Projects","Business and Management"],
    ["Build a project","Solve puzzles and analyze trends","Create content or designs","Launch a startup or organize a large event"],
]
# Each row follows this explicit track order. Every question carries one vote.
TRACKS = ('Software & Technology', 'Data & AI', 'Design & Creativity', 'Management & Business')
PROJECTS = dict(zip(TRACKS, (
    'Build a task API. Test duplicate submissions and document the error responses.',
    'Clean a CSV, compare two groups and explain one chart and one data limitation.',
    'Prototype a sign-up flow. Document one accessibility issue and the revised design.',
    'Plan a campus event. Compare two budgets and record a decision and its trade-off.',
)))


def rank(answers):
    if len(answers) != len(QUESTIONS):
        raise ValueError('Complete all five preferences.')
    reasons = {k: [] for k in TRACKS}
    for prompt, options, answer in zip(QUESTIONS, OPTIONS, answers):
        if answer not in options:
            raise ValueError('Choose an option for every preference.')
        reasons[TRACKS[options.index(answer)]].append(f'{prompt} · {answer}')
    highest = max(map(len, reasons.values()))
    return [k for k, votes in reasons.items() if len(votes) == highest], reasons


def gaps(track, known):
    return [skill for skill in roadmaps[track] if skill not in known]


def main():
    st.set_page_config(page_title='Career Compass', page_icon='🧭', layout='centered')
    st.caption('CAREER COMPASS   /   EXPLORE FOUR PATHS')
    st.title('Find a direction to try')
    st.write('Choose five preferences. See what influenced the result and pick a project to test the fit.')
    st.caption('No account or personal details needed. Interest votes cannot assess hiring readiness or predict earnings.')
    with st.form('interests', border=True):
        st.subheader('01  ·  Your preferences')
        answers = [st.selectbox(label, options, index=None, placeholder='Choose one')
                   for label, options in zip(QUESTIONS, OPTIONS)]
        submitted = st.form_submit_button('Compare paths', type='primary')
    if submitted:
        st.session_state.pop('comparison', None)
        try:
            st.session_state.comparison = rank(answers)
        except ValueError as error:
            st.error(str(error))
    if 'comparison' not in st.session_state:
        return
    winners, reasons = st.session_state.comparison
    st.subheader('02  ·  Your last submitted comparison')
    st.write('Leading paths tied' if len(winners) > 1 else 'Strongest interest match')
    st.info(' · '.join(winners))
    st.caption('Each answer adds one vote to a single track. Related fields can overlap. Compare alternatives below.')
    for track, votes in reasons.items():
        st.progress(len(votes) / 5, text=f'{track} · {len(votes)} of 5')
        for vote in votes:
            st.caption(vote)
    st.subheader('03  ·  Build a small piece of evidence')
    selected = st.selectbox('Explore a path', winners + [t for t in TRACKS if t not in winners],
                            index=None if len(winners) > 1 else 0)
    if not selected:
        return
    with st.container(border=True):
        st.write('**Roles to research**')
        st.write(' · '.join(career_paths[selected]))
        known = st.multiselect('Skills you have already practised', roadmaps[selected], key=selected)
        missing = gaps(selected, known)
        if missing:
            st.write('**Next practice topics**')
            for i, skill in enumerate(missing[:3], 1):
                st.write(f'{i}. {skill}')
        else:
            st.write('Apply your self-reported skills in a new context.')
        st.success(PROJECTS[selected])
        with st.expander('Explore further'):
            st.write(advice[selected])
            image = personality_images[selected]
            if image.is_file():
                st.image(str(image), width=220)
    st.caption('Career Compass · Avika Nigam · Rule-based exploration only')


if __name__ == '__main__':
    main()
