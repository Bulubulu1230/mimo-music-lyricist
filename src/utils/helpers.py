"""Helpers for mimo-music-lyricist."""
import re


GENRES = ["Pop", "Rock", "Hip-Hop", "R&B", "Country", "Jazz", "Blues",
           "Folk", "Electronic", "Classical", "Reggae", "Punk", "Metal",
           "Indie", "Soul", "Latin", "K-Pop", "Alternative"]

MOODS = ["Happy", "Sad", "Energetic", "Chill", "Romantic", "Angry",
          "Melancholic", "Uplifting", "Dark", "Dreamy", "Nostalgic",
          "Hopeful", "Bittersweet", "Euphoric"]

LANGUAGES = ["English", "Spanish", "French", "Japanese", "Korean",
              "Portuguese", "Mandarin", "Italian", "German", "Arabic"]


GENRE_CHORDS = {
    "Pop": ["I-V-vi-IV", "I-IV-V-I", "vi-IV-I-V"],
    "Rock": ["I-IV-V-I", "I-bVII-IV-I", "i-iv-v-i"],
    "Blues": ["I7-IV7-V7", "I-I-I-I-IV-IV-I-I"],
    "Jazz": ["ii7-V7-Imaj7", "I-vi-ii-V"],
    "Country": ["I-IV-V-I", "I-V-IV-I"],
    "Hip-Hop": ["i-VII-VI-V", "I-V-vi-IV"],
}


def get_chord_suggestions(genre: str) -> list:
    """Get common chord progressions for a genre."""
    return GENRE_CHORDS.get(genre, ["I-IV-V-I"])


def format_lyrics(structure: dict) -> str:
    """Format song structure for display."""
    if not structure:
        return "No lyrics generated."
    parts = []
    if structure.get("intro"):
        parts.append(f"[Intro]\n{structure['intro']}")
    for v in structure.get("verses", []):
        parts.append(f"[Verse {v.get('number', '?')}]\n{v.get('lyrics', '')}")
    if structure.get("chorus"):
        parts.append(f"[Chorus]\n{structure['chorus']}")
    if structure.get("bridge"):
        parts.append(f"[Bridge]\n{structure['bridge']}")
    if structure.get("outro"):
        parts.append(f"[Outro]\n{structure['outro']}")
    return "\n\n".join(parts)


def count_syllables_approx(text: str) -> int:
    """Rough syllable count for English text."""
    words = text.split()
    count = 0
    for word in words:
        vowels = len(re.findall(r'[aeiouAEIOU]', word))
        count += max(1, vowels)
    return count
