"""
config.py - Configuration file
==============================
Saari settings aur API keys yahan se load hoti hain.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ─── Groq (Primary AI - Free) ─────────────────────────────
GROQ_API_KEY    = os.getenv("GROQ_API_KEY")
GROQ_TEXT_MODEL = "llama-3.3-70b-versatile"

# ─── LinkedIn ─────────────────────────────────────────────
LINKEDIN_ACCESS_TOKEN  = os.getenv("LINKEDIN_ACCESS_TOKEN")
LINKEDIN_PERSON_ID     = os.getenv("LINKEDIN_PERSON_ID")

# ─── Folder Paths ─────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "images")
LOGS_DIR   = os.path.join(BASE_DIR, "logs")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# ─── Create folders ───────────────────────────────────────
for folder in [IMAGES_DIR, LOGS_DIR, OUTPUT_DIR]:
    os.makedirs(folder, exist_ok=True)
