import unicodedata


# Make two texts comparable: same characters, spaces and letter case
def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    return " ".join(text.split()).casefold()


# True only if the quote really appears in the resume
def has_evidence(quote: str, source_text: str) -> bool:
    clean_quote = normalize(quote)

    if not clean_quote:
        return False

    return clean_quote in normalize(source_text)