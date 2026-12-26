from app.agents.guardrails.evidence import verify_skills
from app.schemas.profile import SkillItem

RESUME = "Tools: Docker, Git"


def test_only_proven_skills_are_kept():
    skills = [
        SkillItem(name="Docker", evidence="Tools: Docker, Git"),
        SkillItem(name="AWS", evidence="Deployed apps on AWS"),
        SkillItem(name="Kubernetes", evidence="Tools: Docker, Git"),
    ]

    kept, dropped = verify_skills(skills, RESUME)

    assert [skill.name for skill in kept] == ["Docker"]
    assert dropped[0].reason == "evidence not found in resume"
    assert dropped[1].reason == "evidence does not mention this skill"