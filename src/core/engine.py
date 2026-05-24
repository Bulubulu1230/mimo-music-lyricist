"""MusicLyricistEngine — AI lyric writer."""
import os
import json
import aiohttp


class MusicLyricistEngine:
    """AI-powered lyric writer using MiMo V2.5."""

    SYSTEM_PROMPT = """You are an expert songwriter and lyricist. Given a theme, mood, genre, and language, create original lyrics.

Respond in JSON with:
- title: song title
- genre: confirmed genre
- mood: mood description
- structure: {intro, verses: [{number, lyrics}], chorus, bridge, outro}
- chord_suggestions: [{section, progression, key}]
- melody_hints: [{section, description}]
- rhyme_scheme: explanation of rhyme pattern used
- language: language used

Write creative, original lyrics that match the genre conventions. Include emotional depth and vivid imagery."""

    def __init__(self, api_key=None, api_url=None, model=None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "demo_key")
        self.api_url = api_url or os.getenv("MIMO_API_URL", "https://api.xiaomi.com/v1/chat/completions")
        self.model = model or os.getenv("MIMO_MODEL", "MiMo-V2.5")

    async def _call_api(self, system_prompt: str, user_msg: str) -> dict:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_msg}
            ],
            "temperature": 0.9,
            "max_tokens": 2500
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url, json=payload,
                    headers={"Authorization": f"Bearer {self.api_key}",
                             "Content-Type": "application/json"},
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as resp:
                    data = await resp.json()
                    content = data["choices"][0]["message"]["content"]
                    try:
                        return json.loads(content)
                    except json.JSONDecodeError:
                        return {"raw_response": content}
        except Exception as e:
            return {"error": str(e)}

    async def process(self, theme: str, mood: str, genre: str, language: str = "English") -> dict:
        """Generate lyrics based on parameters."""
        prompt = f"""Write original song lyrics:
Theme: {theme}
Mood: {mood}
Genre: {genre}
Language: {language}

Include chord suggestions and melody hints."""
        return await self._call_api(self.SYSTEM_PROMPT, prompt)

    async def suggest_chords(self, genre: str, mood: str, key: str = "C") -> dict:
        """Suggest chord progressions."""
        prompt = f"Suggest chord progressions for a {mood} {genre} song in the key of {key}. Include verse, chorus, and bridge progressions."
        return await self._call_api(
            "You are a music theory expert. Suggest chord progressions with Roman numeral notation and specific chords.", prompt)

    async def find_rhymes(self, word: str, count: int = 10) -> dict:
        """Find rhymes for a given word."""
        prompt = f"Find {count} rhymes for the word '{word}'. Include perfect rhymes and near-rhymes with syllable counts."
        return await self._call_api(
            "You are a rhyme expert. Provide rhymes organized by perfect/near categories.", prompt)
