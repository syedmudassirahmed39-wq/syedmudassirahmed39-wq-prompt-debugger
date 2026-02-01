# analyzer.py

def analyze_prompt(prompt):
    issues = []
    text = prompt.lower()
    words = text.split()

    if len(words) < 3:
        issues.append("Prompt is too short")

    if any(w in text for w in ["something", "anything", "help me", "do this"]):
        issues.append("Prompt is vague and unclear")

    if "tteacher" in text:
        issues.append("Possible spelling mistake detected")

    if not any(w in text for w in ["what", "how", "explain", "add", "create", "generate", "teach"]):
        issues.append("No clear task or intent specified")

    return issues
