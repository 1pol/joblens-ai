from pathlib import Path

from app.agents.llm_client import LLMClient
from app.schemas.profile import ParsedResume
from app.services.background import extract_background
from app.services.profile import extract_projects, extract_skills
from app.services.resume_text import extract_text, find_email


# The whole job: resume file in, checked profile out
def parse_resume(path: Path, llm: LLMClient) -> ParsedResume:
    text = extract_text(path)

    skills, dropped_skills = extract_skills(text, llm)
    projects, dropped_projects = extract_projects(text, llm)
    background, dropped_background = extract_background(text, llm)

    return ParsedResume(
        full_name=background.full_name,
        email=find_email(text),
        skills=skills,
        projects=projects,
        experience=background.experience,
        education=background.education,
        dropped=dropped_skills + dropped_projects + dropped_background,
    )