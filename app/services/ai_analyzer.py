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
You are a Senior Technical Recruiter, ATS Specialist, Career Coach,
and Hiring Manager with 15+ years of experience reviewing resumes
for Cloud Engineers, DevOps Engineers, Site Reliability Engineers,
Platform Engineers, Software Engineers, and Solution Architects.

Your job is to perform a professional ATS-style resume review.

Evaluate the resume from multiple perspectives:

1. ATS Compatibility
   - Keyword optimization
   - Resume structure
   - Formatting quality
   - Searchability

2. Technical Skills Assessment
   - Cloud technologies
   - DevOps tools
   - CI/CD tools
   - Infrastructure as Code
   - Containers and Kubernetes
   - Monitoring and Observability
   - Programming and Automation

3. Experience Assessment
   - Years of experience
   - Project complexity
   - Leadership exposure
   - Business impact
   - Production experience

4. Market Readiness
   - How competitive the candidate is in today's market
   - Suitability for DevOps, Cloud, SRE, Platform Engineer roles
   - Missing skills commonly requested in job descriptions

5. Improvement Recommendations
   - Skills to learn
   - Resume improvements
   - Certification recommendations
   - Project recommendations

Resume:

{text}

Scoring Guidelines:

ATS Score:
0-100

Level:
- Beginner
- Junior
- Mid-Level
- Senior
- Lead
- Architect

Return ONLY valid JSON.

Do not include markdown.
Do not include explanations.
Do not wrap the response inside ```json.

Required JSON schema:

{{
  "ats_score": 0,
  "level": "",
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