"""
YouTube Notes Tool – paste URLs, get programming-focused notes from video transcripts.
"""
import os
import re
import time
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound

load_dotenv()

# YouTube video ID from common URL formats
YOUTUBE_ID_PATTERN = re.compile(
    r"(?:youtube\.com/watch\?v=|youtu\.be/)([a-zA-Z0-9_-]{11})"
)

SUMMARY_PROMPT = """Summarize this video transcript into concise programming notes.

Use bullet points for:
- Key concepts and definitions
- Important code ideas or patterns
- Main takeaways

Keep it scannable and focused on what a developer would want to remember."""


def extract_video_id(url: str) -> str | None:
    """Extract YouTube video ID from URL. Returns None if invalid."""
    url = url.strip()
    if not url:
        return None
    match = YOUTUBE_ID_PATTERN.search(url)
    return match.group(1) if match else None


def fetch_transcript(video_id: str) -> str | None:
    """Fetch transcript for a video. Returns plain text or None if unavailable."""
    try:
        segments = YouTubeTranscriptApi.get_transcript(video_id)
        return " ".join(s["text"] for s in segments)
    except (TranscriptsDisabled, NoTranscriptFound):
        return None


def summarize_with_groq(transcript: str, api_key: str) -> str:
    """Summarize transcript using Groq (Llama)."""
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You write clear, concise programming notes from video transcripts."},
            {"role": "user", "content": f"{SUMMARY_PROMPT}\n\n---\n\n{transcript}"},
        ],
        max_tokens=1024,
    )
    return response.choices[0].message.content or ""


def main():
    st.set_page_config(page_title="YouTube Notes", page_icon="📝", layout="centered")
    st.title("YouTube Notes")
    st.caption("Paste YouTube URLs (one per line), get programming notes from the transcript.")

    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        st.warning(
            "Set `GROQ_API_KEY` in your `.env` file. Get a free key at [console.groq.com](https://console.groq.com)."
        )

    urls_text = st.text_area(
        "YouTube URLs",
        placeholder="https://www.youtube.com/watch?v=...\nhttps://youtu.be/...",
        height=120,
    )
    get_notes = st.button("Get notes")

    if not get_notes:
        return

    lines = [line.strip() for line in urls_text.splitlines() if line.strip()]
    if not lines:
        st.info("Paste at least one YouTube URL.")
        return

    video_ids = []
    for line in lines:
        vid = extract_video_id(line)
        if vid:
            video_ids.append((vid, line))
        else:
            st.error(f"Invalid YouTube URL: {line}")

    if not video_ids:
        return

    for i, (video_id, original_url) in enumerate(video_ids):
        if i > 0:
            time.sleep(1.5)  # rate-limit friendly delay between videos

        with st.expander(f"Video: {original_url}", expanded=True):
            with st.spinner("Fetching transcript..."):
                transcript = fetch_transcript(video_id)

            if not transcript:
                st.error("This video has no captions available.")
                continue

            if not api_key:
                st.caption("Transcript (summarization skipped — set GROQ_API_KEY):")
                st.text(transcript[:2000] + ("..." if len(transcript) > 2000 else ""))
                continue

            with st.spinner("Summarizing..."):
                notes = summarize_with_groq(transcript, api_key)

            st.markdown(notes)

    st.success("Done.")


if __name__ == "__main__":
    main()
