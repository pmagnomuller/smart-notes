# Smart Notes — Agent Guide

This file gives AI agents and contributors the context needed to work in this repo.

## What This Project Is

**Smart Notes** (YouTube Notes Tool) is a minimal local app that turns YouTube video URLs into programming-focused notes. Users paste URLs, the app fetches transcripts (via YouTube captions) and summarizes them with an LLM (Groq).

- **Stack**: Python 3, Streamlit, [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api), [Groq](https://console.groq.com) (Llama).
- **Single app**: One Streamlit script; no separate frontend/backend. Run from repo root.

## Repo Layout

```
smart-notes/
├── AGENTS.md           # This file
├── README.md           # User-facing setup and usage
├── app.py              # Streamlit UI + transcript fetch + Groq summarization
├── requirements.txt    # youtube-transcript-api, streamlit, groq, python-dotenv
├── .env.example        # GROQ_API_KEY
└── .cursor/
    ├── rules/          # Cursor rules (Python, Streamlit)
    └── skills/         # Project skills (YouTube notes workflow)
```

## Where to Run Commands

- **All commands from repo root**: `pip install -r requirements.txt`, `streamlit run app.py`.
- **Env**: Copy `.env.example` to `.env` and set `GROQ_API_KEY`. App warns if missing and falls back to transcript-only.

## Conventions

- **Python**: Standard library + type hints where helpful. No YouTube API key; transcripts via `youtube-transcript-api` only.
- **Streamlit**: Single `app.py`; `st.text_area` for URLs, `st.button("Get notes")`, `st.expander` per video, `st.spinner` for fetch/summarize.
- **Transcript**: `YouTubeTranscriptApi.get_transcript(video_id)`; join segment `text`. Handle `TranscriptsDisabled` and `NoTranscriptFound` → show "This video has no captions available."
- **Summarization**: Groq `llama-3.1-8b-instant`; one system + user message with transcript. Prompt targets programming notes (bullets, concepts, takeaways).
- **URL parsing**: Support `youtube.com/watch?v=ID` and `youtu.be/ID`; invalid URL → "Invalid YouTube URL."
- **Rate limiting**: ~1.5 s delay between video transcript requests.

## Key Files for Context

| Purpose              | Path              |
|----------------------|-------------------|
| App entry, UI, flow  | `app.py`          |
| Dependencies         | `requirements.txt`|
| Env template         | `.env.example`    |
| Setup and usage      | `README.md`       |

## Quick Reference

- **Run app**: `streamlit run app.py` (from repo root).
- **Default URL**: Streamlit opens in browser (e.g. http://localhost:8501).
- **No captions**: Some videos have captions disabled; app shows a clear error for those.

When editing, keep the app single-file and dependency-light unless the change clearly warrants new modules or config.
