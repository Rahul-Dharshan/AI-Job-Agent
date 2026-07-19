from ai.resume_optimizer import optimize_resume

resume = open("data/resume.txt", encoding="utf-8").read()

job = """
AWS Data Engineer

Requirements

Python
SQL
AWS Glue
Amazon Redshift
PySpark
ETL
"""

new_resume = optimize_resume(resume, job)

print(new_resume)