import os

# Base Directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)

# Directories
FONT_DIR = os.path.join(PROJECT_ROOT, "assets", "fonts")
IMAGE_DIR = os.path.join(PROJECT_ROOT, "assets", "images")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

# AI Settings
# Prioritize environment variables for GitHub Actions
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY_HERE")
CURRENT_METADATA = {} # Holds AI-generated titles/descriptions

# Fonts
# We will look for these fonts in the FONT_DIR
FONT_BOLD = "HindSiliguri-Bold.ttf"
FONT_REGULAR = "HindSiliguri-Regular.ttf"

# Poster Dimensions (9:16)
POSTER_WIDTH = 1080
POSTER_HEIGHT = 1920

# Colors
COLOR_YELLOW = (255, 230, 0)
COLOR_ORANGE = (255, 140, 0)
COLOR_PURPLE = (128, 0, 128)
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)

# Zodiac Signs in Bengali
ZODIAC_SIGNS = [
    "মেষ", "বৃষ", "মিথুন", "কর্কট", "সিংহ", "কন্যা",
    "তুলা", "বৃশ্চিক", "ধনু", "মকর", "কুম্ভ", "মীন"
]

# Zodiac Emojis
ZODIAC_EMOJIS = {
    "মেষ": "♈",
    "বৃষ": "♉",
    "মিথুন": "♊",
    "কর্কট": "♋",
    "সিংহ": "♌",
    "কন্যা": "♍",
    "তুলা": "♎",
    "বৃশ্চিক": "♏",
    "ধনু": "♐",
    "মকর": "♑",
    "কুম্ভ": "♒",
    "মীন": "♓"
}
