import base64
import os

def encode_token():
    token_path = "token.pickle"
    if os.path.exists(token_path):
        with open(token_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            print("--- COPY THE BOX BELOW ---")
            print(encoded)
            print("--- COPY UNTIL HERE ---")
            print("\nPaste this as 'YOUTUBE_TOKEN_PICKLE_B64' in your GitHub Actions secrets.")
    else:
        print("Error: token.pickle not found. Please run the script locally first to generate it.")

if __name__ == "__main__":
    encode_token()
