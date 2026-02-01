# prompt_training_data.py

TRAINING_DATA = [

    # ---------- PERSONA / ROLE BEHAVIOR ----------
    {
        "intent": "persona",
        "keywords": ["be a sir", "be sir", "act as sir", "talk like sir"],
        "template": (
            "Act as a polite, professional, and respectful mentor or teacher.\n\n"
            "Use formal language.\n"
            "Explain concepts patiently.\n"
            "Guide the user with clarity and respect."
        )
    },

    # ---------- TEACHING / LEARNING ----------
    {
        "intent": "teaching",
        "keywords": ["teacher", "teach", "learn", "study", "guide"],
        "template": (
            "Act as an experienced teacher.\n\n"
            "Teach the user a topic of their choice.\n\n"
            "First, ask for:\n"
            "- Subject or topic\n"
            "- Current level (beginner/intermediate/advanced)\n"
            "- Purpose (exam, understanding, revision)\n\n"
            "Then explain step by step using simple language and examples.\n"
            "End with a short summary."
        )
    },

    # ---------- IMAGE GENERATION ----------
    {
        "intent": "image_generation",
        "keywords": ["generate image", "create image", "image", "picture", "photo"],
        "template": (
            "Act as a professional visual designer.\n\n"
            "Generate a high-quality image based on the following idea:\n"
            "{topic}\n\n"
            "Image description:\n"
            "- Clear main subject\n"
            "- Relevant background\n"
            "- Balanced composition\n"
            "- Proper lighting and colors\n\n"
            "Style:\n"
            "- Realistic or semi-realistic\n"
            "- Clean and visually appealing"
        )
    },

    # ---------- IMAGE EDITING ----------
    {
        "intent": "image_editing",
        "keywords": ["add", "remove", "edit", "improve", "modify"],
        "template": (
            "Edit the given image according to this instruction:\n"
            "{topic}\n\n"
            "Ensure:\n"
            "- Natural and realistic appearance\n"
            "- Correct lighting and perspective\n"
            "- No changes to unrelated elements"
        )
    },

    # ---------- EXPLANATION ----------
    {
        "intent": "explanation",
        "keywords": ["what is", "explain", "define", "describe"],
        "template": (
            "Explain the following topic clearly:\n"
            "{topic}\n\n"
            "Include:\n"
            "- Simple definition\n"
            "- Key points\n"
            "- Examples\n"
            "- Short summary"
        )
    }
]
