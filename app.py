import streamlit as st

st.markdown("""
<style>

/* ===== MAIN BACKGROUND ===== */
.stApp {
    background: linear-gradient(
        135deg,
        #FFF8DC 0%,      /* Soft Butter Yellow */
        #FFE4EC 30%,     /* Blush Pink */
        #F3E8FF 65%,     /* Lavender */
        #E9D5FF 100%     /* Soft Purple */
    );
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #F8D7E8,
        #E9D5FF
    );
}

/* ===== TEXT ===== */
p, label, span, div {
    color: #2D1B4E !important;
    font-weight: 500;
}

h1, h2, h3 {
    color: #4C1D95 !important;
}

/* ===== BUTTONS ===== */
.stButton > button {
    background: linear-gradient(
        90deg,
        #EC4899,
        #A855F7
    );
    color: white;
    border: none;
    border-radius: 14px;
    font-weight: bold;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #DB2777,
        #9333EA
    );
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="
text-align:center;
font-size:56px;
font-weight:800;
font-family:Georgia, 'Times New Roman', serif;
color:#3B2F63;
margin-bottom:0;
letter-spacing:1px;
">
Career C🧭mpass
</h1>

<p style="
text-align:center;
font-size:20px;
color:#5A5566;
margin-top:8px;
">
Discover yourself. Find your direction. Build your future.
</p>
""", unsafe_allow_html=True)
st.subheader("Discover your ideal career path through self-discovery ✨")

st.markdown("## 👋 Hey there!")
st.write("Let's get to know you before we begin your journey.")

left, right = st.columns(2)

with left:
    name = st.text_input(
        "👤 Your Name",
        placeholder="Enter your name"
    )

with right:
    age = st.selectbox(
        "🎂 Your Age",
        ["Select"] + list(range(13, 41))
    )
begin = st.button("🚀 Let's Begin")

if begin:
    st.success("Now please complete the assignment to get your recommendation 🌸")
if name:
    st.success(
        f"Welcome, {name}! 🌸 You're just a few questions away from discovering career paths that may suit you."
    )

st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.info("""
🪞 **Know Yourself**

Reflect on your personality, strengths, and learning style.
""")

with col2:
    st.info("""
🧭 **Find Your North**

Explore interests that point toward suitable career directions.
""")

with col3:
    st.info("""
🚀 **Get Personalized Insights**

Receive career suggestions, roadmaps, and practical guidance.
""")

st.markdown("""
### Discover Your Ideal Career Path ✨

Answer 5 simple questions and get:
- 🚀 Your personality type
- 💼 Career recommendations
- 📚 A learning roadmap
- 📈 Internship guidance
""")
st.markdown("---")

st.markdown(
    "> *'The best career isn't chosen by chance. It's discovered through curiosity, learning, and action.'* 🌟"
)
st.write("\n⚠️ Note:")
st.write("This recommendation is based on your responses and is intended for educational purposes only.")

st.sidebar.title("🧭 Career Assessment")

st.sidebar.markdown("""
Answer the questions below honestly.

⏱️ Takes less than 2 minutes.
""")
from pathlib import Path

BASE_DIR = Path(__file__).parent

personality_images = {
    "Management & Business": BASE_DIR / "images" / "The Leader.png",
    "Data & AI": BASE_DIR / "images" / "The Analyst.png",
    "Design & Creativity": BASE_DIR / "images" / "The Creator.png",
    "Software & Technology": BASE_DIR / "images" / "THE BUILDER.png"
}

