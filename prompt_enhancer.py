def enhance_image_prompt(scene: dict):

    stype = scene.get("type")
    subject = scene.get("subject")

    # 🍎 OBJECT – FULL PRODUCT PHOTOGRAPHY PROMPT
    if stype == "object":
        return (
            f"Create a highly detailed, ultra-realistic image of an {subject}.\n\n"

            "Subject description:\n"
            "- The object should appear fresh, visually appealing, and lifelike\n"
            "- Accurate proportions, natural imperfections, and realistic surface details\n\n"

            "Composition and framing:\n"
            "- Centered or rule-of-thirds composition\n"
            "- Close-up or medium framing to clearly showcase the object\n"
            "- No unnecessary elements distracting from the subject\n\n"

            "Background and environment:\n"
            "- Clean, minimal, or studio background\n"
            "- Neutral or softly blurred backdrop to enhance focus\n\n"

            "Lighting and shadows:\n"
            "- Soft studio lighting or diffused natural light\n"
            "- Gentle shadows to add depth and realism\n"
            "- Balanced highlights without overexposure\n\n"

            "Camera and style:\n"
            "- Professional product photography style\n"
            "- Natural color tones and realistic reflections\n\n"

            "Quality requirements:\n"
            "- Photorealistic rendering\n"
            "- High resolution (4K quality)\n"
            "- Sharp focus with fine texture details"
        )

    # 👤 HUMAN – FULL PORTRAIT / LIFESTYLE PROMPT
    if stype == "human":
        return (
            f"Create a highly detailed, realistic image of {subject}.\n\n"

            "Appearance and styling:\n"
            "- Well-groomed, natural, and visually appealing appearance\n"
            "- Clothing and accessories appropriate to the subject and context\n"
            "- Attention to small details such as hair, skin texture, and posture\n\n"

            "Pose and expression:\n"
            "- Natural and confident body language\n"
            "- Expressive facial features conveying emotion and personality\n\n"

            "Environment and setting:\n"
            "- Contextually appropriate background (urban, indoor, studio, or lifestyle)\n"
            "- Clean and visually balanced surroundings\n\n"

            "Lighting and mood:\n"
            "- Soft natural daylight or cinematic lighting\n"
            "- Balanced contrast with realistic shadows\n"
            "- Professional and aesthetically pleasing mood\n\n"

            "Camera and composition:\n"
            "- Portrait or medium framing\n"
            "- Shallow depth of field for subject separation\n\n"

            "Quality requirements:\n"
            "- Photorealistic style\n"
            "- High resolution\n"
            "- Sharp focus and natural color grading"
        )

    # 🌍 SCENE / UNKNOWN – FULL ENVIRONMENT PROMPT
    return (
        f"Create a highly detailed, realistic image representing {subject}.\n\n"

        "Scene composition:\n"
        "- Clearly defined main elements with balanced layout\n"
        "- Natural placement of objects and subjects\n\n"

        "Environment and background:\n"
        "- Setting that matches the theme and context\n"
        "- Rich environmental details without clutter\n\n"

        "Lighting and atmosphere:\n"
        "- Natural or cinematic lighting based on the scene\n"
        "- Appropriate mood conveyed through light and color\n\n"

        "Camera and framing:\n"
        "- Wide or medium-angle composition depending on the scene\n"
        "- Strong visual depth and perspective\n\n"

        "Quality requirements:\n"
        "- Photorealistic style\n"
        "- High resolution\n"
        "- Sharp focus and clean, professional finish"
    )
