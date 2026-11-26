# TESTING AND VALIDATION

| ID | Test | Expected result |
|---|---|---|
| T01 | Topic: Benefits of Python | Complete script generated |
| T02 | Platform: YouTube | YouTube CTA selected |
| T03 | Platform: Instagram Reels | Reels CTA selected |
| T04 | Platform: TikTok | TikTok CTA selected |
| T05 | Empty topic | Clear validation error |
| T06 | Topic with extra spaces | Input is cleaned |
| T07 | Duration set to 2 minutes | Target duration appears |
| T08 | Streamlit download button | Markdown file downloads |

Run a quick check:
```bash
python -c "from generator import generate_script; x=generate_script('Benefits of Python'); assert x['hook'] and x['main_content'] and x['cta']; print('Basic checks passed')"
```
