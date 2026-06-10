def extract_skills(resume_text):

    skills_database = [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML",
        "CSS",
        "SQL",
        "Git",
        "GitHub",
        "Power BI",
        "Excel",
        "Machine Learning",
        "Data Analysis",
        "Cybersecurity",
        "React",
        "Node.js",
        "Firebase",
        "Streamlit",
        "Flask"
    ]

    found_skills = []

    for skill in skills_database:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    return found_skills


def find_missing_skills(resume_text, job_description):

    skills_database = [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML",
        "CSS",
        "SQL",
        "Git",
        "GitHub",
        "Power BI",
        "Excel",
        "Machine Learning",
        "Data Analysis",
        "Cybersecurity",
        "React",
        "Node.js",
        "Firebase",
        "Streamlit",
        "Flask",
        "AWS",
        "Docker"
    ]

    missing_skills = []

    for skill in skills_database:
        if (
            skill.lower() in job_description.lower()
            and skill.lower() not in resume_text.lower()
        ):
            missing_skills.append(skill)

    return missing_skills