"""
ai/text_generator.py
=====================
Groq API (Llama 3.3) se caption aur hashtags generate karta hai.
Groq bilkul free hai aur Pakistan mein bhi kaam karta hai.
"""

import json
from groq import Groq
from config import GROQ_API_KEY, GROQ_TEXT_MODEL
from prompts.caption_prompt import get_caption_prompt
from utils.logger import get_logger

logger = get_logger("TextGenerator")

# Groq client initialize karo
client = Groq(api_key=GROQ_API_KEY)


def generate_caption_and_hashtags(topic: str, platform: str) -> dict:
    """
    Topic aur platform ke liye caption aur hashtags generate karta hai.

    Args:
        topic   : Post ka topic
        platform: "Facebook" ya "LinkedIn"

    Returns:
        dict: {"caption": "...", "hashtags": "..."}
    """
    logger.info(f"Generating caption for topic: '{topic}' | Platform: {platform}")

    prompt = get_caption_prompt(topic, platform)

    try:
        response = client.chat.completions.create(
            model=GROQ_TEXT_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional social media content creator. Always respond with valid JSON only.",
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.8,
            max_tokens=600,
        )

        raw = response.choices[0].message.content.strip()

        # Clean karo agar ```json wrapper ho
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
            raw = raw.strip()

        data = json.loads(raw)
        logger.info("Caption generated successfully.")
        return data

    except json.JSONDecodeError as e:
        logger.error(f"JSON parse error: {e} | Raw: {raw[:200]}")
        raise
    except Exception as e:
        logger.error(f"Groq API error: {e}")
        raise
