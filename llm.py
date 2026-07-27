from groq import Groq
from config import GROQ_API_KEY
from prompt_loader import load_system_prompt
from logger import logger

# Create the Groq client once (not per request)
client = Groq(api_key=GROQ_API_KEY)

# Optionally cache the system prompt so we don’t reload the file every time
_system_prompt = load_system_prompt()

def generate_response(user_query: str) -> str:
    """
    Generate a response from the Groq LLM given a user query.
    Returns the assistant's reply as a plain string.
    """
    logger.info("Generating response...")

    # Build the conversation messages
    messages = [
        {"role": "system", "content": _system_prompt},
        {"role": "user", "content": user_query},
    ]

    try:
        # Call Groq API
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # later move to config.py
            messages=messages,
        )

        # Extract the answer
        answer = response.choices[0].message.content

        logger.info("Response successfully generated.")
        return answer

    except Exception as e:
        # Log the error and re-raise
        logger.error(f"Groq API failed: {e}")
        raise
