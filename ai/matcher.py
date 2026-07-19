from ai.ollama_client import ask_ai

def match_resume(resume_text, job_description):

    prompt = f"""
You are an expert technical recruiter.

Compare the following resume with the job description.

Return ONLY in this format:

Match Score: XX%

Strengths:
- ...

Missing Skills:
- ...

Recommendation:
...

Resume:
{resume_text}

Job Description:
{job_description}
"""

    return ask_ai(prompt)