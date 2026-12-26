from app.agents.guardrails.evidence import find_evidence, mentions_name
from app.schemas.profile import DroppedItem, EducationItem, ExperienceItem


# Keep a date or score only if it is really in the resume
def keep_if_found(value: str | None, source_text: str) -> str | None:
    if value and mentions_name(value, source_text):
        return value
    return None


def verify_experience(
    items: list[ExperienceItem], source_text: str
) -> tuple[list[ExperienceItem], list[DroppedItem]]:
    kept = []
    dropped = []

    for item in items:
        evidence = find_evidence(item.role, source_text)

        if evidence is None or not mentions_name(item.company, source_text):
            reason = "role or company not found in resume"
            dropped.append(DroppedItem(name=item.role, reason=reason))
        else:
            kept.append(
                ExperienceItem(
                    role=item.role,
                    company=item.company,
                    start=keep_if_found(item.start, source_text),
                    end=keep_if_found(item.end, source_text),
                    evidence=evidence,
                )
            )

    return kept, dropped


def verify_education(
    items: list[EducationItem], source_text: str
) -> tuple[list[EducationItem], list[DroppedItem]]:
    kept = []
    dropped = []

    for item in items:
        evidence = find_evidence(item.degree, source_text)

        if evidence is None or not mentions_name(item.institution, source_text):
            reason = "degree or institution not found in resume"
            dropped.append(DroppedItem(name=item.degree, reason=reason))
        else:
            kept.append(
                EducationItem(
                    degree=item.degree,
                    institution=item.institution,
                    year=keep_if_found(item.year, source_text),
                    score=keep_if_found(item.score, source_text),
                    evidence=evidence,
                )
            )

    return kept, dropped