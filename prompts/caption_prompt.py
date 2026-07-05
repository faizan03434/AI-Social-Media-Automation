"""
prompts/caption_prompt.py
==========================
OpenAI ko diya jane wala prompt yahan define hota hai.
Topic dene par yeh prompt caption aur hashtags generate karta hai.
"""


def get_caption_prompt(topic: str, platform: str) -> str:
    """
    Topic aur platform ke hisaab se prompt banata hai.

    Args:
        topic   : Jis cheez par post banana hai (e.g. "Python programming")
        platform: "Facebook" ya "LinkedIn"

    Returns:
        str: Ready-made prompt string jo OpenAI ko bhejna hai
    """
    tone = "friendly and engaging" if platform.lower() == "facebook" else "professional and insightful"

    prompt = f"""
You are a social media content expert.

Write a {tone} social media post for {platform} about the topic: "{topic}".

Requirements:
- Caption: 3-5 sentences, compelling and relevant.
- Hashtags: 10 relevant hashtags at the end.
- Call to action at the end of the caption.
- Do NOT use emojis excessively.

Return the output in this exact JSON format:
{{
  "caption": "Your caption here...",
  "hashtags": "#tag1 #tag2 #tag3 ..."
}}
"""
    return prompt.strip()
