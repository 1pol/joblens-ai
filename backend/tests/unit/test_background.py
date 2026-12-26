from app.agents.guardrails.background import verify_education, verify_experience
from app.schemas.profile import EducationItem, ExperienceItem

RESUME = """Data Intern, Nimbus Analytics
Sep 2026 - Nov 2026
Class XII, Modern School 2023 76.5%"""


def job(company: str, end: str | None) -> ExperienceItem:
    return ExperienceItem(
        role="Data Intern", company=company, start="Sep 2026", end=end, evidence="x"
    )


def test_real_job_is_kept():
    kept, dropped = verify_experience([job("Nimbus Analytics", "Nov 2026")], RESUME)

    assert kept[0].start == "Sep 2026"
    assert kept[0].end == "Nov 2026"
    assert dropped == []


def test_invented_company_is_dropped():
    kept, dropped = verify_experience([job("Google", None)], RESUME)

    assert kept == []
    assert len(dropped) == 1


def test_invented_date_becomes_empty():
    kept, _ = verify_experience([job("Nimbus Analytics", "Dec 2026")], RESUME)

    assert kept[0].end is None


def test_education_keeps_real_values_only():
    school = EducationItem(
        degree="Class XII",
        institution="Modern School",
        year="2023",
        score="99%",
        evidence="x",
    )

    kept, _ = verify_education([school], RESUME)

    assert kept[0].year == "2023"
    assert kept[0].score is None