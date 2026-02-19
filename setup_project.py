import os
import requests
import zipfile
import io

def create_structure():
    dirs = [
        "assets/fonts",
        "assets/images",
        "assets/audio",
        "output",
        "src"
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
        print(f"Created directory: {d}")

def download_font():
    fonts = {
        "HindSiliguri-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/hindsiliguri/HindSiliguri-Regular.ttf",
        "HindSiliguri-Bold.ttf": "https://github.com/google/fonts/raw/main/ofl/hindsiliguri/HindSiliguri-Bold.ttf"
    }
    
    for font_name, url in fonts.items():
        print(f"Downloading {font_name} from {url}...")
        try:
            response = requests.get(url)
            response.raise_for_status()
            with open(os.path.join("assets/fonts", font_name), "wb") as f:
                f.write(response.content)
            print(f"Downloaded {font_name}")
        except Exception as e:
            print(f"Failed to download {font_name}: {e}")

if __name__ == "__main__":
    create_structure()
    download_font()
