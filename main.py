from pytubefix import YouTube
 
url = input("Enter the URL of the video you want to download: ")
 
try:
  yt = YouTube(url)
  print(f"Downloading: {yt.title}...")
 
  # gets the highest resolution or to any other avaliable video stream
  stream = yt.streams.get_highest_resolution() or yt.streams.filter(only_video=True).first()
 
  # downloads the video to the current directory
  stream.download()
  print("Download complete! Check your current directory for the video. ")
 
except Exception as e:
  print(f"Download Failed!!! Error: {e}")
