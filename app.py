import streamlit as st
import re
from collections import Counter

st.set_page_config(page_title="AI Summarizer", page_icon="📝")
st.title("📝 AI Text Summarizer")
st.write("Apna lamba text yaha paste karo, AI uska chhota summary bana dega.")

text = st.text_area("Apna text yaha likho:", height=200, placeholder="Yaha apna lamba paragraph paste karo...")
length = st.slider("Summary kitna lamba chahiye?", 1, 10, 3)

def summarize(text, num_sentences):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    if len(sentences) <= num_sentences:
        return text
    words = re.findall(r'\w+', text.lower())
    stop = set("hai hai ke ki ka ko se me ne par aur ya to hi ye wo is ka ki ke".split())
    freq = Counter(w for w in words if w not in stop)
    scores = {}
    for i, s in enumerate(sentences):
        s_words = re.findall(r'\w+', s.lower())
        scores[i] = sum(freq.get(w, 0) for w in s_words) / (len(s_words) + 1)
    top = sorted(scores, key=scores.get, reverse=True)[:num_sentences]
    top = sorted(top)
    return ' '.join(sentences[i] for i in top)

if st.button("✨ Summary Banao"):
    if text.strip() == "":
        st.warning("Pehle kuch text to likho!")
    else:
        with st.spinner("AI summary bana raha hai..."):
            summary = summarize(text, length)
        st.subheader("✨ Summary:")
        st.success(summary)
        st.write(f"Original words: {len(text.split())} | Summary words: {len(summary.split())}")
