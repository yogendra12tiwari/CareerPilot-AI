PROJECTS = {

    "Machine Learning Engineer": [
        {
            "title": "House Price Prediction",
            "difficulty": "Beginner",
            "duration": "3 Days",
            "skills": ["Python", "Pandas", "Scikit-learn"]
        },
        {
            "title": "Customer Churn Prediction",
            "difficulty": "Intermediate",
            "duration": "5 Days",
            "skills": ["Python", "SQL", "Machine Learning"]
        },
        {
            "title": "Resume Screening AI",
            "difficulty": "Advanced",
            "duration": "7 Days",
            "skills": ["NLP", "Python", "Scikit-learn"]
        }
    ],

    "Data Scientist": [
        {
            "title": "Sales Forecasting",
            "difficulty": "Intermediate",
            "duration": "5 Days",
            "skills": ["Python", "Pandas", "Time Series"]
        },
        {
            "title": "Credit Risk Analysis",
            "difficulty": "Advanced",
            "duration": "7 Days",
            "skills": ["Machine Learning", "SQL"]
        }
    ],

    "Backend Developer": [
        {
            "title": "REST API with FastAPI",
            "difficulty": "Intermediate",
            "duration": "4 Days",
            "skills": ["Python", "FastAPI", "PostgreSQL"]
        }
    ]
}


def recommend_projects(role):
    return PROJECTS.get(role, [])