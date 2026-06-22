"""
LinkedIn Search & Networking Guide Module for PathFindAI.
Generates a structured networking guide without scraping or API access.
Usage: python -m src.module1_outreach.linkedin_search_guide

IMPORTANT: This component generates GUIDANCE only. It does NOT scrape LinkedIn,
auto-send connection requests, or access LinkedIn's API. The user acts on all
output manually in their browser.
"""
import os
import sys
import json

# Ensure project root is in path so we can run from anywhere
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.common.llm_client import call_gemini
from src.common.json_utils import safe_json_parse
from src.module1_outreach.prompts import build_linkedin_guide_prompt

def load_profile(path: str = None) -> dict:
    """
    Loads the user profile from JSON.
    
    Args:
        path (str, optional): Path to profile.json.
        
    Returns:
        dict: The loaded profile data.
        
    Raises:
        FileNotFoundError: If the profile file does not exist.
    """
    if path is None:
        root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
        path = os.path.join(root_dir, "data", "profile.json")
        
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Profile not found at {path}. Please create data/profile.json."
        )
        
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def generate_linkedin_guide(job_description: str = "", profile_path: str = None) -> dict:
    """
    Generates a LinkedIn networking guide.
    
    Args:
        job_description (str): Optional target job description.
        profile_path (str, optional): Path to the profile file.
        
    Returns:
        dict: Parsed JSON response containing the guide.
    """
    profile = load_profile(profile_path)
    prompt = build_linkedin_guide_prompt(profile, job_description)
    raw_response = call_gemini(prompt)
    return safe_json_parse(raw_response)

def print_linkedin_guide(guide: dict) -> None:
    """
    Pretty prints the generated guide to the terminal.
    
    Args:
        guide (dict): The dictionary containing the guide sections.
    """
    print("\n" + "="*50)
    print("🚀 LinkedIn Search & Networking Guide")
    print("="*50 + "\n")
    
    print("🎯 Target Titles to Search:")
    for title in guide.get("target_titles", []):
        print(f"  - {title}")
        
    print("\n🏢 Target Companies/Types:")
    for company in guide.get("target_companies", []):
        print(f"  - {company}")
        
    print("\n🔍 Recommended Search Queries (Paste into LinkedIn):")
    for query in guide.get("search_queries", []):
        print(f"  - {query}")
        
    print("\n👥 People to Target & Connection Notes:")
    print("-" * 40)
    for persona in guide.get("people_to_target", []):
        print(f"\nPersona: {persona.get('persona', 'Unknown')}")
        print(f"Why: {persona.get('why', '')}")
        
        note = persona.get("note_template", "")
        char_count = len(note)
        
        print("\nNote Template:")
        if char_count > 280:
            print("⚠️ OVER 280 CHARS - Trim before sending!")
        print(f"[{char_count}/280 chars] {note}")
        print("-" * 40)

if __name__ == "__main__":
    print("PathFindAI LinkedIn Guide Generator CLI")
    print("Optional: Paste a job description below, or type 'END' immediately to skip:\n")
    
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        except EOFError:
            break
            
    job_description = "\n".join(lines)
    
    try:
        print("\nGenerating LinkedIn guide... Please wait.")
        result = generate_linkedin_guide(job_description)
        print_linkedin_guide(result)
    except Exception as e:
        print(f"\nError occurred: {e}")
        sys.exit(1)
