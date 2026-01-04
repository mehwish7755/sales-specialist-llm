import re

FILLER_WORDS = [
    "um", "uh", "you know", "like", "hmm", "okay", "right"
]

def clean_text(text: str) -> str:
    text = text.lower()

    # remove filler words
    for fw in FILLER_WORDS:
        text = re.sub(rf"\b{fw}\b", "", text)

    # remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text

