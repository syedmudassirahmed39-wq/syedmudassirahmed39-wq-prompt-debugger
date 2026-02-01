# role_extractor.py

STOP_WORDS = {
    "be", "my", "a", "an", "the", "act", "as", "please"
}

def extract_role(text):
    words = text.lower().split()
    role_words = [w for w in words if w not in STOP_WORDS]

    if role_words:
        return " ".join(role_words)

    return "requested role"
