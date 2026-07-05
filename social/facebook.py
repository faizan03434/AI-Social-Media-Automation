"""
social/facebook.py
===================
Facebook Graph API ke through post publish karta hai.
User Access Token use karta hai — Page Access Token ki zarurat nahi.

API Docs: https://developers.facebook.com/docs/graph-api
"""

import requests
from config import FACEBOOK_ACCESS_TOKEN, FACEBOOK_PAGE_ID
from utils.logger import get_logger

logger = get_logger("Facebook")

GRAPH_API_VERSION = "v19.0"
BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"


def post_to_facebook(caption: str, hashtags: str, image_path: str = None) -> dict:
    """
    Facebook par post karta hai — text only ya image ke saath.

    Args:
        caption    : Post ka caption
        hashtags   : Hashtags string
        image_path : Local image path (optional)

    Returns:
        dict: Result with success status
    """
    full_text = f"{caption}\n\n{hashtags}"

    if image_path:
        return _post_with_image(full_text, image_path)
    else:
        return _post_text_only(full_text)


def _post_text_only(message: str) -> dict:
    """Page feed mein text post karta hai."""
    url = f"{BASE_URL}/{FACEBOOK_PAGE_ID}/feed"
    logger.info(f"Posting text to Facebook Page ID: {FACEBOOK_PAGE_ID}")

    response = requests.post(
        url,
        data={
            "message": message,
            "access_token": FACEBOOK_ACCESS_TOKEN,
        },
        timeout=30,
    )
    return _handle_response(response, "Facebook (text)")


def _post_with_image(message: str, image_path: str) -> dict:
    """Image ke saath post karta hai."""
    url = f"{BASE_URL}/{FACEBOOK_PAGE_ID}/photos"
    logger.info(f"Posting image to Facebook Page ID: {FACEBOOK_PAGE_ID}")

    try:
        with open(image_path, "rb") as img_file:
            response = requests.post(
                url,
                data={
                    "message": message,
                    "access_token": FACEBOOK_ACCESS_TOKEN,
                },
                files={"source": img_file},
                timeout=45,
            )
        return _handle_response(response, "Facebook (image)")
    except FileNotFoundError:
        logger.error(f"Image file not found: {image_path}")
        # Fallback: text only post karo
        logger.info("Falling back to text-only post")
        return _post_text_only(message)


def _handle_response(response: requests.Response, label: str) -> dict:
    """API response process karta hai."""
    try:
        result = response.json()
    except Exception:
        result = {"raw": response.text}

    if response.status_code in (200, 201) and "id" in result:
        post_id = result.get("id", "N/A")
        logger.info(f"{label} post successful! Post ID: {post_id}")
        return {"success": True, "post_id": post_id, "platform": "Facebook"}
    else:
        error_msg = result.get("error", {}).get("message", str(result))
        logger.error(f"{label} failed: {error_msg}")
        return {"success": False, "error": error_msg, "platform": "Facebook"}
