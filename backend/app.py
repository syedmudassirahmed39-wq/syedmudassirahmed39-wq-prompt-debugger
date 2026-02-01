from flask import Flask, request, jsonify, send_from_directory
import os, sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
sys.path.append(BASE_DIR)

from deterministic_rewriter import rewrite_image_prompt
from prompt_enhancer import enhance_image_prompt
from text_normalizer import normalize
from spell_corrector import correct_sentence

app = Flask(__name__, static_folder=FRONTEND_DIR)

# Serve frontend
@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(FRONTEND_DIR, path)

# API
@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    user_prompt = data.get("prompt", "")

    clean = normalize(user_prompt)
    clean = correct_sentence(clean)

    scene = rewrite_image_prompt(clean)
    final_prompt = enhance_image_prompt(scene)

    return jsonify({"result": final_prompt})

if __name__ == "__main__":
    app.run(debug=True)
