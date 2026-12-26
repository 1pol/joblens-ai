import re
import unicodedata
from app.schemas.profile import DroppedItem, SkillItem


# Make two texts comparable: same characters, hyphens, spaces and letter case
def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"-\s*", "", text)
    return " ".join(text.split()).casefold()


# True only if the quote really appears in the resume
def has_evidence(quote: str, source_text: str) -> bool:
    clean_quote = normalize(quote)

    if not clean_quote:
        return False

    return clean_quote in normalize(source_text)

# True only if the quote mentions the name as a whole word
def mentions_name(name: str, quote: str) -> bool:
    clean_name = " ".join(name.split()).casefold()
    clean_quote = " ".join(quote.split()).casefold()

    if not clean_name:
        return False

    pattern = rf"(?<!\w){re.escape(clean_name)}(?![\w+#])"
    return re.search(pattern, clean_quote) is not None

# Search the resume ourselves for a line that mentions the name
def find_evidence(name: str, source_text: str) -> str | None:
    lines = source_text.splitlines()

    for size in (1, 2):
        for i in range(len(lines)):
            chunk = " ".join(lines[i : i + size])
            if mentions_name(name, chunk):
                return chunk

    return None


# Split the LLM's skills into kept and dropped
def verify_skills(
    skills: list[SkillItem], source_text: str
) -> tuple[list[SkillItem], list[DroppedItem]]:
    kept = []
    dropped = []
    seen = set()

    for skill in skills:
        key = normalize(skill.name)
        if key in seen:
            continue
        seen.add(key)

        evidence = skill.evidence
        if not (has_evidence(evidence, source_text) and mentions_name(skill.name, evidence)):
            evidence = find_evidence(skill.name, source_text)

        if evidence is None:
            reason = "evidence not found in resume"
            dropped.append(DroppedItem(name=skill.name, reason=reason))
        else:
            kept.append(SkillItem(name=skill.name, evidence=evidence))

    return kept, dropped