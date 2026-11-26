import streamlit as st
from generator import generate_script, format_script, PLATFORMS

st.set_page_config(page_title="AI Video Script Generator", page_icon="🎬")
st.title("🎬 AI Video Script Generator")
st.write("Generate a video script with hook, content, CTA and production suggestions.")
topic = st.text_input("Video topic")
platform = st.selectbox("Platform", list(PLATFORMS))
audience = st.text_input("Target audience", "beginners")
tone = st.selectbox("Tone", ["friendly", "professional", "funny", "motivational"])
duration = st.slider("Target duration (minutes)", 0.5, 10.0, 1.0, 0.5)
if st.button("Generate Script"):
    if not topic.strip():
        st.error("Please enter a topic.")
    else:
        result = generate_script(topic, platform, audience, tone, duration)
        output = format_script(result)
        st.success("Script generated!")
        st.markdown(output)
        st.download_button("Download Markdown", output, "generated_script.md")