def get_user_info():
    with st.sidebar.expander("🌱 Know Yourself", expanded=True):

        statement = st.radio(
            "1️⃣ Which statement describes you best?",
            [
                "🔽 Select an option",
                "I enjoy solving difficult problems.",
                "I enjoy expressing creativity and ideas.",
                "I like organizing and leading people.",
                "I love exploring how things work."
            ],
            key="statement"
        )

        learning = st.radio(
            "2️⃣ When learning something new, you usually...",
            [
                "🔽 Select an option",
                "Experiment and build immediately.",
                "Read and research first.",
                "Watch someone else do it.",
                "Discuss it with others."
            ],
            key="learning"
        )

        friends = st.radio(
            "3️⃣ Friends usually come to you for...",
            [
                "Fixing technical issues.",
                "Creative suggestions.",
                "Planning or leadership.",
                "Advice and logical thinking."
            ],
            key="friends"
        )

        achievement = st.radio(
            "4️⃣ Which achievement would make you happiest?",
            [
                "🔽 Select an option",
                "Building an app used by thousands.",
                "Creating a design everyone admires.",
                "Launching a successful startup.",
                "Discovering insights from complex data."
            ],
            key="achievement"
        )

        money = st.radio(
            "5️⃣ If money wasn't a concern, you'd spend your day...",
            [
                "🔽 Select an option",
                "Coding or building projects.",
                "Drawing, editing, or designing.",
                "Reading and learning new concepts.",
                "Leading a team or creating a business."
            ],
            key="money"
        )

        quality = st.radio(
            "6️⃣ Which quality describes you most?",
            [
                "🔽 Select an option",
                "Curious",
                "Analytical",
                "Creative",
                "Responsible"
            ],
            key="quality"
        )

        challenge = st.radio(
            "7️⃣ How do you usually approach challenges?",
            [
                "🔽 Select an option",
                "Break them into smaller problems.",
                "Think outside the box.",
                "Ask others and collaborate.",
                "Make a detailed plan."
            ],
            key="challenge"
        )

        motivation = st.radio(
            "8️⃣ Which motivates you the most?",
            [
                "🔽 Select an option",
                "Creating something useful.",
                "Helping people.",
                "Learning continuously.",
                "Making an impact through leadership."
            ],
            key="motivation"
        )
    with st.sidebar.expander("🧭 Find Your North", expanded=True):

        activity = st.radio(
            "1️⃣ Which activity sounds most exciting?",
            [
                "⚪ Select an option",
                "Building apps and software",
                "Analyzing data and finding patterns",
                "Designing creative things",
                "Managing people and projects",
            ],
            key="activity",
        )

        subject = st.radio(
            "2️⃣ Which subject do you enjoy the most?",
            [
                "⚪ Select an option",
                "Computer Science",
                "Mathematics",
                "Arts",
                "Business Studies",
            ],
            key="subject",
        )

        enjoy = st.radio(
            "3️⃣ What do you enjoy the most?",
            [
                "⚪ Select an option",
                "Solving problems",
                "Working with data",
                "Creating designs",
                "Leading teams",
            ],
            key="enjoy",
        )

        environment = st.radio(
            "4️⃣ What type of work environment do you prefer?",
            [
                "⚪ Select an option",
                "Technology",
                "Data and Research",
                "Creative Projects",
                "Business and Management",
            ],
            key="environment",
        )

        interest = st.radio(
            "5️⃣ If given a free weekend, what would you choose?",
            [
                "⚪ Select an option",
                "Build a project",
                "Solve puzzles and analyze trends",
                "Create content or designs",
                "Launch a startup or organize a large event",
            ],
            key="interest",
        )
    st.sidebar.markdown("""
    <div style="
    background: linear-gradient(135deg,#fff5f8,#f9eefc);
    padding:20px;
    border-radius:18px;
    margin-top:20px;
    border:1px solid #f1d4e8;
    ">
    <p style="
    font-size:20px;
    margin-bottom:10px;
    ">✨</p>

    <p style="
    font-size:18px;
    font-weight:700;
    line-height:1.5;
    background:linear-gradient(90deg,#833AB4,#E1306C,#F77737);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    ">
    Small steps today.<br>
    Big future tomorrow.
    </p>

    <div style="
    width:60px;
    height:3px;
    background:#a855f7;
    border-radius:20px;
    margin-top:10px;
    "></div>

    </div>
    """, unsafe_allow_html=True)

    analyse = st.sidebar.button(
        "🚀 Get My Recommendation",
        use_container_width=True
    )

    if analyse:
        if (
                activity == "⚪ Select an option"
                or subject == "⚪ Select an option"
                or enjoy == "⚪ Select an option"
                or environment == "⚪ Select an option"
                or interest == "⚪ Select an option"
        ):
            st.sidebar.error("⚠️ Please answer all the questions in 'Find Your North'.")
            analyse = False
    if analyse:
        st.markdown("## 🎯 Your Recommendation")
        st.write("")  # spacing

        st.session_state["show_result"] = True

    return activity, subject, enjoy, environment, interest, analyse

