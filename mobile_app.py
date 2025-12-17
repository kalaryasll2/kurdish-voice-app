import streamlit as st
import pandas as pd
import os
from datetime import datetime
import time

# ============================
# ١. ئامادەکاری
# ============================
DATA_FOLDER = "kurdish_dataset_mobile"
AUDIO_FOLDER = os.path.join(DATA_FOLDER, "audio")
METADATA_FILE = os.path.join(DATA_FOLDER, "metadata.csv")

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

if not os.path.exists(METADATA_FILE):
    pd.DataFrame(columns=["file_name", "transcription"]).to_csv(METADATA_FILE, index=False)

# ============================
# ٢. دیزاین (Mobile First)
# ============================
st.set_page_config(page_title="تۆمارکەری کوردی", page_icon="🎙️", layout="centered")

st.markdown("""
    <style>
    body { direction: rtl; text-align: right; font-family: 'Tahoma', sans-serif; }
    /* گەورەکردنی دوگمەکان بۆ دەست (Touch) */
    .stButton>button { height: 3.5em; font-size: 18px; border-radius: 12px; }
    .stAudio { width: 100%; }
    h1 { font-size: 22px !important; }
    </style>
""", unsafe_allow_html=True)

st.title("🎙️ پڕۆژەی دەنگی کوردی")
st.write("تکایە ئەم ڕستەیە بخوێنەوە:")

# ============================
# ٣. بەشی دەق و تۆمارکردن
# ============================

# دەقەکە (دەتوانیت لێرە بیگۆڕیت)
text_to_read = st.text_area("دەق:", value="سڵاو، من بەشدارم لە پڕۆژەی دروستکردنی زیرەکی دەستکرد بۆ زمانی کوردی.", height=100)

st.info("👇 دوگمەی مایکرۆفۆنەکە داگرە بۆ تۆمارکردن")

# *** گرنگ: بەکارهێنانی تۆمارکەری وێب ***
audio_value = st.audio_input("تۆمارکردن")

# ============================
# ٤. سەیڤکردن
# ============================
if audio_value is not None:
    st.success("✅ دەنگەکە وەرگیرا!")
    
    # لێدانەوەی دەنگەکە
    # st.audio(audio_value) 

    if st.button("💾 ناردنی دەنگەکە (Send)", type="primary"):
        try:
            # دروستکردنی ناوی فایل
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"mobile_{timestamp}.wav"
            filepath = os.path.join(AUDIO_FOLDER, filename)
            
            # سەیڤکردنی فایلەکە لەناو کۆمپیوتەرەکەی تۆ
            with open(filepath, "wb") as f:
                f.write(audio_value.read())
            
            # سەیڤکردنی زانیاری
            new_data = pd.DataFrame({"file_name": [filename], "transcription": [text_to_read]})
            new_data.to_csv(METADATA_FILE, mode='a', header=False, index=False)
            
            st.balloons()
            st.toast("سوپاس! دەنگەکەت گەیشت.", icon="🎉")
            time.sleep(2)
            st.rerun()
            
        except Exception as e:
            st.error(f"هەڵە: {e}")

# ============================
# ٥. ژمارەکان
# ============================
if os.path.exists(METADATA_FILE):
    df = pd.read_csv(METADATA_FILE)
    st.caption(f"کۆی گشتی تۆمارکراوەکان: {len(df)}")