# ai_rewriter.py

import language_tool_python

# Initialize LanguageTool (offline grammar checker)
tool = language_tool_python.LanguageTool('en-US')

def ai_rewrite_sentence(text: str) -> str:
    """
    Corrects grammar, spelling, and sentence structure
    without changing the original meaning.
    """
    try:
        corrected_text = tool.correct(text)
        return corrected_text.strip()
    except Exception:
        # Safe fallback
        return text
