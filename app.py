import utils.clients
import utils.http_session
import utils.transport
import utils.session
from translate import Translator
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI Language Translation Tool",
    page_icon="🌐",
    layout="centered",
)

st.title("🌐 AI Language Translation Tool")
st.write(
    "CodeAlpha AI Internship - Task 1: Translate text into multiple languages"
)

# Text input from user
text_to_translate = st.text_area(
    "Enter text to translate:",
    placeholder="Type text here...",
    height=150,
)

# Target language codes mapping
languages = {
    "Urdu": "ur",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Arabic": "ar",
}

# Target language selection
target_lang_name = st.selectbox(
    "Select Target Language:", list(languages.keys())
)
target_lang_code = languages[target_lang_name]

# Translate button
if st.button("Translate Text"):
  if text_to_translate.strip() == "":
    st.warning("Please enter some text to translate!")
  else:
    try:
      # Using lightweight translate library
      translator = Translator(to_lang=target_lang_code)
      translated_text = translator.translate(text_to_translate)

      st.success("Translation Successful!")
      st.subheader("Translated Text:")
      st.markdown(f"**{translated_text}**")

    except Exception as e:
      st.error(f"An error occurred: {e}")