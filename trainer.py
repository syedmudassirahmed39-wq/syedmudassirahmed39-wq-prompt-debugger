# trainer.py

from prompt_training_data import TRAINING_DATA

def find_best_match(user_prompt):
    text = user_prompt.lower()
    best_match = None
    max_score = 0

    for item in TRAINING_DATA:
        score = sum(1 for k in item["keywords"] if k in text)
        if score > max_score:
            max_score = score
            best_match = item

    return best_match
