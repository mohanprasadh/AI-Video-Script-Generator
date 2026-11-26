# PROJECT REPORT: AI VIDEO SCRIPT GENERATOR

**Task ID:** AI-CM-007  
**Domain:** Content Creation & Marketing — Generative AI  
**Company:** Data Alcott Systems  
**Technology:** Python, NLP concepts, script templates

## 1. Abstract
The AI Video Script Generator creates a structured first-draft video script from a topic.
It supports YouTube, YouTube Shorts, Instagram Reels, TikTok and promotional advertisements.
The output includes a hook, introduction, main content, call to action, estimated timing,
scene directions, B-roll ideas, audio cues, SEO keywords and a video description.

## 2. Problem Statement
Preparing video scripts takes time because creators must plan the opening, content flow,
platform format, duration and closing action. This project automates a reusable first draft
from a small set of user inputs.

## 3. Objectives
- Apply basic NLP text processing and content generation.
- Generate hooks, introductions, main content and CTAs.
- Support multiple video platforms.
- Estimate narration duration.
- Suggest scenes, B-roll and audio cues.
- Generate titles, SEO keywords and descriptions.

## 4. Scope
The tool is intended for students, content creators and marketers. It creates editable
suggestions and does not replace human review. No database or API key is required.

## 5. Technologies
| Technology | Purpose |
|---|---|
| Python | Core application |
| Regular expressions | Text cleaning and token extraction |
| NLP concepts | Keyword extraction and text preparation |
| Templates | Platform-oriented script structure |
| Streamlit | Optional web interface |
| Pandas / NLTK | Supporting libraries for future NLP/data extensions |

## 6. System Design
**Input:** Topic, platform, audience, tone and target duration.  
**Processing:** Validate input, clean text, extract keywords, select platform CTA, build script
sections and estimate spoken time.  
**Output:** Formatted script with production suggestions.

### Workflow
1. User enters a topic and chooses a platform.
2. The program validates the inputs.
3. Text is cleaned and keywords are extracted.
4. The script sections are generated.
5. Scene, B-roll and audio suggestions are added.
6. Duration and SEO suggestions are calculated.
7. The script is displayed and saved as Markdown.

## 7. Modules
- `clean_text()` — removes extra whitespace.
- `extract_keywords()` — extracts frequent meaningful words.
- `generate_script()` — creates all script sections.
- `format_script()` — formats the result as Markdown.
- `app.py` — command-line interface.
- `streamlit_app.py` — optional graphical interface.

## 8. Features
**Core:** multi-platform support, hook generation, introduction, main content, CTA and timing estimate.  
**Bonus:** B-roll suggestions, scene directions, music/sound cues, title suggestion, SEO keywords,
description and optional web interface.

## 9. Installation and Execution
```bash
pip install -r requirements.txt
python app.py --topic "Benefits of learning Python" --platform "YouTube" --duration 2
```
Optional web interface:
```bash
streamlit run streamlit_app.py
```

## 10. Testing
Test multiple topics and all platforms. Verify empty input validation, output sections,
duration display and Markdown download. See `TESTING.md`.

## 11. Results
The application produces a structured editable script and production checklist. It reduces
the manual work required to prepare an initial draft.

## 12. Limitations and Future Enhancements
Current generation is template-based and uses lightweight keyword extraction. Future versions
can integrate transformer models or an LLM API, multilingual generation, script history,
PDF/DOCX export, and dataset-based quality evaluation.

## 13. Conclusion
This project demonstrates how Python and basic NLP concepts can support content creation.
It provides a script-generation workflow for multiple platforms through both CLI and an
optional web interface.
