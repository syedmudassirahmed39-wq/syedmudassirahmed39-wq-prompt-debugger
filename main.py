# main.py

from analyzer import analyze_prompt
from scorer import score_prompt
from builder import build_prompt

print("=== UNIVERSAL PROMPT DEBUGGER & PROMPT BUILDER ===")

user_prompt = input("Enter your prompt: ")

issues = analyze_prompt(user_prompt)
score = score_prompt(user_prompt)
final_prompt = build_prompt(user_prompt)

print("\n--- PROMPT QUALITY ---")
print("Score:", score, "/ 100")

if issues:
    print("Issues Found:")
    for issue in issues:
        print("-", issue)
else:
    print("No major issues detected")

print("\n--- CORRECTED AI-READY PROMPT ---")
print(final_prompt)