def recommendation(activity, subject, enjoy, environment, interest):
    career_scores = {
        "Software & Technology": 0,
        "Data & AI": 0,
        "Design & Creativity": 0,
        "Management & Business": 0
    }

    # Activity
    if activity == "Building apps and software":
        career_scores["Software & Technology"] += 2
        career_scores["Data & AI"] += 1

    elif activity == "Analyzing data and finding patterns":
        career_scores["Data & AI"] += 2
        career_scores["Software & Technology"] += 1

    elif activity == "Designing creative things":
        career_scores["Design & Creativity"] += 2

    elif activity == "Managing people and projects":
        career_scores["Management & Business"] += 2

    # Subject
    if subject == "Computer Science":
        career_scores["Software & Technology"] += 2
        career_scores["Data & AI"] += 1

    elif subject == "Mathematics":
        career_scores["Data & AI"] += 2
        career_scores["Software & Technology"] += 1

    elif subject == "Arts":
        career_scores["Design & Creativity"] += 2

    elif subject == "Business Studies":
        career_scores["Management & Business"] += 2

    # Enjoy
    if enjoy == "Solving problems":
        career_scores["Software & Technology"] += 2
        career_scores["Data & AI"] += 1

    elif enjoy == "Working with data":
        career_scores["Data & AI"] += 2
        career_scores["Software & Technology"] += 1

    elif enjoy == "Creating designs":
        career_scores["Design & Creativity"] += 2

    elif enjoy == "Leading teams":
        career_scores["Management & Business"] += 2

    # Environment
    if environment == "Technology":
        career_scores["Software & Technology"] += 2
        career_scores["Data & AI"] += 1

    elif environment == "Data and research":
        career_scores["Data & AI"] += 2
        career_scores["Software & Technology"] += 1

    elif environment == "Creative projects":
        career_scores["Design & Creativity"] += 2

    elif environment == "Business and management":
        career_scores["Management & Business"] += 2

    # Interest
    if interest == "Build a project":
        career_scores["Software & Technology"] += 2
        career_scores["Data & AI"] += 1

    elif interest == "Solve puzzles and analyze trends":
        career_scores["Data & AI"] += 2
        career_scores["Software & Technology"] += 1

    elif interest == "Create content or designs":
        career_scores["Design & Creativity"] += 2

    elif interest == "Launch a startup or organize a large event":
        career_scores["Management & Business"] += 2
        career_scores["Design & Creativity"] += 1

    best_category = max(career_scores, key=career_scores.get)
    return best_category, career_scores

