from ai.ollama_client import ask_ai

def optimize_resume(resume, job_description):

    prompt = f"""
You are an expert ATS Resume Writer.

Rewrite the resume below to better match the job description.

Rules:
- Keep all information truthful.
- Do NOT invent experience.
- Improve wording.
- Highlight relevant skills.
- Optimize for ATS.
- Return the resume in professional Markdown format.

Resume:

{resume}

Job Description:

{job_description}
"""

    return ask_ai(prompt)