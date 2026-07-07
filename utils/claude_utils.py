import os
from typing import List, Dict

# Gemini model to use
MODEL = "gemini-2.5-flash"

def estimate_tokens(messages: List[Dict]) -> int:
    """
    Rough token estimation for messages.
    Claude uses ~4 characters per token on average.
    """
    total_chars = 0
    for msg in messages:
        total_chars += len(msg.get("content", ""))
    return max(1, int(total_chars / 4))

def get_api_key() -> str:
    """Get Anthropic API key from environment"""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY environment variable not set")
    return api_key

def format_token_count(tokens: int) -> str:
    """Format token count with K notation"""
    if tokens >= 1000:
        return f"{tokens / 1000:.1f}K"
    return str(tokens)
