import streamlit as st
from deep_translator import GoogleTranslator

# Page configuration
st.set_page_config(
    page_title="Code Language Translator",
    page_icon="💻",
    layout="wide"
)

# Title
st.title("💻 Code Language Translation Tool")
st.write(
    "Translate comments, documentation, or code text into another "
    "human language using Google Translator."
)

# Language options
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Chinese": "zh-CN"
}

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Source Language",
        ["Auto Detect"] + list(languages.keys())
    )

with col2:
    target_language = st.selectbox(
        "Target Language",
        list(languages.keys())
    )

# Input text
st.subheader("Enter Code / Comments / Documentation")

default_text = '''# print hello world
print("hello world")'''

text = st.text_area(
    "Enter your text here:",
    value=default_text,
    height=250
)

# Translate button
if st.button("🌐 Translate", use_container_width=True):

    if not text.strip():
        st.warning("Please enter some text to translate.")

    elif source_language == target_language:
        st.warning("Source and target languages should be different.")

    else:
        try:
            if source_language == "Auto Detect":
                translator = GoogleTranslator(
                    source="auto",
                    target=languages[target_language]
                )
            else:
                translator = GoogleTranslator(
                    source=languages[source_language],
                    target=languages[target_language]
                )

            translated_text = translator.translate(text)

            st.success("Translation Complete!")

            st.subheader("Translated Output")

            st.code(translated_text, language="text")

            # Download button
            st.download_button(
                label="⬇️ Download Translation",
                data=translated_text,
                file_name="translated_text.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Translation failed: {e}")

# Information
st.info(
    "Note: This tool translates human language, comments and documentation. "
    "It does not convert Python code into Java, C++, JavaScript, etc."
)