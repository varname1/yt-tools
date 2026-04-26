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

3.  **Install the required Python libraries**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Make the script executable**:
    ```bash
    chmod +x download_transcript.py
    ```

2.  **Run the script** with a YouTube video URL or playlist URL as an argument:
    ```bash
    ./download_transcript.py "YOUR_YOUTUBE_URL"
    ```
    Replace `"YOUR_YOUTUBE_URL"` with the actual URL of the YouTube video, live stream, or playlist you want to download transcripts from. The script supports:
    *   **Standard video URLs**: (e.g., `youtube.com/watch?v=...`)
    *   **Shortened video URLs**: (e.g., `youtu.be/...`)
    *   **Live stream URLs**: (e.g., `youtube.com/live/...`)
    *   **Playlist URLs**: (e.g., `youtube.com/playlist?list=...`)

## Output

Transcripts are saved in the `transcripts/` directory.

*   **For single video URLs**: The transcript will be saved directly into `transcripts/` as `[VIDEO_ID]_transcript.txt` (e.g., `transcripts/dQw4w9WgXcQ_transcript.txt`).
*   **For playlist URLs**: A new subdirectory will be created within `transcripts/` named after the playlist (e.g., `transcripts/My Awesome Playlist/`). Each video's transcript within that playlist will then be saved inside this dedicated folder as `[VIDEO_ID]_transcript.txt`.

## Examples

```bash
# Standard YouTube video
./download_transcript.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# YouTube live stream
./download_transcript.py "https://www.youtube.com/live/your_live_stream_id"

# YouTube playlist
./download_transcript.py "https://www.youtube.com/playlist?list=PLa-ohdLO29_Y2FeT24w-c9nA_AH84MIpp"
```
