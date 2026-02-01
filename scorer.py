# scorer.py

def score_prompt(prompt):
    score = 100
    words = prompt.split()

    if len(words) < 3:
        score -= 30

    if any(w in prompt.lower() for w in ["something", "anything"]):
        score -= 20

    if score < 0:
        score = 0

    return score
