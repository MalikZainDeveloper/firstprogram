from pytube import YouTube

def download_video(url, path='.'):
    try:
        yt = YouTube(url)
        print(f"Title: {yt.title}")
        print("Downloading...")
        stream = yt.streams.get_highest_resolution()
        stream.download(output_path=path)
        print("Download completed!")
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    video_url = input("Enter the YouTube video URL: ")
    download_path = input("Enter download path (leave blank for current folder): ").strip()
    
    if download_path == "":
        download_path = "."
    
    download_video(video_url, download_path)
