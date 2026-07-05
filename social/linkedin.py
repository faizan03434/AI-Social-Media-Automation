"""
social/linkedin.py
===================
LinkedIn API ke through organization page par post publish karta hai.

API Info:
  - Text Post : POST https://api.linkedin.com/v2/ugcPosts
  - Image     : Step 1: Register upload → Step 2: Upload image → Step 3: Create post
  - Docs      : https://learn.microsoft.com/en-us/linkedin/marketing/integrations/community-management/shares/ugc-post-api
"""

import requests
from config import LINKEDIN_ACCESS_TOKEN, LINKEDIN_PERSON_ID
from utils.logger import get_logger

logger = get_logger("LinkedIn")

LINKEDIN_API_BASE = "https://api.linkedin.com/v2"

HEADERS = {
    "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}",
    "Content-Type": "application/json",
    "X-Restli-Protocol-Version": "2.0.0",
}


def post_to_linkedin(caption: str, hashtags: str, image_path: str = None) -> dict:
    """
    LinkedIn organization page par post karta hai.

    Args:
        caption    : Post ka caption
        hashtags   : Hashtag string
        image_path : Local image path (optional)

    Returns:
        dict: Result with success status
    """
    full_text = f"{caption}\n\n{hashtags}"

    # Person URN use karo (personal profile)
    author = f"urn:li:person:{LINKEDIN_PERSON_ID}"

    if image_path:
        return _post_with_image(full_text, image_path, author)
    else:
        return _post_text_only(full_text, author)


def _post_text_only(text: str, author: str) -> dict:
    """Sirf text post karta hai LinkedIn par."""
    logger.info("Posting text-only to LinkedIn")

    payload = {
        "author": author,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": "NONE",
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }

    response = requests.post(
        f"{LINKEDIN_API_BASE}/ugcPosts",
        headers=HEADERS,
        json=payload,
        timeout=30,
    )

    return _handle_response(response, "LinkedIn (text only)")


def _post_with_image(text: str, image_path: str, author: str) -> dict:
    """
    3-step process:
    1. Image upload register karo
    2. Image upload karo
    3. Post create karo
    """
    logger.info(f"Posting to LinkedIn with image: {image_path}")

    # Step 1: Register upload
    register_payload = {
        "registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"],
            "owner": author,
            "serviceRelationships": [
                {
                    "relationshipType": "OWNER",
                    "identifier": "urn:li:userGeneratedContent",
                }
            ],
        }
    }

    reg_response = requests.post(
        f"{LINKEDIN_API_BASE}/assets?action=registerUpload",
        headers=HEADERS,
        json=register_payload,
        timeout=30,
    )

    if reg_response.status_code != 200:
        logger.error(f"LinkedIn image register failed: {reg_response.text}")
        return {"success": False, "error": reg_response.text, "platform": "LinkedIn"}

    reg_data = reg_response.json()
    upload_url = reg_data["value"]["uploadMechanism"][
        "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"
    ]["uploadUrl"]
    asset_id = reg_data["value"]["asset"]

    # Step 2: Upload the image
    with open(image_path, "rb") as img_file:
        upload_headers = {
            "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}",
            "Content-Type": "application/octet-stream",
        }
        upload_response = requests.put(
            upload_url, headers=upload_headers, data=img_file, timeout=30
        )

    if upload_response.status_code not in (200, 201):
        logger.error(f"LinkedIn image upload failed: {upload_response.text}")
        return {"success": False, "error": upload_response.text, "platform": "LinkedIn"}

    # Step 3: Create the post with the uploaded image
    post_payload = {
        "author": author,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": "IMAGE",
                "media": [
                    {
                        "status": "READY",
                        "description": {"text": "Post image"},
                        "media": asset_id,
                        "title": {"text": "Post"},
                    }
                ],
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }

    post_response = requests.post(
        f"{LINKEDIN_API_BASE}/ugcPosts",
        headers=HEADERS,
        json=post_payload,
        timeout=30,
    )

    return _handle_response(post_response, "LinkedIn (with image)")


def _handle_response(response: requests.Response, label: str) -> dict:
    """Response check karke result return karta hai."""
    try:
        result = response.json()
    except Exception:
        result = {"raw": response.text}

    if response.status_code in (200, 201):
        post_id = result.get("id", "N/A")
        logger.info(f"{label} post successful. Post ID: {post_id}")
        return {"success": True, "post_id": post_id, "platform": "LinkedIn"}
    else:
        logger.error(f"{label} post failed: {result}")
        return {"success": False, "error": result, "platform": "LinkedIn"}
