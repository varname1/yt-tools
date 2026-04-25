#!/usr/bin/env python3

import sys
import os
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import NoTranscriptFound, TranscriptsDisabled, VideoUnavailable

def get_video_id(url):
    """Extracts YouTube video ID from various URL formats."""
    if "youtube.com/watch?v=" in url:
        return url.split("v=")[1].split("&")[0]
    elif "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    elif "youtube.com/live/" in url:
        # Example: https://www.youtube.com/live/VIDEO_ID
        return url.split("youtube.com/live/")[1].split("?")[0].split("/")[0]
    else:
        raise ValueError("Invalid YouTube URL format")

def download_transcript(video_url):
    """Downloads the transcript for a given YouTube video URL."""
    try:
        video_id = get_video_id(video_url)
    except ValueError as e:
        print(f"Error: {e}. Please provide a valid YouTube URL.")
        sys.exit(1)

    print(f"Attempting to download transcript for video ID: {video_id}")

    try:
        # Try to get the manually created transcript first, then auto-generated
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        transcript = None

        # Prefer manually created transcripts
        for t in transcript_list:
            if not t.is_generated:
                transcript = t
                break
        
        # If no manual transcript, use the first available generated one (usually English)
        if transcript is None:
            for t in transcript_list:
                if t.is_generated:
                    transcript = t
                    break

        if transcript is None:
            raise NoTranscriptFound(f"No manual or auto-generated transcript found for video ID: {video_id}", video_id)

        # Fetch the actual transcript content
        transcript_data = transcript.fetch()
        
        # Format the transcript
        formatted_transcript = ""
        for entry in transcript_data:
            formatted_transcript += f"{entry.text} "

        output_dir = "transcripts"
        os.makedirs(output_dir, exist_ok=True)
        output_filename = os.path.join(output_dir, f"{video_id}_transcript.txt")
        
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(formatted_transcript)
        
        print(f"Transcript successfully saved to {output_filename}")

    except NoTranscriptFound:
        print(f"Warning: No transcript (manual or auto-generated) found for this video. Skipping.")
    except TranscriptsDisabled:
        print(f"Error: Transcripts are disabled for this video.")
    except VideoUnavailable:
        print(f"Error: Video with ID '{video_id}' is unavailable.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python download_transcript.py <youtube_video_url>")
        sys.exit(1)
    
    video_url = sys.argv[1]
    download_transcript(video_url)
