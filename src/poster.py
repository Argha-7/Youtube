import os
import config # type: ignore
from html2image import Html2Image

def generate_poster(date_str, horoscope_data):
    # Paths
    template_path = os.path.join(config.BASE_DIR, "template.html")
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    # Prepare Content HTML
    content_area_html = ""
    for sign, body in horoscope_data.items():
        emoji = config.ZODIAC_EMOJIS.get(sign, "")
        content_area_html += f"""
        <div class="horoscope-card">
            <span class="zodiac-icon">{emoji}</span>
            <div class="prediction"><span class="sign-name">{sign}:</span> {body}</div>
        </div>
        """

    # Illustration logic
    illus_path = os.path.join(config.IMAGE_DIR, "spiritual.png")
    display_illus = "display: block;" if os.path.exists(illus_path) else "display: none;"
    
    # Replace absolute path for browser
    absolute_illus_path = "file:///" + illus_path.replace("\\", "/")

    # Fill Template
    html_content = template
    html_content = html_content.replace("{{DATE}}", date_str)
    html_content = html_content.replace("{{CONTENT}}", content_area_html)
    html_content = html_content.replace("{{ILLUSTRATION_PATH}}", absolute_illus_path)
    html_content = html_content.replace("{{DISPLAY_ILLUS}}", display_illus)

    # Save temporary HTML (optional, but good for debugging)
    temp_html_path = os.path.join(config.OUTPUT_DIR, "temp_poster.html")
    with open(temp_html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Convert to Image
    # 9:16 ratio: 1080x1920
    hti = Html2Image(output_path=config.OUTPUT_DIR)
    
    output_filename = "todays_horoscope.png"
    hti.screenshot(html_str=html_content, save_as=output_filename, size=(1080, 1920))
    
    output_path = os.path.join(config.OUTPUT_DIR, output_filename)
    print(f"Poster generated via HTML at {output_path}")
    return output_path

if __name__ == "__main__":
    # Test Data
    test_data = {
        "মেষ": "কাজের গতি বাড়বে। নতুন সুযোগ আসতে পারে।",
        "বৃষ": "অর্থলাভের যোগ। খরচে একটু সংযম রাখুন।",
        "মিথুন": "যোগাযোগে লাভ। পুরনো বন্ধুর সাহায্য পাবেন।",
        "কর্কট": "পরিবারের সুখ খবর। মানসিক শান্তি বাড়বে।",
        "সিংহ": "সম্মান ও আত্মবিশ্বাস বৃদ্ধি। নেতৃত্বের সুযোগ।",
        "কন্যা": "কাজে মনোযোগ দিন। ছোট ভুল এড়িয়ে চলুন।",
        "তুলা": "সম্পর্কের ভারসাম্য রাখুন। কথা ভেবে বলুন।",
        "বৃশ্চিক": "চাপ কমবে। আটকে থাকা কাজ এগোবে।",
        "ধনু": "যাত্রা/নতুন পরিকল্পনা শুভ। ভাগ্য সহায়।",
        "মকর": "পরিশ্রমের ফল মিলবে। ধৈর্য ধরুন।",
        "কুম্ভ": "নতুন দায়িত্ব বা প্রমোশনের ইঙ্গিত।",
        "মীন": "শুভ যোগ। অনুভূতিতে সংযম রাখলে লাভ।"
    }
    generate_poster("১৯ ফেব্রুয়ারী ২০২৬", test_data)
