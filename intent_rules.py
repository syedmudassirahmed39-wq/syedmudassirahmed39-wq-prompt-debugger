IMAGE_KEYWORDS = {
    "image","iamge","img","picture","photo","pic","photograph"
}

def rule_based_intent(text: str):
    words = set(text.lower().split())
    if words & IMAGE_KEYWORDS:
        return "image_generation"
    return None
