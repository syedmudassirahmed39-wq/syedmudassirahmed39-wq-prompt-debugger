import os
import sys

# Set base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from text_normalizer import normalize
from spell_corrector import correct_sentence
from intent_rules import rule_based_intent
from deterministic_rewriter import rewrite_image_prompt
from prompt_enhancer import enhance_image_prompt

print("=== PROFESSIONAL PROMPT DEBUGGER SYSTEM ===")

while True:
    user_input = input("\nEnter prompt (or exit): ").strip()

    if user_input.lower() == "exit":
        print("Exiting system...")
        break

    # Step 1: Normalize input
    clean_text = normalize(user_input)
    clean_text = correct_sentence(clean_text)

    # Step 2: Detect intent (RULE-BASED, STRONG)
    intent = rule_based_intent(clean_text)

    # Step 3: Handle IMAGE GENERATION
    if intent == "image_generation":
        # Rewrite prompt into structured subject
        subject_data = rewrite_image_prompt(clean_text)

        # Generate detailed AI-ready prompt
        final_prompt = enhance_image_prompt(subject_data, "composite")

        print("\nDetected Intent: image_generation")
        print("\nAI-READY PROMPT:\n")
        print(final_prompt)

    # Step 4: Fallback (non-image prompts)
    else:
        print("\nDetected Intent:", intent)
        print("\nAI-READY PROMPT:\n")
        print("Provide a clear, structured, and helpful response to the user request.")
