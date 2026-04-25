# YouTube Transcript Downloader

This tool downloads the transcript of a YouTube video, prioritizing manually provided transcripts and falling back to auto-generated subtitles if available.

## Setup

1.  **Create a virtual environment** (if you haven't already):
    ```bash
    python3 -m venv .venv
    ```

2.  **Activate the virtual environment**:
    ```bash
    source .venv/bin/activate
    ```

3.  **Install the required Python library**:
    ```bash
    pip install youtube-transcript-api
    ```

## Usage

1.  **Make the script executable**:
    ```bash
    chmod +x download_transcript.py
    ```

2.  **Run the script** with the YouTube video URL as an argument:
    ```bash
    ./download_transcript.py "YOUR_YOUTUBE_VIDEO_URL"
    ```
    Replace `"YOUR_YOUTUBE_VIDEO_URL"` with the actual URL of the YouTube video or live stream you want to download the transcript from. The script supports standard video URLs (e.g., `youtube.com/watch?v=...`), shortened URLs (e.g., `youtu.be/...`), and live stream URLs (e.g., `youtube.com/live/...`).

## Output

The transcript will be saved in a text file named `[VIDEO_ID]_transcript.txt` (e.g., `dQw4w9WgXcQ_transcript.txt`) in the same directory where you run the script.

## Examples

```bash
# Standard YouTube video
./download_transcript.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# YouTube live stream
./download_transcript.py "https://www.youtube.com/live/your_live_stream_id"
```
This will create a file named `dQw4w9WgXcQ_transcript.txt` (for the standard video) or `your_live_stream_id_transcript.txt` (for the live stream) containing the transcript of the respective video.

If no transcript (manual or auto-generated) is found, a warning message will be displayed, and no file will be created. Error messages will also be shown for unavailable videos or disabled transcripts.
