# AI Video Script Generator — AI-CM-007

A Python-based script generator for YouTube, YouTube Shorts, Instagram Reels, TikTok and promotional ads.

## Features
- Platform-specific CTA suggestions
- Hook, introduction, main content and CTA
- Target duration and estimated spoken time
- Scene directions and B-roll suggestions
- Music and sound-effect cues
- Title, SEO keywords and description
- Command-line application and optional Streamlit web interface
- No database or API key required

## Files
- `generator.py` — script generation and formatting logic
- `app.py` — command-line application
- `streamlit_app.py` — optional web interface
- `PROJECT_REPORT.md` — project report
- `TESTING.md` — test plan

## Setup
Install Python 3.9 or newer, then run:
```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
```
On macOS/Linux, activate with `source venv/bin/activate`.

## Run CLI
```bash
python app.py --topic "Benefits of learning Python" --platform "YouTube" --audience beginners --duration 2
```
The script is saved as `generated_script.md`. Run `python app.py` for interactive topic input.

## Run web interface
```bash
streamlit run streamlit_app.py
```
Open the local address printed in the terminal (normally `http://localhost:8501`).

## Supported platforms
YouTube, YouTube Shorts, Instagram Reels, TikTok, Promotional Ad.

## Technology notes
Python is used for application logic. Regular expressions and keyword-frequency extraction
demonstrate basic NLP text processing. Streamlit provides the optional interface. Pandas and
NLTK are included as supporting libraries for future data-driven NLP enhancements.

## Limitations
This version uses templates and lightweight keyword extraction; it does not call an LLM.
Review facts and customize the generated script before publishing. Spoken time is estimated
using an average rate of 130 words per minute.

## GitHub submission
Create a public repository named `AI-Video-Script-Generator`, upload these files, and submit
the repository URL. Add screenshots and a short screen-recorded demo if the portal requests them.
