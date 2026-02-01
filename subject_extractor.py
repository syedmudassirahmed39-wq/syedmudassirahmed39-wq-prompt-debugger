# subject_extractor.py

STOP_WORDS = {
    "generate", "create", "make", "draw",
    "image", "picture", "photo", "img",
    "of", "a", "an", "the", "this", "that",
    "please", "for", "to", "on", "in"
}

def extract_subject(text):
    words = text.lower().split()

    # remove stop words
    subject_words = [w for w in words if w not in STOP_WORDS]

    # if still empty, fallback
    if not subject_words:
        return "the requested subject"

    # keep last meaningful words (usually object is at end)
    return " ".join(subject_words)
