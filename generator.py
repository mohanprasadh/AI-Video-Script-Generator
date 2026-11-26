import re
from dataclasses import asdict, dataclass

PLATFORMS = {
    "YouTube": "Like, comment, and subscribe",
    "YouTube Shorts": "Subscribe for more quick tips",
    "Instagram Reels": "Save this reel and follow for more",
    "TikTok": "Follow for the next video",
    "Promotional Ad": "Try it today",
}
HOOKS = [
    "What if I told you that {topic} is easier than you think?",
    "Stop scrolling! Here are the key things to know about {topic}.",
    "Most people misunderstand {topic}. Let's make it simple.",
    "Want to understand {topic} quickly? You're in the right place."
]
STOP = set("about after again also because before being between could does doing from have into just more most other over should some such than that their there these they this those through under very what when where which while with would your you will the and for are was were can not but how why".split())

def clean_text(s):
    return re.sub(r"\s+", " ", (s or "").strip())

def extract_keywords(text, limit=6):
    words = re.findall(r"[a-zA-Z][a-zA-Z'-]{2,}", text.lower())
    counts = {}
    for w in words:
        if w not in STOP:
            counts[w] = counts.get(w, 0) + 1
    return [w for w, n in sorted(counts.items(), key=lambda x: (-x[1], x[0]))[:limit]]

def generate_script(topic, platform="YouTube", audience="beginners", tone="friendly", duration=1):
    topic = clean_text(topic)
    if not topic:
        raise ValueError("Please enter a video topic.")
    if platform not in PLATFORMS:
        raise ValueError("Unsupported platform. Choose: " + ", ".join(PLATFORMS))
    duration = max(0.5, min(float(duration), 15))
    kws = extract_keywords(topic) or [topic.lower()]
    hook = HOOKS[len(topic) % len(HOOKS)].format(topic=topic)
    intro = f"In this video, we'll explain {topic} in a simple, practical way for {audience}. Stay until the end for the key takeaway."
    points = [
        f"Explain the basic idea: describe what {topic} means in everyday language.",
        f"Explain why it matters to {audience}, using a familiar real-life example.",
        f"Show one practical step or example that helps viewers understand {topic}.",
        "Summarize the most useful point and give viewers one action to try."
    ]
    main = "\n".join(f"{i+1}. {p}" for i, p in enumerate(points))
    cta = PLATFORMS[platform] + "."
    scenes = [
        "Opening: show a bold title card and presenter on camera.",
        "Main section: show a close-up, demonstration, or screen recording.",
        "Key points: display 2–3 important words as on-screen text.",
        "Closing: show the result, recap, and call to action."
    ]
    broll = [f"Relevant footage or screen recording illustrating {topic}.",
             "Close-up shots of the main action, object, or interface.",
             "Simple animated keywords and icons matching the narration."]
    audio = ["Use low-volume, royalty-free background music.",
             "Add subtle whoosh transitions between sections.",
             "Lower music under narration and fade out at the end."]
    word_count = len((hook + " " + intro + " " + main + " " + cta).split())
    seconds = round(word_count / 130 * 60)
    title = f"{topic.title()} | A Simple Guide for {audience.title()}"
    description = f"Learn about {topic} in this {platform} video. A simple explanation with practical examples and key takeaways."
    return {
        "topic": topic, "platform": platform, "duration": duration, "title": title,
        "hook": hook, "introduction": intro, "main_content": main, "cta": cta,
        "scenes": scenes, "b_roll": broll, "audio": audio,
        "estimated_seconds": seconds, "seo_keywords": kws,
        "description": description, "tone": tone
    }

def format_script(d):
    out = [f"# {d['title']}", f"**Platform:** {d['platform']}",
           f"**Target duration:** {d['duration']} minute(s)",
           f"**Estimated spoken duration:** {d['estimated_seconds']} seconds", "",
           "## 1. Hook", d["hook"], "", "## 2. Introduction", d["introduction"], "",
           "## 3. Main Content", d["main_content"], "", "## 4. Call to Action", d["cta"], "",
           "## 5. Scene Directions"]
    out += ["- " + x for x in d["scenes"]]
    out += ["", "## 6. B-roll Suggestions"] + ["- " + x for x in d["b_roll"]]
    out += ["", "## 7. Music and Sound Effects"] + ["- " + x for x in d["audio"]]
    out += ["", "## 8. SEO Keywords"] + ["- " + x for x in d["seo_keywords"]]
    out += ["", "## 9. Video Description", d["description"], ""]
    return "\n".join(out)
