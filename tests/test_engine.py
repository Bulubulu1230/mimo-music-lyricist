"""Tests for MusicLyricistEngine."""
import pytest
from src.core.engine import MusicLyricistEngine
from src.utils.helpers import get_chord_suggestions, format_lyrics, count_syllables_approx


def test_engine_init():
    engine = MusicLyricistEngine()
    assert engine.model == "MiMo-V2.5"


def test_chord_suggestions():
    chords = get_chord_suggestions("Pop")
    assert len(chords) > 0
    assert any("I" in c for c in chords)


def test_format_lyrics():
    structure = {"chorus": "We are the champions", "verses": [{"number": 1, "lyrics": "First verse here"}]}
    result = format_lyrics(structure)
    assert "Chorus" in result
    assert "Verse 1" in result


def test_syllable_count():
    assert count_syllables_approx("hello") >= 2
    assert count_syllables_approx("a") >= 1