personality = {
    "Software & Technology": {
        "title": "🚀 The Builder",
        "description": "You enjoy creating solutions, building products, and solving technical challenges."
    },
    "Data & AI": {
        "title": "📊 The Analyst",
        "description": "You love working with data, finding patterns, and making logical decisions."
    },
    "Design & Creativity": {
        "title": "🎨 The Creator",
        "description": "You thrive on creativity, aesthetics, and turning ideas into engaging experiences."
    },
    "Management & Business": {
        "title": "👑 The Leader",
        "description": "You enjoy organizing, planning, leading teams, and driving projects forward."
    }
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
# Internship readiness suggestions
internship_readiness = {
    "Software & Technology": {
        "score": "High",
        "tips": [
            "Build at least 3 real-world projects",
            "Learn Git & GitHub thoroughly",
            "Practice Data Structures & Algorithms",
            "Deploy one full-stack application",
            "Create a professional GitHub portfolio"
        ]
    },

    "Data & AI": {
        "score": "High",
        "tips": [
            "Master Python fundamentals",
            "Learn NumPy, Pandas, and SQL",
            "Build end-to-end Machine Learning projects",
            "Create projects using Generative AI or LLMs",
            "Publish notebooks and code on GitHub"
        ]
    },

    "Design & Creativity": {
        "score": "Moderate to High",
        "tips": [
            "Build a strong Figma portfolio",
            "Create detailed UI/UX case studies",
            "Learn design systems and accessibility",
            "Collaborate on real products",
            "Show complete design processes, not just final screens"
        ]
    },

    "Management & Business": {
        "score": "Moderate",
        "tips": [
            "Develop communication and presentation skills",
            "Learn Agile and Scrum methodologies",
            "Build leadership experience through projects",
            "Understand product strategy and business models",
            "Gain practical experience through internships or clubs"
        ]
    }
}

# Approximate educational salary ranges (India)
salary_snapshot = {
    "Software & Technology": {
        "Software Engineer": "₹5–12 LPA",
        "Backend Developer": "₹6–14 LPA",
        "Full Stack Developer": "₹6–15 LPA",
        "Cloud Engineer": "₹7–16 LPA"
    },

    "Data & AI": {
        "Data Analyst": "₹5–10 LPA",
        "Data Scientist": "₹8–18 LPA",
        "Machine Learning Engineer": "₹8–20 LPA",
        "AI Engineer": "₹10–25 LPA"
    },

    "Design & Creativity": {
        "UI/UX Designer": "₹4–9 LPA",
        "Product Designer": "₹6–14 LPA",
        "Graphic Designer": "₹3–8 LPA",
        "Motion Designer": "₹4–10 LPA"
    },

    "Management & Business": {
        "Business Analyst": "₹5–10 LPA",
        "Product Manager": "₹10–20 LPA",
        "Operations Manager": "₹6–12 LPA",
        "Marketing Manager": "₹5–12 LPA"
    }
}

# Estimated learning duration
learning_duration = {
    "Software & Technology": {
        "Python Fundamentals": "1 month",
        "Git & GitHub": "1 week",
        "Data Structures": "2–3 months",
        "Web Development": "2 months",
        "Portfolio Projects": "Ongoing"
    },

    "Data & AI": {
        "Python": "1 month",
        "NumPy & Pandas": "3 weeks",
        "Machine Learning": "2 months",
        "Deep Learning": "2 months",
        "Generative AI": "1–2 months"
    },

    "Design & Creativity": {
        "Figma": "2 weeks",
        "UI Design": "1 month",
        "UX Research": "3 weeks",
        "Portfolio Building": "Ongoing",
        "Case Studies": "1 month"
    },

    "Management & Business": {
        "Communication Skills": "Ongoing",
        "Project Management": "1 month",
        "Agile & Scrum": "2 weeks",
        "Business Strategy": "1 month",
        "Leadership Development": "Ongoing"
    }
}
def show_result(activity, subject, enjoy, environment, interest):
    best_category, career_scores = recommendation(
        activity, subject, enjoy, environment, interest
    )
    left, right = st.columns([3, 1])

    left, right = st.columns([3, 1])

    with left:
        with st.container(border=True):
            st.subheader("📊 Career Match Scores")

            max_score = max(career_scores.values())

            for category, score in career_scores.items():
                st.write(f"**{category}**")
                st.progress(score / max_score)
                st.caption(f"Score: {score}")

    with right:
        with st.container(border=True):
            st.subheader("🏆 Top Recommendation")
            st.markdown(f"## {best_category}")

            st.image(
                str(personality_images[best_category]),
                use_container_width=True
            )

    left, right = st.columns(2)

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            st.subheader("💼 Suggested Career Paths")

            for career in career_paths[best_category]:
                st.write(f"• {career}")

    with right:
        with st.container(border=True):
            st.subheader("⭐ Internship Readiness")

            st.success(
                f"Readiness: {internship_readiness[best_category]['score']}"
            )

            for tip in internship_readiness[best_category]["tips"]:
                st.write(f"✅ {tip}")


    left, right = st.columns(2)

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            st.subheader("💰 Salary Snapshot")

            for role, salary in salary_snapshot[best_category].items():
                st.write(f"**{role}**")
                st.write(salary)

    with right:
        with st.container(border=True):
            st.subheader("⏳ Learning Timeline")

            for skill, duration in learning_duration[best_category].items():
                st.write(f"**{skill}**")
                st.write(duration)

    left, right = st.columns(2)

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            st.subheader("🗺️ Recommended Roadmap")

            for index, step in enumerate(
                    roadmaps[best_category],
                    start=1,
            ):
                st.write(f"{index}. {step}")

    with right:
        with st.container(border=True):
            st.subheader("💡 Final Advice")
            st.write(advice[best_category])

activity, subject, enjoy, environment, interest, analyse = get_user_info()
result_placeholder = st.empty()

if analyse:
    result_placeholder.markdown("<div id='result'></div>", unsafe_allow_html=True)

    st.markdown(
        """
        <script>
        var element = document.getElementById('result');
        if (element) {
            element.scrollIntoView({behavior: 'smooth'});
        }
        </script>
        """,
        unsafe_allow_html=True
    )
    if "show_result" in st.session_state and st.session_state["show_result"]:
        show_result(activity, subject, enjoy, environment, interest)

    show_result(activity, subject, enjoy, environment, interest)
    if st.session_state.show_result:
        st.balloons()
    st.toast("Analysis complete 🚀")

st.divider()

st.caption(
    "🌟 Remember:"
    "This assessment is a starting point, not a limitation."
    "Keep exploring, build projects, and stay curious—"
    "your future grows through consistent effort."
    "\nThis recommendation is based on your responses and is intended for educational purposes only.✨"
)
st.caption(
    "NOTE ❗: Ho jayega yrrr!! Don’t take too much pressure ✨\n"
    "You’ve already started — and that alone puts you ahead of many. "
    "I am proud of you ❤️ Trust me, you are capable of way more than you think."
)

st.markdown(
    "<center>Made with ❤️ by <b>Avika Nigam</b></center>",
    unsafe_allow_html=True,
)