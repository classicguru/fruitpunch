import os
import threading
import customtkinter as ctk
from pytubefix import YouTube

app = ctk.CTk()
app.title("YouTube Downloader")
app.geometry("460x260")

url_box = ctk.CTkEntry(app, placeholder_text="Paste YouTube URL here...", width=380)
url_box.pack(pady=(25, 10))

choice_selector = ctk.CTkSegmentedButton(app, values=["Video", "Audio"])
choice_selector.set("Video")
choice_selector.pack(pady=10)

status_label = ctk.CTkLabel(app, text="Ready to download", text_color="gray")
status_label.pack(pady=10)

def update_status(message, color="white"):
    app.after(0, lambda: status_label.configure(text=message, text_color=color))

def run_download():
    url = url_box.get().strip()
    choice = choice_selector.get()

    if not url:
        update_status("Please enter a valid URL.", "red")
        return

    app.after(0, lambda: download_btn.configure(state="disabled"))
    update_status("Fetching video info...", "yellow")

    try:
        yt = YouTube(url)
        # Save directly to the user's default Downloads folder
        download_folder = os.path.join(os.path.expanduser("~"), "Downloads")

        if choice == "Video":
            update_status(f"Downloading video: {yt.title[:30]}...", "cyan")
            stream = yt.streams.get_highest_resolution()
            stream.download(output_path=download_folder)
        else:
            update_status(f"Downloading audio: {yt.title[:30]}...", "cyan")
            stream = yt.streams.get_audio_only()
            out_file = stream.download(output_path=download_folder)
            
            # Rename from default .m4a/.webm to .mp3
            base, _ = os.path.splitext(out_file)
            new_file = base + ".mp3"
            if os.path.exists(new_file):
                os.remove(new_file)
            os.rename(out_file, new_file)

        update_status("Download complete! Saved to Downloads.", "green")
        app.after(0, lambda: url_box.delete(0, "end"))

    except Exception as e:
        update_status(f"Error: {str(e)[:45]}", "red")

    finally:
        # Always re-enable the button whether it succeeds or fails
        app.after(0, lambda: download_btn.configure(state="normal"))

def start_thread():
    threading.Thread(target=run_download, daemon=True).start()

download_btn = ctk.CTkButton(app, text="Download", command=start_thread)
download_btn.pack(pady=10)

app.mainloop()
