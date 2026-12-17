from pydantic import BaseModel
from typing import List

class Resume(BaseModel):
    name: str
    skills: List[str]
    domain: str
resume_data = {
    "name": "Bose",
    "skills": ["Python", "Machine Learning"],
    "domain": "AI"
}

resume = Resume(**resume_data)

print(resume.name)
print(resume.skills)