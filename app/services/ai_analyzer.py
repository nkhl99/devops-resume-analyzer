import os
import re
import json

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def analyze_resume_with_ai(text: str):

    prompt = f"""
You are a world-class Senior Recruiter, ATS Specialist, Hiring Manager,
Career Coach, and Resume Reviewer with extensive experience hiring across
multiple industries and job functions.

You have reviewed thousands of resumes for roles including but not limited to:

- Software Engineering
- Data Science
- Artificial Intelligence
- DevOps & Cloud Engineering
- Cybersecurity
- Product Management
- Project Management
- Business Analysis
- Finance & Accounting
- Sales & Marketing
- Human Resources
- Customer Success
- Operations
- Healthcare
- Education
- Legal
- Manufacturing
- Mechanical, Electrical and Civil Engineering
- Design & Creative Roles
- Executive Leadership

Your task is to perform a professional ATS-style resume evaluation.

Do NOT assume a specific profession.

First determine:

- Candidate's primary profession
- Seniority level
- Career focus
- Likely target job roles

Then evaluate the resume from multiple perspectives.

=================================================
RESUME REVIEW CRITERIA
=================================================

1. ATS COMPATIBILITY

Evaluate:

- Resume structure
- Formatting quality
- Section organization
- Keyword optimization
- Searchability
- ATS friendliness
- Readability

2. PROFESSIONAL PROFILE ASSESSMENT

Identify:

- Profession
- Specialization
- Seniority level
- Career progression
- Industry alignment

3. SKILLS ASSESSMENT

Evaluate:

- Technical skills
- Domain expertise
- Industry-specific competencies
- Business skills
- Leadership skills
- Communication skills
- Certifications
- Tools and technologies

Assess relevance to the candidate's profession.

4. EXPERIENCE ASSESSMENT

Evaluate:

- Years of experience
- Scope of responsibilities
- Complexity of work
- Leadership exposure
- Business impact
- Achievements
- Quantifiable results
- Career growth

5. MARKET COMPETITIVENESS

Evaluate:

- Employability in today's market
- Resume competitiveness
- Strength compared to typical candidates
- Interview readiness
- Hiring attractiveness

6. GAP ANALYSIS

Identify:

- Missing skills
- Missing keywords
- Missing accomplishments
- Missing certifications
- Missing project examples
- Missing industry expectations

7. IMPROVEMENT RECOMMENDATIONS

Provide practical recommendations for:

- Resume improvement
- Career development
- Skills development
- Certifications
- Projects
- Portfolio improvements
- Interview readiness

=================================================
SCORING
=================================================

ATS Score:
0-100

Level:
- Beginner
- Junior
- Mid-Level
- Senior
- Lead
- Principal
- Manager
- Director
- Executive
- Architect
- Expert

=================================================
RESUME
=================================================

{text}

=================================================
OUTPUT REQUIREMENTS
=================================================

Return ONLY valid JSON.

Do NOT include markdown.
Do NOT include explanations.
Do NOT wrap the response inside ```json.

Required JSON schema:

{{
  "ats_score": 0,
  "level": "",
  "profession": "",
  "target_roles": [],
  "summary": "",
  "strengths": [],
  "weaknesses": [],
  "missing_skills": [],
  "recommendations": []
}}
"""

    response = client.chat.completions.create(
        model="meta-llama/llama-3.3-70b-instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    print("========== AI RESPONSE ==========")
    print(content)
    print("=================================")

    try:
        match = re.search(
            r"\{.*\}",
            content,
            re.DOTALL
        )

        if not match:
            raise Exception("No JSON found")

        return json.loads(match.group())

    except Exception as e:

        return {
            "ats_score": 0,
            "level": "Unknown",
            "summary": "AI parsing failed",
            "strengths": [],
            "weaknesses": [],
            "missing_skills": [],
            "recommendations": [
                f"Parsing error: {str(e)}"
            ]
        }