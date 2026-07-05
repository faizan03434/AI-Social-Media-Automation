"""
app.py - Main Entry Point
==========================
AI Social Media Content Automation
Platforms: LinkedIn

Run: python app.py
"""

from colorama import Fore, Style, init
from ai.text_generator import generate_caption_and_hashtags
from ai.image_generator import generate_and_save_image
from social.linkedin import post_to_linkedin
from utils.file_helper import save_output
from utils.logger import get_logger

init(autoreset=True)
logger = get_logger("App")


def print_banner():
    print(Fore.CYAN + """
╔══════════════════════════════════════════════════════════╗
║        AI Social Media Content Automation                ║
║        Powered by Groq LLaMA 3.3  |  LinkedIn           ║
╚══════════════════════════════════════════════════════════╝
""" + Style.RESET_ALL)


def get_user_input():
    print(Fore.YELLOW + "\n─── Step 1: Enter your topic ─────────────────────────────")
    topic = input(Fore.WHITE + "  📝 Topic: ").strip()
    if not topic:
        raise ValueError("Topic cannot be empty.")

    print(Fore.YELLOW + "\n─── Step 2: Generate Image? ───────────────────────────────")
    img_choice = input(Fore.WHITE + "  🖼  Generate infographic image? (y/n): ").strip().lower()
    generate_image = img_choice == "y"

    return topic, generate_image


def run():
    print_banner()

    try:
        topic, generate_image = get_user_input()
    except ValueError as e:
        logger.error(str(e))
        return

    image_path = None
    results = []

    # ── 1. Generate Caption & Hashtags ────────────────────
    print(Fore.CYAN + f"\n⏳ Generating caption for '{topic}'...")
    try:
        content = generate_caption_and_hashtags(topic, "LinkedIn")
        caption  = content.get("caption", "")
        hashtags = content.get("hashtags", "")
        print(Fore.GREEN + "\n✅ Caption Generated!")
        print(Fore.WHITE + f"\n   {caption}\n   {hashtags}")
    except Exception as e:
        logger.error(f"Caption generation failed: {e}")
        print(Fore.RED + f"\n❌ Failed to generate caption: {e}")
        return

    # ── 2. Generate Image ─────────────────────────────────
    if generate_image:
        print(Fore.CYAN + f"\n⏳ Generating infographic image...")
        try:
            image_path = generate_and_save_image(topic)
            if image_path:
                print(Fore.GREEN + f"✅ Image saved: {image_path}")
            else:
                print(Fore.YELLOW + "⚠️  Image generation skipped. Continuing without image.")
        except Exception as e:
            logger.warning(f"Image generation failed: {e}")
            print(Fore.YELLOW + "⚠️  Image generation failed. Continuing without image.")
            image_path = None

    # ── 3. Publish to LinkedIn ────────────────────────────
    print(Fore.CYAN + f"\n⏳ Publishing to LinkedIn...")
    try:
        result = post_to_linkedin(caption, hashtags, image_path)
        if result.get("success"):
            print(Fore.GREEN + f"✅ Posted to LinkedIn! Post ID: {result.get('post_id')}")
        else:
            print(Fore.RED + f"❌ Failed: {result.get('error')}")
        results.append(result)
    except Exception as e:
        logger.error(f"LinkedIn posting failed: {e}")
        print(Fore.RED + f"❌ Error: {e}")
        results.append({"success": False, "platform": "LinkedIn", "error": str(e)})

    # ── 4. Save Output ────────────────────────────────────
    try:
        output_file = save_output(topic, caption, hashtags, image_path, results)
        print(Fore.CYAN + f"\n📁 Output saved: {output_file}")
    except Exception as e:
        logger.warning(f"Output save failed: {e}")

    # ── 5. Summary ────────────────────────────────────────
    print(Fore.YELLOW + "\n─── Summary ───────────────────────────────────────────────")
    for r in results:
        status = Fore.GREEN + "✅ Success" if r.get("success") else Fore.RED + "❌ Failed"
        print(f"  {r.get('platform')}: {status}")
    print(Fore.CYAN + "\n✨ Done!\n")


if __name__ == "__main__":
    run()
