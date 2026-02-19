import os
import sys
import random
from datetime import datetime

# Set encoding to UTF-8 for console emojis and Bengali text
if sys.stdout.encoding != 'UTF-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        # Fallback for older python versions if needed
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import config # type: ignore
from poster import generate_poster
from video import create_video
from upload import upload_video
from drive_logger import log_to_drive, upload_video_to_drive

from ai_generator import get_real_horoscope_content

def get_horoscope_content():
    print("🤖 Generating content via Groq AI...")
    ai_data = get_real_horoscope_content()
    
    if ai_data:
        # Save metadata for later use in upload
        config.CURRENT_METADATA = ai_data.get("metadata", {})
        return ai_data.get("horoscopes", {})
    
    print("⚠️ AI generation failed. Using fallback random content.")
    # Fallback to random phrases if AI fails or key is missing
    phrases = [
        "আজকের দিনটি আপনার জন্য শুভ।",
        "কাজে মন দিন, সাফল্য আসবে।",
        "বন্ধুর সাথে দেখা হতে পারে।",
        "শরীরের যত্ন নিন।",
        "অর্থনৈতিক লাভ হওয়ার সম্ভাবনা।",
        "পুরানো সমস্যা মিটে যাবে।",
        "পারিবারিক শান্তি বজায় থাকবে।",
        "ভ্রমণের যোগ আছে।",
        "নতুন কিছু শেখার সুযোগ পাবেন।",
        "ধৈর্য ধরুন, ভালো সময় আসছে।",
        "ব্যবসায় লাভ হবে।",
        "প্রেমের সম্পর্কে উন্নতি হবে।"
    ]
    
    data = {}
    for sign in config.ZODIAC_SIGNS:
        data[sign] = random.choice(phrases)
    return data

def main():
    print("--- 🌞 Starting Bengali Horoscope Automation 🌞 ---")
    
    # 1. Get Date and Timestamp
    now = datetime.now()
    today_str = now.strftime("%d-%m-%Y")
    timestamp_str = now.strftime("%d-%m-%Y_%H-%M")
    # Bengali Numeral Conversion (Optional, keeping simple for now)
    
    # 2. Get Content
    print("Fetching horoscope content...")
    horoscope_data = get_horoscope_content()
    
    # 3. Generate Poster
    print("Generating poster...")
    poster_path = generate_poster(today_str, horoscope_data)
    
    # 4. Generate Video
    print("Generating video...")
    video_path = os.path.join(config.OUTPUT_DIR, f"horoscope_{timestamp_str}.mp4")
    create_video(poster_path, video_path)
    
    # 5. Get Metadata for Logging & Upload
    meta = getattr(config, 'CURRENT_METADATA', {})
    title = meta.get("title", f"🌞 আজকের রাশিফল | {today_str} | Daily Bengali Horoscope #shorts")
    description = meta.get("description", "Daily Bengali Rashifal.\n\n" + "\n".join([f"{k}: {v}" for k,v in horoscope_data.items()]) + "\n\n#horoscope #bengali #rashifal")

    # 6. Log Metadata & Video to Google Drive
    print("Backing up to Google Drive...")
    log_to_drive(timestamp_str, title, description)
    upload_video_to_drive(timestamp_str, video_path)
    
    # 7. Upload to YouTube
    print("Attempting YouTube upload...")
    
    # Flexible client_secret check
    has_secret = os.path.exists("client_secret.json")
    if not has_secret:
        # Check src folder
        src_path = os.path.join(config.PROJECT_ROOT, "src")
        if os.path.exists(src_path):
            files = [f for f in os.listdir(src_path) if "client_secret" in f.lower() and f.endswith(".json")]
            if files:
                has_secret = True

    if has_secret:
        try:
            upload_video(video_path, title, description)
        except Exception as e:
            print(f"Upload failed: {e}")
    else:
        print("⚠️ Client secret file not found. Skipping upload.")
        print(f"Video is ready at: {video_path}")

if __name__ == "__main__":
    main()
