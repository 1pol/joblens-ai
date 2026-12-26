from pydantic import BaseModel, Field


class SkillItem(BaseModel):
    name: str = Field(min_length=1)
    evidence: str = Field(min_length=1)


class ProjectItem(BaseModel):
    name: str = Field(min_length=1)
    tech: list[str]
    evidence: str = Field(min_length=1)

class ExperienceItem(BaseModel):
    role: str = Field(min_length=1, description="Job or internship title")
    company: str = Field(min_length=1, description="Name of the company or organization")
    start: str | None = Field(default=None, description="Start date, or None if not provided")
    end: str | None = Field(default=None, description="End date, or None if not provided")
    evidence: str = Field(min_length=1, description="Exact quote or snippet from the resume supporting this role")

# All the skills the LLM found
class SkillList(BaseModel):
    skills: list[SkillItem]

# A skill we removed, and why
class DroppedItem(BaseModel):
    name: str
    reason: str

# All the projects the LLM found
class ProjectList(BaseModel):
    projects: list[ProjectItem]

# One degree or school from the resume
class EducationItem(BaseModel):
    degree: str = Field(min_length=1)
    institution: str = Field(min_length=1)
    year: str | None
    score: str | None
    evidence: str = Field(min_length=1)


# The name, jobs and education the LLM found
class BackgroundList(BaseModel):
    full_name: str | None
    experience: list[ExperienceItem]
    education: list[EducationItem]


# Everything we know from one resume
class ParsedResume(BaseModel):
    full_name: str | None
    email: str | None
    skills: list[SkillItem]
    projects: list[ProjectItem]
    experience: list[ExperienceItem]
    education: list[EducationItem]
    dropped: list[DroppedItem]

