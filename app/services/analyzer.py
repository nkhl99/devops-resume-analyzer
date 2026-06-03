DEVOPS_SKILLS = [
    "Docker",
    "Kubernetes",
    "Terraform",
    "AWS",
    "Jenkins",
    "GitHub Actions",
    "Linux",
    "Python",
    "Ansible",
    "Prometheus",
    "Grafana",
    "CI/CD",
    "Helm",
    "ArgoCD",
    "Redis",
]

ROADMAPS = {
    "Terraform": "Learn Infrastructure as Code using Terraform",
    "Kubernetes": "Practice Kubernetes deployments and services",
    "Prometheus": "Learn monitoring and observability",
    "Helm": "Understand Helm chart packaging",
    "ArgoCD": "Learn GitOps deployment strategies",
}


def analyze_resume(resume_text: str):

    found_skills = []
    missing_skills = []
    recommendations = []

    for skill in DEVOPS_SKILLS:

        if skill.lower() in resume_text.lower():
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    for skill in missing_skills:
        if skill in ROADMAPS:
            recommendations.append(ROADMAPS[skill])

    ats_score = int((len(found_skills) / len(DEVOPS_SKILLS)) * 100)

    if ats_score < 40:
        level = "Beginner"
    elif ats_score < 70:
        level = "Intermediate"
    else:
        level = "Strong"

    return {
        "ats_score": ats_score,
        "level": level,
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations,
    }
