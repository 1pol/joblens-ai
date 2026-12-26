from app.schemas.profile import BackgroundList, ProjectList, SkillItem, SkillList
from app.services.resume_parser import parse_resume

RESUME = """Ravi Kumar
ravi@example.com | +91 99870 11206
Tools: Docker, Git"""


# Pretends to be Groq: fixed answers, no internet
class FakeLLM:
    def __init__(self):
        self.texts = []

    def extract(self, prompt, text, schema):
        self.texts.append(text)
        if schema is SkillList:
            return SkillList(
                skills=[
                    SkillItem(name="Docker", evidence="Tools: Docker, Git"),
                    SkillItem(name="AWS", evidence="Used AWS"),
                ]
            )
        if schema is ProjectList:
            return ProjectList(projects=[])
        return BackgroundList(full_name="Ravi Kumar", experience=[], education=[])


def test_resume_is_parsed_and_contacts_stay_private(tmp_path):
    path = tmp_path / "resume.txt"
    path.write_text(RESUME, encoding="utf-8")
    llm = FakeLLM()

    result = parse_resume(path, llm)

    assert result.full_name == "Ravi Kumar"
    assert result.email == "ravi@example.com"
    assert [skill.name for skill in result.skills] == ["Docker"]
    assert [item.name for item in result.dropped] == ["AWS"]

    for text in llm.texts:
        assert "ravi@example.com" not in text
        assert "99870" not in text