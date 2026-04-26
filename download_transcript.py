#!/usr/bin/env python3

import sys
import os
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import NoTranscriptFound, TranscriptsDisabled, VideoUnavailable
from pytube import YouTube, Playlist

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

def get_youtube_type_and_id(url):
    """
    Determines if the URL is a YouTube video or playlist and extracts the relevant ID.
    Returns a tuple (type, id) where type is "video" or "playlist".
    """
    if "list=" in url and ("youtube.com/playlist" in url or "youtube.com/watch" in url):
        # This is likely a playlist URL (or a video that's part of a playlist)
        playlist_id = url.split("list=")[1].split("&")[0]
        return "playlist", playlist_id
    elif "youtube.com/watch?v=" in url or "youtu.be/" in url or "youtube.com/live/" in url:
        # This is a video URL
        return "video", get_video_id(url) # Reuse existing function for video ID
    else:
        raise ValueError("Invalid YouTube URL format. Must be a video or playlist URL.")

def download_transcript(video_url, output_base_dir="transcripts"):
    """Downloads the transcript for a given YouTube video URL."""
    try:
        video_id = get_video_id(video_url)
    except ValueError as e:
        print(f"Error: {e}. Please provide a valid YouTube URL.")
        return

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

        os.makedirs(output_base_dir, exist_ok=True)
        output_filename = os.path.join(output_base_dir, f"{video_id}_transcript.txt")
        
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(formatted_transcript)
        
        print(f"Transcript successfully saved to {output_filename}")

    except NoTranscriptFound:
        print(f"Warning: No transcript (manual or auto-generated) found for video ID {video_id}. Skipping.")
    except TranscriptsDisabled:
        print(f"Error: Transcripts are disabled for video ID '{video_id}'.")
    except VideoUnavailable:
        print(f"Error: Video with ID '{video_id}' is unavailable.")
    except Exception as e:
        print(f"An unexpected error occurred for video ID '{video_id}': {e}")

def download_playlist_transcripts(playlist_url):
    """Downloads transcripts for all videos in a given YouTube playlist URL."""
    try:
        playlist = Playlist(playlist_url)
        # Sanitize playlist title to be a valid directory name
        playlist_title = "".join(c for c in playlist.title if c.isalnum() or c in (' ', '.', '_')).rstrip()
        if not playlist_title: # Fallback if title is empty after sanitization
            playlist_title = playlist.playlist_id
        
        output_dir = os.path.join("transcripts", playlist_title)
        os.makedirs(output_dir, exist_ok=True)
        print(f"Downloading transcripts for playlist: '{playlist.title}' into '{output_dir}'")

        for video_url in playlist.video_urls:
            download_transcript(video_url, output_base_dir=output_dir)
        
        print(f"Finished downloading transcripts for playlist: '{playlist.title}'")

    except Exception as e:
        print(f"An error occurred while processing the playlist '{playlist_url}': {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python download_transcript.py <youtube_video_or_playlist_url>")
        sys.exit(1)
    
    input_url = sys.argv[1]
    
    try:
        url_type, _ = get_youtube_type_and_id(input_url)
        
        if url_type == "video":
            download_transcript(input_url)
        elif url_type == "playlist":
            download_playlist_transcripts(input_url)
        else:
            print("Error: Unrecognized URL type.")
            sys.exit(1)

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)
