"""
prompts/image_prompt.py
========================
2-step system:
Step 1: Groq se topic ka deep research/analysis lo (key facts, features, achievements)
Step 2: Un facts se expert infographic image prompt banao
"""


def get_topic_research_prompt(topic: str) -> str:
    """
    Step 1: Groq se topic ke baare mein top 5-6 most impressive facts/features lo.
    """
    return f"""You are a research expert. For the topic "{topic}", identify the 5-6 most impressive, 
cutting-edge, and mind-blowing facts, features, capabilities, or achievements.

These should be the things that make people say "WOW" — the hottest, most viral-worthy points.

Return ONLY a JSON array like this:
[
  "Key point 1 - short and punchy",
  "Key point 2 - short and punchy",
  "Key point 3 - short and punchy",
  "Key point 4 - short and punchy",
  "Key point 5 - short and punchy"
]

No explanation, just the JSON array."""


def get_infographic_prompt(topic: str, key_points: list) -> str:
    """
    Step 2: Key points se professional infographic image prompt banao.

    Args:
        topic     : Post ka topic
        key_points: List of impressive facts about the topic

    Returns:
        str: Detailed image generation prompt
    """
    points_text = "\n".join([f"• {p}" for p in key_points])

    return f"""Create a detailed image generation prompt for a stunning professional infographic about "{topic}".

The infographic must visually showcase these key points:
{points_text}

Requirements for the prompt you write:
- Style: Modern tech infographic, similar to top LinkedIn viral posts
- Layout: Clean grid or vertical layout with distinct sections for each point
- Each point shown as a visual card/badge with icon and short text
- Color scheme: Deep navy blue + electric cyan + white text (professional tech look)
- Typography: Bold headers, clean sans-serif fonts
- Central focal element: A glowing icon or logo representing {topic}
- Background: Dark gradient (navy to dark purple)
- Mood: Cutting-edge, innovative, impressive, futuristic
- Quality: Ultra HD, sharp, 8K resolution, professional design
- DO NOT include: watermarks, blurry elements, stock photo people

Write ONLY the image generation prompt. No explanation. Make it vivid and detailed (150-180 words)."""
