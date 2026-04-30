import yt_dlp

def download_video(video_url):
    
    ydl_opts = {
        'format': 'best',  
        'outtmpl': '%(title)s.%(ext)s',  
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("Fetching video information...")
            ydl.download([video_url])
            print("\nDownload completed successfully!")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    link = input("Enter the YouTube video URL: ")
    download_video(link)