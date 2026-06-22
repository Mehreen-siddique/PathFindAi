"""
Cold Message Generator Module for PathFindAI.
Generates personalized cold messages using Gemini API based on a job description and user profile.
Usage: python -m src.module1_outreach.cold_message_generator
"""
import os
import sys
import json

# Ensure project root is in path so we can run from anywhere
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.common.llm_client import call_gemini
from src.common.json_utils import safe_json_parse
from src.module1_outreach.prompts import build_cold_message_prompt

def load_profile(path: str = None) -> dict:
    """
    Loads the user profile from JSON.
    
    Args:
        path (str, optional): Path to profile.json. Defaults to data/profile.json in project root.
        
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

def generate_cold_messages(job_description: str, profile_path: str = None, num_variations: int = 2) -> dict:
    """
    Generates cold message variations based on the job description and profile.
    
    Args:
        job_description (str): The target job description.
        profile_path (str, optional): Path to the profile file.
        num_variations (int): Number of message variations to generate.
        
    Returns:
        dict: Parsed JSON response containing the message variations.
    """
    profile = load_profile(profile_path)
    prompt = build_cold_message_prompt(job_description, profile, num_variations)
    raw_response = call_gemini(prompt)
    return safe_json_parse(raw_response)

def print_cold_messages(result: dict) -> None:
    """
    Pretty prints the generated cold messages to the terminal.
    
    Args:
        result (dict): The dictionary containing 'variations'.
    """
    variations = result.get("variations", [])
    print(f"\nGenerated {len(variations)} Message Variations:\n" + "="*40)
    
    for i, var in enumerate(variations, 1):
        angle = var.get("angle", "Unknown Angle")
        message = var.get("message", "")
        word_count = len(message.split())
        
        print(f"\nVariation {i} — {angle}")
        print(f"Word count: {word_count}")
        print("-" * 40)
        print(message)
        print("-" * 40)

if __name__ == "__main__":
    print("PathFindAI Cold Message Generator CLI")
    print("Paste the job description below. Type 'END' on a new line to finish:\n")
    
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
    if not job_description.strip():
        print("Error: Job description cannot be empty.")
        sys.exit(1)
        
    try:
        print("\nGenerating messages... Please wait.")
        result = generate_cold_messages(job_description)
        print_cold_messages(result)
    except Exception as e:
        print(f"\nError occurred: {e}")
        sys.exit(1)
