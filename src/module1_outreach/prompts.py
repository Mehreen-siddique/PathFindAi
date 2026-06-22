"""
Prompt builders for PathFindAI Outreach Engine.
Separates prompt construction logic from execution logic.
"""
import json

def build_cold_message_prompt(job_description: str, profile: dict, num_variations: int = 2) -> str:
    """
    Builds the prompt to generate personalized cold messages.
    
    Args:
        job_description (str): The job description text.
        profile (dict): The user profile data.
        num_variations (int): Number of variations to generate (default 2).
        
    Returns:
        str: The complete prompt string.
    """
    projects_block = ""
    for proj in profile.get("projects", []):
        projects_block += f"- {proj['title']}: {proj['description']}\n  Tech: {', '.join(proj['tech_stack'])}\n  Impact: {proj['impact']}\n\n"
        
    prompt = f"""
You are an expert career coach and tech recruiter.
I need you to write cold outreach messages based on my profile and a specific job description.

My Profile:
Name: {profile.get('name')}
Target Roles: {', '.join(profile.get('target_roles', []))}
Tone preference: {profile.get('tone_preference')}
Message length target: {profile.get('message_length_words')} words maximum per message.

My Projects/Achievements:
{projects_block}

Job Description:
{job_description}

Instructions:
1. Generate exactly {num_variations} cold message variations.
2. The messages must be {profile.get('message_length_words')} words maximum.
3. NEGATIVE INSTRUCTION: DO NOT start with "I am writing to express my interest", "I am a...", or any generic openers.
4. NEGATIVE INSTRUCTION: DO NOT use buzzwords. Be concrete.
5. You MUST reference ONE specific, concrete detail from my projects that maps directly to the job description requirements.
6. The end of the message must be a soft CTA: {profile.get('cta_preference')} (never ask directly for a job).

Required Variation Angles:
- Variation 1 (Lead with Technical Achievement): Lead with a specific technical achievement, deployed model, or system built from my projects.
- Variation 2 (Lead with Problem Solved): Lead with the domain and real-world impact first, technology second.
"""
    if num_variations >= 3:
        prompt += "- Variation 3 (Direct Alignment): Lead with direct alignment of skills to their core requirement.\n"

    prompt += """
Output ONLY valid JSON, no preamble, no markdown fences. Here is the exact schema:
{
  "variations": [
    {
      "angle": "Lead with Technical Achievement",
      "message": "The actual message text..."
    },
    {
      "angle": "Lead with Problem Solved",
      "message": "The actual message text..."
    }
  ]
}
"""
    return prompt

def build_linkedin_guide_prompt(profile: dict, job_description: str = "") -> str:
    """
    Builds the prompt to generate a LinkedIn search and networking guide.
    
    Args:
        profile (dict): The user profile data.
        job_description (str): Optional job description text.
        
    Returns:
        str: The complete prompt string.
    """
    projects_block = ""
    for proj in profile.get("projects", []):
        projects_block += f"- {proj['title']}: {proj['description']}\n"
        
    jd_section = ""
    if job_description.strip():
        jd_section = f"\nJob Description Context:\n{job_description}\n"

    prompt = f"""
You are an expert career strategist. Create a structured LinkedIn search and networking guide for me.

My Profile:
Target Roles: {', '.join(profile.get('target_roles', []))}
Target Industries: {', '.join(profile.get('target_industries', []))}
Location: {profile.get('location')} (Open to remote: {profile.get('open_to_remote')})

My Projects (use these for specific note templates):
{projects_block}
{jd_section}

Instructions:
1. Provide 5 specific target job titles to search for (people who can hire or refer).
2. Provide 5 specific company names or types in my domain.
3. Provide 5 ready-to-use LinkedIn People Search queries (boolean style). Make them specific enough to paste directly.
4. Provide networking strategies for 3 personas: "Recruiter", "Hiring Manager", and "Peer Engineer".
5. For each persona, provide a specific reason WHY to target them.
6. For each persona, provide a LinkedIn connection note template.
   - The note MUST be under 280 characters (LinkedIn's hard limit).
   - Use {{name}} as a placeholder for the person's name.
   - Reference something concrete from my real projects.
"""
    
    prompt += """
Output ONLY valid JSON, no preamble, no markdown fences. Here is the exact schema:
{
  "target_titles": ["Title 1", "Title 2", "Title 3", "Title 4", "Title 5"],
  "target_companies": ["Company 1", "Company 2", "Company 3", "Company 4", "Company 5"],
  "search_queries": ["Query 1", "Query 2", "Query 3", "Query 4", "Query 5"],
  "people_to_target": [
    {
      "persona": "Recruiter",
      "why": "Reason here...",
      "note_template": "Hi {name}, I saw..."
    },
    {
      "persona": "Hiring Manager",
      "why": "Reason here...",
      "note_template": "Hi {name}, I saw..."
    },
    {
      "persona": "Peer Engineer",
      "why": "Reason here...",
      "note_template": "Hi {name}, I saw..."
    }
  ]
}
"""
    return prompt
