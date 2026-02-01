import re
from spell_corrector import correct_sentence

FIXES = {
    "pls": "please",
    "plz": "please",
    "u": "you",
    "ur": "your",
    "tteacher": "teacher",
    "ttteacher": "teacher"
}

def normalize(text):
    text = text.lower()
    text = re.sub(r'(.)\1{2,}', r'\1', text)

    words = [FIXES.get(w, w) for w in text.split()]
    text = " ".join(words)

    return correct_sentence(text)
