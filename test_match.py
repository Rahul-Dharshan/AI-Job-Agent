from ai.matcher import match_resume

resume = open("data/resume.txt", encoding="utf-8").read()

job = """
AWS Data Engineer

Requirements

Python

SQL

AWS Glue

Amazon S3

Amazon Redshift

PySpark

ETL Pipelines
"""

result = match_resume(resume, job)

print(result)