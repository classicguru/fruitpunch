import threading
import customtkinter as ctk
from pytubefix import YouTube

url = input("Enter the URL of the video you want to download: ")
choice = input("Download video or audio? (v/a): ").strip().lower()

try:
    yt = YouTube(url)
    print(f"Downloading: {yt.title}...")

    if choice == 'a':
        # Gets the highest bitrate audio stream
        stream = yt.streams.filter(only_audio=True).order_by('abr').desc().first()
    else:
        # Gets the highest resolution progressive video stream
        stream = yt.streams.get_highest_resolution() or yt.streams.filter(only_video=True).first()

    # Downloads the file to the current directory
    if stream:
        file_path = stream.download()
        print(f"Download complete! Saved in {file_path}")
    else:
        print("No stream found.")

except Exception as e:
    print(f"Download Failed!!! Error: {e}")
