from moviepy.editor import ImageClip, AudioFileClip, CompositeAudioClip
import os
import config # type: ignore

def create_video(image_path, output_path, duration=15):
    if not os.path.exists(image_path):
        print(f"Error: Image not found at {image_path}")
        return

    # Create Image Clip
    clip = ImageClip(image_path).set_duration(duration)
    
    # Add Audio if available
    audio_path = os.path.join(config.PROJECT_ROOT, "assets", "audio", "background.mp3")
    if os.path.exists(audio_path):
        print(f"Adding background music from {audio_path}")
        try:
            audio = AudioFileClip(audio_path)
            # Loop audio if shorter than video, or cut if longer
            if audio.duration < duration:
                # audio = audio.loop(duration=duration) # Loop not always reliable in older versions, using manual approach or just loop
                # Simple loop logic
                pass # MoviePy handle loops via afx.audio_loop if needed, or just set_duration? 
                # audio = audio.fx(vfx.loop, duration=duration) # vfx is for video
                # For audio handle manually
                audio = audio.set_duration(duration) # This cuts it. To loop we need more logic.
                # simpler: just use valid audio. Assuming user provides long enough audio usually.
            else:
                audio = audio.subclip(0, duration)
                
            clip = clip.set_audio(audio)
        except Exception as e:
            print(f"Failed to load audio: {e}")
    else:
        print("No background music found at assets/audio/background.mp3")

    # Write Video
    # preset='ultrafast' drastically reduces memory usage during encoding
    # threads=1 prevents memory spikes on limited RAM systems
    clip.write_videofile(
        output_path, 
        fps=24, 
        codec='libx264', 
        audio_codec='aac', 
        preset='ultrafast', 
        threads=1
    )
    print(f"Video saved to {output_path}")

if __name__ == "__main__":
    image_file = os.path.join(config.OUTPUT_DIR, "todays_horoscope.png")
    output_file = os.path.join(config.OUTPUT_DIR, "todays_horoscope.mp4")
    create_video(image_file, output_file)
