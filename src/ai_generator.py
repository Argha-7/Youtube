from groq import Groq
import config # type: ignore
import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_real_horoscope_content():
    if config.GROQ_API_KEY == "YOUR_GROQ_API_KEY_HERE":
        logger.warning("Groq API Key not set. Using fallback content.")
        return None

    try:
        client = Groq(api_key=config.GROQ_API_KEY)
        
        prompt = f"""
        Generate a daily horoscope in Bengali for the following 12 zodiac signs:
        {', '.join(config.ZODIAC_SIGNS)}
        
        Requirements:
        1. Language: Bengali (Clean, professional, and poetic).
        2. Realism: Act as a real professional astrologer. Base the predictions on generic daily planetary vibes (Gochara) for the current date ({datetime.now().strftime('%d-%m-%Y')}). 
        3. Variety: DO NOT use the same sentence structure. Mix advice on professional life, emotional health, luck, and relationships.
        4. Length: Short and punchy! MAX 10-12 words per sign. Some can be shorter (e.g., 5-6 words) for impact.
        5. Variation: Each Zodiac sign must have a unique tone today.
        6. Format: Return ONLY a valid JSON object with this structure:
           {{
             "horoscopes": {{ "মেষ": "...", "বৃষ": "...", ... }},
             "metadata": {{
                "title": "A viral, catchy Bengali title with emojis",
                "description": "An SEO-friendly description with hashtags"
             }}
           }}
        6. NO markdown formatting. Just raw JSON.
        """

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a professional astrologer and social media expert who writes in Bengali. You always respond in raw JSON format."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2048,
            top_p=1,
            stream=False,
            response_format={"type": "json_object"}
        )
        
        content_text = completion.choices[0].message.content.strip()
        
        # Clean potential markdown headers if Llama adds them
        if content_text.startswith("```"):
            lines = content_text.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            content_text = "\n".join(lines).strip()
        
        try:
            data = json.loads(content_text)
            logger.info("Successfully generated horoscope content via Groq AI.")
            return data
        except json.JSONDecodeError:
            logger.error(f"Failed to parse AI response as JSON: {content_text[:200]}...")
            return None

    except Exception as e:
        logger.error(f"Error generating content via Groq: {e}")
        print(f"DEBUG ERROR: {e}")
        return None

if __name__ == "__main__":
    # Test
    content = get_real_horoscope_content()
    if content:
        print(json.dumps(content, indent=4, ensure_ascii=False))
    else:
        print("Failed to generate content.")
