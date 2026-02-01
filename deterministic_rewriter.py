import re

REMOVE_WORDS = {
    "give","generate","create","make","want","please",
    "image","picture","photo","pic","of","a","an","the",
    "me","my","his","her","their","this","with","for"
}

OBJECTS = {"apple","banana","ball","book","pen","laptop","phone","car","bike"}
HUMANS = {"man","woman","student","boy","girl","person","people","teacher"}

def rewrite_image_prompt(text: str) -> dict:
    text = text.lower()
    words = [w for w in re.findall(r"[a-z]+", text) if w not in REMOVE_WORDS]

    for w in words:
        if w in OBJECTS:
            return {"type": "object", "subject": w}

    for w in words:
        if w in HUMANS:
            return {"type": "human", "subject": " ".join(words)}

    return {"type": "scene", "subject": " ".join(words) if words else "a meaningful scene"}
