import re
import unicodedata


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