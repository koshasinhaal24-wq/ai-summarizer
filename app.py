import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

st.set_page_config(page_title="AI Summarizer", page_icon="📝")
st.title("📝 AI Text Summarizer")
st.write("Apna lamba text yaha paste karo, AI uska chhota summary bana dega.")

@st.cache_resource
def load_model():
    model_name = "facebook/bart-large-cnn"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return tokenizer, model

tokenizer, model = load_model()

text = st.text_area("Apna text yaha likho:", height=200, placeholder="Yaha apna lamba paragraph paste karo...")

length = st.slider("Summary kitna lamba chahiye?", 20, 150, 50)

if st.button("✨ Summary Banao"):
    if text.strip() == "":
        st.warning("Pehle kuch text to likho!")
    else:
        with st.spinner("AI summary bana raha hai..."):
            inputs = tokenizer(text, return_tensors="pt", max_length=1024, truncation=True)
            summary_ids = model.generate(inputs["input_ids"], max_length=length, min_length=20, do_sample=False)
            summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        
        st.subheader("📌 Summary:")
        st.success(summary)
        st.write(f"Original words: {len(text.split())} | Summary words: {len(summary.split())}")