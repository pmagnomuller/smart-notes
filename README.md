# YouTube Notes Tool

A minimal local tool that turns YouTube video URLs into concise programming notes. Paste one or more URLs, get a summary of key concepts, code ideas, and takeaways.

- **Transcript**: Free (uses YouTube captions via [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api), no API key).
- **Summarization**: Free with [Groq](https://console.groq.com) (Llama 3) or run locally with Ollama.

## Setup

1. Clone or download this repo, then:

   ```bash
   cd smart-notes
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Copy the example env file and add your Groq API key:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set `GROQ_API_KEY` to your key from [console.groq.com](https://console.groq.com).

## Run

```bash
streamlit run app.py
```

Paste YouTube URLs (one per line), click **Get notes**, and view the summarized notes per video.

## Supported URL formats

- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`

## Limitation

Videos with captions disabled by the uploader cannot be summarized; the app will show "No captions available" for those URLs.
