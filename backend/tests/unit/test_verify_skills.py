from app.agents.guardrails.evidence import verify_skills
from app.schemas.profile import SkillItem

RESUME = """Tools: Docker, Git
LLM APIs, Vector
Databases, Semantic Search"""


def test_only_proven_skills_are_kept():
    skills = [
        SkillItem(name="Docker", evidence="Tools: Docker, Git"),
        SkillItem(name="AWS", evidence="Deployed apps on AWS"),
        SkillItem(name="Kubernetes", evidence="Tools: Docker, Git"),
    ]

    kept, dropped = verify_skills(skills, RESUME)

    assert [skill.name for skill in kept] == ["Docker"]
    assert [item.name for item in dropped] == ["AWS", "Kubernetes"]


def test_real_skill_with_wrong_evidence_is_repaired():
    skills = [SkillItem(name="Vector Databases", evidence="Tools: Docker, Git")]

    kept, dropped = verify_skills(skills, RESUME)

    assert kept[0].evidence == "LLM APIs, Vector Databases, Semantic Search"
    assert dropped == []


def test_same_skill_is_kept_once():
    skill = SkillItem(name="Docker", evidence="Tools: Docker, Git")

    kept, _ = verify_skills([skill, skill], RESUME)

    assert len(kept) == 1