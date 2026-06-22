"""
JSON parsing utilities for LLM outputs.
Strips markdown fences and safely parses JSON content.
"""
import json
import re

def safe_json_parse(raw_text: str) -> dict | list:
    """
    Safely parse JSON from LLM output, stripping markdown fences if present.
    
    Args:
        raw_text (str): The raw text response from the LLM.
        
    Returns:
        dict | list: The parsed JSON object or array.
        
    Raises:
        ValueError: If JSON cannot be parsed, includes the first 600 chars of raw_text for debugging.
    """
    text = raw_text.strip()
    
    # Try to strip ```json ... ``` or ``` ... ``` fences
    fence_pattern = re.compile(r'```(?:json)?\s*(.*?)\s*```', re.DOTALL)
    match = fence_pattern.search(text)
    
    if match:
        text = match.group(1).strip()
    else:
        # If no fence is found and it doesn't start with { or [, try to extract using regex
        if not (text.startswith('{') or text.startswith('[')):
            json_match = re.search(r'(\{.*\}|\[.*\])', text, re.DOTALL)
            if json_match:
                text = json_match.group(1).strip()
                
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        debug_text = raw_text[:600]
        raise ValueError(
            f"Failed to parse JSON. Error: {str(e)}.\n"
            f"Raw LLM output preview: {debug_text}"
        ) from e
