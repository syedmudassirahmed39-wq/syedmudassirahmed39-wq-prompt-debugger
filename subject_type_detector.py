HUMAN = {
    "man","woman","person","people","boy","girl",
    "teacher","student","students","couple"
}

OBJECT = {
    "apple","banana","book","phone","ball","car"
}

PLACE = {
    "college","school","campus","building","office","classroom"
}

EVENT = {
    "day","celebration","festival","ceremony"
}

def detect_subject_type(phrase: str) -> str:
    words = set(phrase.lower().split())

    if words & EVENT:
        return "event"
    if words & PLACE:
        return "place"
    if words & HUMAN and words & OBJECT:
        return "mixed"
    if words & HUMAN:
        return "living"
    if words & OBJECT:
        return "object"

    return "generic"
