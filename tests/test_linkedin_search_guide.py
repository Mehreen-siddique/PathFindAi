import pytest
from src.module1_outreach.prompts import build_linkedin_guide_prompt

@pytest.fixture
def sample_profile():
    return {
        "target_roles": ["ML Engineer", "NLP Engineer"],
        "target_industries": ["Tech"],
        "location": "Islamabad",
        "open_to_remote": True,
        "projects": [
            {"title": "Proj 1", "description": "Desc 1"},
            {"title": "Proj 2", "description": "Desc 2"}
        ]
    }

def test_build_linkedin_guide_prompt_with_jd(sample_profile):
    jd = "We need an ML Engineer."
    prompt = build_linkedin_guide_prompt(sample_profile, jd)
    
    assert "ML Engineer" in prompt
    assert "Proj 1" in prompt
    assert "Proj 2" in prompt
    assert jd in prompt
    assert "Recruiter" in prompt
    assert "Hiring Manager" in prompt
    assert "Peer Engineer" in prompt

def test_build_linkedin_guide_prompt_without_jd(sample_profile):
    prompt = build_linkedin_guide_prompt(sample_profile, "")
    
    assert "ML Engineer" in prompt
    assert "Proj 1" in prompt
    assert "Job Description Context:" not in prompt
