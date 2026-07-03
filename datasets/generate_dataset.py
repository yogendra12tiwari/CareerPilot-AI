import random
import pandas as pd

from skills_library import ROLE_SKILLS

# ------------------------------------------
# Configuration
# ------------------------------------------

NUM_SAMPLES = 10000

EDUCATION = [
    "B.Tech",
    "BCA",
    "MCA",
    "B.Sc Computer Science",
    "M.Tech"
]

# ------------------------------------------
# Generate One Resume
# ------------------------------------------

def generate_resume(role):

    role_skills = ROLE_SKILLS[role]

    selected_skills = random.sample(
        role_skills,
        random.randint(5, min(8, len(role_skills)))
    )

    resume = {

        "skills": " ".join(selected_skills),

        "projects": random.randint(1,5),

        "certifications": random.randint(0,4),

        "internships": random.randint(0,2),

        "cgpa": round(random.uniform(6.5,9.8),2),

        "experience": random.randint(0,3),

        "github": random.choice(["Yes","No"]),

        "linkedin": random.choice(["Yes","No"]),

        "education": random.choice(EDUCATION),

        "role": role

    }

    return resume

# ------------------------------------------
# Dataset Generation
# ------------------------------------------

dataset = []

roles = list(ROLE_SKILLS.keys())

for _ in range(NUM_SAMPLES):

    role = random.choice(roles)

    dataset.append(generate_resume(role))

df = pd.DataFrame(dataset)

df.to_csv(
    "career_dataset.csv",
    index=False
)

print("="*50)
print("Career Dataset Generated Successfully")
print("="*50)
print(f"Total Samples : {len(df)}")
print(df.head())