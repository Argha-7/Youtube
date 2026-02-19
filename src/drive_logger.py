import os
import googleapiclient.discovery
import config # type: ignore
from upload import get_authenticated_service

def log_to_drive(date_str, title, description):
    """
    Creates a text file on Google Drive with the video metadata.
    """
    try:
        credentials = get_authenticated_service()
        drive_service = googleapiclient.discovery.build("drive", "v3", credentials=credentials)
        
        from googleapiclient.http import MediaInMemoryUpload
        
        file_content = f"Date: {date_str}\n\nTitle: {title}\n\nDescription:\n{description}"
        file_metadata = {
            'name': f'Horoscope_Log_{date_str}.txt',
            'mimeType': 'text/plain'
        }
        
        media = MediaInMemoryUpload(file_content.encode('utf-8'), mimetype='text/plain')
        
        file = drive_service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id'
        ).execute()
        
        print(f"Metadata logged to Google Drive. File ID: {file.get('id')}")
        return file.get('id')

    except Exception as e:
        print(f"Failed to log to Google Drive: {e}")
        return None

def upload_video_to_drive(date_str, video_path):
    """
    Uploads the generated video file to Google Drive.
    """
    try:
        if not os.path.exists(video_path):
            print(f"Video file not found at {video_path}")
            return None

        credentials = get_authenticated_service()
        drive_service = googleapiclient.discovery.build("drive", "v3", credentials=credentials)
        
        from googleapiclient.http import MediaFileUpload
        
        file_metadata = {
            'name': f'Horoscope_Video_{date_str}.mp4',
            'mimeType': 'video/mp4'
        }
        
        media = MediaFileUpload(video_path, mimetype='video/mp4', resumable=True)
        
        file = drive_service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id'
        ).execute()
        
        print(f"Video uploaded to Google Drive. File ID: {file.get('id')}")
        return file.get('id')

    except Exception as e:
        print(f"Failed to upload video to Google Drive: {e}")
        return None

if __name__ == "__main__":
    # Test
    # log_to_drive("19-02-2026", "Test Title", "Test Description")
    # upload_video_to_drive("19-02-2026", "output/horoscope_19-02-2026.mp4")
    pass
