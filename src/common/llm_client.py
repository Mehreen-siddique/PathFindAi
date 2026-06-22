"""
LLM Client wrapper for PathFindAI.
Provides a singleton pattern for the Gemini API client.
"""
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

_client_configured = False

def get_client():
    """
    Configures the Gemini client on first call.
    
    Returns:
        None: Since genai module is configured globally.
        
    Raises:
        EnvironmentError: If GEMINI_API_KEY is missing.
    """
    global _client_configured
    if not _client_configured:
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise EnvironmentError(
                "GEMINI_API_KEY is not set. Please create a .env file from .env.example "
                "and add your Gemini API key."
            )
        genai.configure(api_key=api_key)
        _client_configured = True
    return None

def call_gemini(prompt: str, model: str = "gemini-1.5-flash", max_tokens: int = 1500, system: str = None) -> str:
    """
    Sends a prompt to the Gemini API and returns the text response.
    
    Args:
        prompt (str): The user prompt.
        model (str): The Gemini model to use. Defaults to "gemini-1.5-flash".
        max_tokens (int): Max output tokens.
        system (str, optional): System instruction for the model.
        
    Returns:
        str: The joined text response from the model.
        
    Raises:
        RuntimeError: If the API call fails.
    """
    get_client()
    try:
        generation_config = genai.types.GenerationConfig(
            max_output_tokens=max_tokens
        )
        # Using system_instruction in GenerativeModel
        if system:
            generative_model = genai.GenerativeModel(
                model_name=model,
                system_instruction=system
            )
        else:
            generative_model = genai.GenerativeModel(model_name=model)
            
        response = generative_model.generate_content(
            prompt,
            generation_config=generation_config
        )
        return response.text
    except Exception as e:
        raise RuntimeError(f"Failed to generate response from Gemini API: {str(e)}") from e
