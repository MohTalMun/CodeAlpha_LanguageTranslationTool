import streamlit as st
from deep_translator import GoogleTranslator
import time

st.set_page_config(page_title="Talingual", page_icon="🌐", layout="centered")

# ── Styles ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;800&family=IBM+Plex+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
}

.stApp {
    background: #0a0a0f;
    color: #e8e8f0;
}

h1 {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 2.6rem !important;
    letter-spacing: -1px;
    background: linear-gradient(135deg, #7df9c0 0%, #3dd9ff 60%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0 !important;
}

.subtitle {
    color: #6b7280;
    font-size: 0.95rem;
    margin-bottom: 2rem;
    letter-spacing: 0.5px;
}

.stTextArea textarea {
    background: #13131f !important;
    border: 1px solid #2a2a3f !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.95rem !important;
}

.stTextArea textarea:focus {
    border-color: #7df9c0 !important;
    box-shadow: 0 0 0 2px rgba(125, 249, 192, 0.15) !important;
}

.stSelectbox > div > div {
    background: #13131f !important;
    border: 1px solid #2a2a3f !important;
    border-radius: 8px !important;
    color: #e8e8f0 !important;
}

.stButton > button {
    background: linear-gradient(135deg, #7df9c0, #3dd9ff) !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 2rem !important;
    transition: opacity 0.2s ease !important;
    width: 100%;
}

.stButton > button:hover {
    opacity: 0.85 !important;
}

.result-box {
    background: #13131f;
    border: 1px solid #2a2a3f;
    border-left: 4px solid #7df9c0;
    border-radius: 10px;
    padding: 1.2rem 1.5rem;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1rem;
    color: #e8e8f0;
    line-height: 1.6;
    margin-top: 1rem;
    white-space: pre-wrap;
}

.lang-tag {
    display: inline-block;
    background: rgba(125, 249, 192, 0.12);
    color: #7df9c0;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 1px;
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 0.6rem;
    text-transform: uppercase;
}

.char-count {
    color: #4b5563;
    font-size: 0.8rem;
    text-align: right;
    font-family: 'IBM Plex Mono', monospace;
    margin-top: 0.25rem;
}

.stSuccess, .stError {
    border-radius: 8px !important;
}

div[data-testid="stHorizontalBlock"] {
    gap: 1rem;
}
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("<h1>🌐 Talingual</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">Instant translation across 100+ languages</p>', unsafe_allow_html=True)

# ── Language options ──────────────────────────────────────────────────────────
lang_options = {
    "Afrikaans": "af", "Albanian": "sq", "Amharic": "am", "Arabic": "ar",
    "Armenian": "hy", "Azerbaijani": "az", "Basque": "eu", "Belarusian": "be",
    "Bengali": "bn", "Bosnian": "bs", "Bulgarian": "bg", "Catalan": "ca",
    "Cebuano": "ceb", "Chinese (Simplified)": "zh-CN", "Chinese (Traditional)": "zh-TW",
    "Croatian": "hr", "Czech": "cs", "Danish": "da", "Dutch": "nl",
    "English": "en", "Esperanto": "eo", "Estonian": "et", "Filipino": "tl",
    "Finnish": "fi", "French": "fr", "Galician": "gl", "Georgian": "ka",
    "German": "de", "Greek": "el", "Gujarati": "gu", "Haitian Creole": "ht",
    "Hebrew": "iw", "Hindi": "hi", "Hungarian": "hu", "Icelandic": "is",
    "Indonesian": "id", "Irish": "ga", "Italian": "it", "Japanese": "ja",
    "Kannada": "kn", "Kazakh": "kk", "Korean": "ko", "Latvian": "lv",
    "Lithuanian": "lt", "Macedonian": "mk", "Malay": "ms", "Malayalam": "ml",
    "Maltese": "mt", "Marathi": "mr", "Nepali": "ne", "Norwegian": "no",
    "Persian": "fa", "Polish": "pl", "Portuguese": "pt", "Punjabi": "pa",
    "Romanian": "ro", "Russian": "ru", "Serbian": "sr", "Sinhala": "si",
    "Slovak": "sk", "Slovenian": "sl", "Somali": "so", "Spanish": "es",
    "Swahili": "sw", "Swedish": "sv", "Tamil": "ta", "Telugu": "te",
    "Thai": "th", "Turkish": "tr", "Ukrainian": "uk", "Urdu": "ur",
    "Uzbek": "uz", "Vietnamese": "vi", "Welsh": "cy", "Xhosa": "xh",
    "Yiddish": "yi", "Yoruba": "yo", "Zulu": "zu",
}
lang_names = sorted(lang_options.keys())
lang_names = sorted(lang_options.keys())

col1, col2 = st.columns(2)
with col1:
    src_lang = st.selectbox("Source Language", ["Auto Detect"] + lang_names, index=0)
with col2:
    tgt_lang = st.selectbox("Target Language", lang_names, index=lang_names.index("Hindi") if "Hindi" in lang_names else 0)

# ── Input ─────────────────────────────────────────────────────────────────────
input_text = st.text_area("Enter text to translate", placeholder="Type or paste your text here...", height=160)

if input_text:
    st.markdown(f'<p class="char-count">{len(input_text)} characters</p>', unsafe_allow_html=True)

# ── Translate button ──────────────────────────────────────────────────────────
if st.button("Translate →"):
    if not input_text.strip():
        st.warning("Please enter some text first.")
    else:
        src_code = "auto" if src_lang == "Auto Detect" else lang_options[src_lang]
        tgt_code = lang_options[tgt_lang]
        with st.spinner("Translating..."):
            try:
                translated = GoogleTranslator(source=src_code, target=tgt_code).translate(input_text)
                st.markdown(f'<div class="lang-tag">→ {tgt_lang}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="result-box">{translated}</div>', unsafe_allow_html=True)
                st.markdown("---")
                st.text_area("📋 Copy translated text", value=translated, height=100, key="copy_area")
            except Exception as e:
                st.error(f"Translation failed: {str(e)}\n\nTip: Make sure you have internet access.")
#Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown('<p style="color:#374151; font-size:0.8rem; text-align:center;">Powered by Google Translate API · CodeAlpha AI Internship · Task 1</p>', unsafe_allow_html=True)
