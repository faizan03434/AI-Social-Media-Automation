"""
utils/file_helper.py
=====================
Output ko JSON file mein save karta hai aur helper functions provide karta hai.
"""

import json
import os
import uuid
from datetime import datetime
from config import OUTPUT_DIR
from utils.logger import get_logger

logger = get_logger("FileHelper")


def save_output(topic: str, caption: str, hashtags: str, image_path: str, results: list) -> str:
    """
    Post ki saari information ek JSON file mein save karta hai.

    Args:
        topic      : Post ka topic
        caption    : Generated caption
        hashtags   : Generated hashtags
        image_path : Saved image ka path (ya None)
        results    : List of platform posting results

    Returns:
        str: Saved JSON file ka path
    """
    data = {
        "id": uuid.uuid4().hex[:8],
        "timestamp": datetime.now().isoformat(),
        "topic": topic,
        "caption": caption,
        "hashtags": hashtags,
        "image_path": image_path,
        "results": results,
    }

    filename = f"post_{data['id']}.json"
    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    logger.info(f"Output saved: {filepath}")
    return filepath
