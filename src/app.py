"""Flask app for mimo-music-lyricist."""
import os
import asyncio
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from src.core.engine import MusicLyricistEngine

load_dotenv()
app = Flask(__name__, template_folder="templates")
engine = MusicLyricistEngine()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/write", methods=["POST"])
def write_lyrics():
    data = request.json
    theme = data.get("theme", "")
    mood = data.get("mood", "Happy")
    genre = data.get("genre", "Pop")
    language = data.get("language", "English")
    if not theme:
        return jsonify({"error": "No theme provided"}), 400
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.process(theme, mood, genre, language))
    loop.close()
    return jsonify(result)


@app.route("/api/chords", methods=["POST"])
def chords():
    data = request.json
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.suggest_chords(data.get("genre","Pop"), data.get("mood","Happy"), data.get("key","C")))
    loop.close()
    return jsonify(result)


@app.route("/api/rhymes", methods=["POST"])
def rhymes():
    data = request.json
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.find_rhymes(data.get("word","love"), data.get("count", 10)))
    loop.close()
    return jsonify(result)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5005))
    app.run(host="0.0.0.0", port=port, debug=True)
