"""Demo for mimo-music-lyricist."""
import asyncio
from src.core.engine import MusicLyricistEngine


async def main():
    engine = MusicLyricistEngine(api_key="demo_key")
    print("🎵 Music Lyricist Demo\n")
    result = await engine.process("Overcoming personal challenges", "Uplifting", "Pop", "English")
    print(f"Lyrics: {result}")


if __name__ == "__main__":
    asyncio.run(main())
