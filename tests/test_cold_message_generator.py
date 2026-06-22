import pytest
import json
from src.module1_outreach.prompts import build_cold_message_prompt
from src.common.json_utils import safe_json_parse

@pytest.fixture
def sample_profile():
    return {
        "name": "Test User",
        "target_roles": ["NLP Engineer"],
        "tone_preference": "professional",
        "message_length_words": "100",
        "cta_preference": "chat",
        "projects": [
            {
                "title": "Test Project",
                "description": "Test Desc",
                "tech_stack": ["Python"],
                "impact": "Test Impact"
            }
        ]
    }

@pytest.fixture
def sample_jd():
    return "Looking for an NLP Engineer with Python experience."

def test_build_cold_message_prompt(sample_profile, sample_jd):
    prompt = build_cold_message_prompt(sample_jd, sample_profile, 2)
    assert "Test User" in prompt
    assert "NLP Engineer" in prompt
    assert "Test Project" in prompt
    assert "JSON" in prompt
    assert "variations" in prompt

def test_safe_json_parse_clean():
    raw = '{"variations": [{"angle": "A", "message": "B"}]}'
    result = safe_json_parse(raw)
    assert "variations" in result
    
def test_safe_json_parse_with_fences():
    raw = '```json\n{"variations": [{"angle": "A", "message": "B"}]}\n```'
    result = safe_json_parse(raw)
    assert "variations" in result

def test_safe_json_parse_with_plain_fences():
    raw = '```\n{"variations": [{"angle": "A", "message": "B"}]}\n```'
    result = safe_json_parse(raw)
    assert "variations" in result

def test_safe_json_parse_from_surrounding_text():
    raw = 'Here is the JSON:\n{"variations": [{"angle": "A", "message": "B"}]}\nHope this helps.'
    result = safe_json_parse(raw)
    assert "variations" in result

def test_safe_json_parse_invalid():
    raw = 'This is just text, no json.'
    with pytest.raises(ValueError):
        safe_json_parse(raw)
