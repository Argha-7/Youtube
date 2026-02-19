import os
import pickle
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
from google.auth.transport.requests import Request
import config # type: ignore

import base64

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/drive.file"
]
CLIENT_SECRETS_FILE = os.path.join(config.PROJECT_ROOT, "client_secret.json")
TOKEN_PICKLE_FILE = os.path.join(config.PROJECT_ROOT, "token.pickle")

def restore_secrets():
    """Restores secret files from environment variables for GitHub Actions."""
    # Restore client_secret.json
    secret_json = os.environ.get("YOUTUBE_CLIENT_SECRET_JSON")
    if secret_json and not os.path.exists(CLIENT_SECRETS_FILE):
        with open(CLIENT_SECRETS_FILE, "w") as f:
            f.write(secret_json)
        print("Restored client_secret.json from environment variable.")

    # Restore token.pickle (base64 encoded)
    token_b64 = os.environ.get("YOUTUBE_TOKEN_PICKLE_B64")
    if token_b64 and not os.path.exists(TOKEN_PICKLE_FILE):
        with open(TOKEN_PICKLE_FILE, "wb") as f:
            f.write(base64.b64decode(token_b64))
        print("Restored token.pickle from environment variable.")

def get_authenticated_service():
    restore_secrets()
    credentials = None
    if os.path.exists(TOKEN_PICKLE_FILE):
        with open(TOKEN_PICKLE_FILE, 'rb') as token:
            credentials = pickle.load(token)
    
    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            # Flexible client_secret lookup
            actual_secret_path = CLIENT_SECRETS_FILE
            if not os.path.exists(actual_secret_path):
                # Search in src or current dir for anything with 'client_secret'
                search_paths = [config.PROJECT_ROOT, os.path.join(config.PROJECT_ROOT, "src")]
                for p in search_paths:
                    if os.path.exists(p):
                        files = [f for f in os.listdir(p) if "client_secret" in f.lower() and f.endswith(".json")]
                        if files:
                            actual_secret_path = os.path.join(p, files[0])
                            break
            
            if not os.path.exists(actual_secret_path):
                raise FileNotFoundError(f"Client Secrets file not found. Please ensure a .json file with 'client_secret' in its name is in the project root or 'src' folder.")
                
            flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
                actual_secret_path, SCOPES)
            credentials = flow.run_local_server(port=0)
            
        with open(TOKEN_PICKLE_FILE, 'wb') as token:
            pickle.dump(credentials, token)

    return credentials

def get_youtube_service():
    credentials = get_authenticated_service()
    return googleapiclient.discovery.build("youtube", "v3", credentials=credentials)

def upload_video(file, title, description, category_id="22", privacy_status="private"):
    youtube = get_youtube_service()

    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": ["horoscope", "bengali", "daily horoscope", "shorts"],
            "categoryId": category_id
        },
        "status": {
            "privacyStatus": privacy_status,
            "selfDeclaredMadeForKids": False,
        }
    }

    media = googleapiclient.http.MediaFileUpload(file, chunksize=-1, resumable=True)

    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Uploaded {int(status.progress() * 100)}%")

    print(f"Upload Complete! Video ID: {response.get('id')}")
    return response

if __name__ == "__main__":
    # Test upload (requires valid client_secret.json and video file)
    video_path = os.path.join(config.OUTPUT_DIR, "todays_horoscope.mp4")
    if os.path.exists(video_path):
        try:
            upload_video(video_path, "Test Upload", "This is a test upload.")
        except Exception as e:
            print(f"Upload failed: {e}")
    else:
        print("Video file not found for upload test.")
