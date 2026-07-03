ROADMAP = {

    "Machine Learning Engineer": [
        "Master Python for Machine Learning",
        "Learn Advanced SQL",
        "Practice Pandas & NumPy",
        "Master Scikit-learn",
        "Learn TensorFlow / PyTorch",
        "Learn Docker",
        "Learn FastAPI",
        "Build an End-to-End ML Project"
    ],

    "Data Scientist": [
        "Advanced Python",
        "Statistics & Probability",
        "SQL Mastery",
        "Pandas & NumPy",
        "Data Visualization",
        "Machine Learning",
        "Power BI",
        "Build Data Science Portfolio"
    ],

    "Backend Developer": [
        "Python Advanced",
        "FastAPI",
        "REST API",
        "Authentication",
        "Docker",
        "Redis",
        "PostgreSQL",
        "Deploy Backend Project"
    ],

    "Frontend Developer": [
        "HTML & CSS",
        "JavaScript",
        "React",
        "Next.js",
        "Redux",
        "Tailwind CSS",
        "TypeScript",
        "Build Responsive Portfolio"
    ],

    "Generative AI Engineer": [
        "Python",
        "LLMs",
        "Prompt Engineering",
        "LangChain",
        "RAG",
        "Vector Databases",
        "FastAPI",
        "Deploy AI Agent"
    ]
}


def generate_roadmap(role):

    return ROADMAP.get(
        role,
        ["Learning roadmap coming soon."]
    )