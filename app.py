import argparse
from pathlib import Path
from generator import generate_script, format_script, PLATFORMS

def main():
    p = argparse.ArgumentParser(description="AI Video Script Generator")
    p.add_argument("--topic")
    p.add_argument("--platform", choices=list(PLATFORMS), default="YouTube")
    p.add_argument("--audience", default="beginners")
    p.add_argument("--tone", default="friendly")
    p.add_argument("--duration", type=float, default=1)
    p.add_argument("--output", default="generated_script.md")
    a = p.parse_args()
    topic = a.topic or input("Enter video topic: ")
    result = generate_script(topic, a.platform, a.audience, a.tone, a.duration)
    script = format_script(result)
    Path(a.output).write_text(script, encoding="utf-8")
    print(script)
    print("\\nSaved to", a.output)

if __name__ == "__main__":
    main()
