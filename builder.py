# builder.py

from trainer import find_best_match

def build_prompt(original_prompt):
    match = find_best_match(original_prompt)

    if match:
        return match["template"].replace("{topic}", original_prompt)

    # fallback if no training match
    return (
        "Act as a knowledgeable assistant.\n\n"
        f"Complete the following request clearly:\n"
        f"{original_prompt}\n\n"
        "Provide a complete and high-quality response."
    )
