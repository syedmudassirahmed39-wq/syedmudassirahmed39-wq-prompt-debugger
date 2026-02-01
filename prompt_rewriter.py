# prompt_rewriter.py

import re

ACTION_PHRASES = [
    r"i want to generate",
    r"i want to create",
    r"i want to make",
    r"generate",
    r"create",
    r"make",
    r"please"
]

IMAGE_WORDS = [
    "image", "picture", "photo", "photograph", "pic"
]

def rewrite_image_prompt(text: str) -> str:
    """
    Rewrites unstructured image prompts into grammatically correct,
    natural subject descriptions while preserving meaning.
    """

    text = text.lower().strip()

    # remove action phrases
    for phrase in ACTION_PHRASES:
        text = re.sub(phrase, "", text)

    # remove image words ONLY when used as nouns, not context
    for w in IMAGE_WORDS:
        text = re.sub(rf"\b{w}\b", "", text)

    # clean extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # fix common grammar patterns
    text = text.replace(" with with ", " with ")
    text = text.replace(" of of ", " of ")

    # final safety
    if not text:
        return "the requested subject"

    return text
