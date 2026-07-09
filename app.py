import streamlit as st
from pathlib import Path
import json
import librosa
import re
import langid
from jiwer import wer, cer
from whisper_engine import load_model, transcribe_numpy


# -----------------------------------------------------------
#                PAGE CONFIG + MODERN UI CSS
# -----------------------------------------------------------
st.set_page_config(
    page_title="Railway STT Evaluator",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>

    body { background-color: #0f1116; }

    .title {
        background: linear-gradient(to right, #3a7bd5, #00d2ff);
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        color: white;
        font-size: 32px;
        font-weight: bold;
        margin-bottom: 20px;
    }

    .section-title {
        font-size: 22px;
        font-weight: bold;
        margin-top: 30px;
        color: #ffffff;
        padding: 8px;
    }

    .raw-box{
        background-color:#0D47A1;
        padding:15px;
        border-radius:10px;
        color:white;
        font-size:16px;
        min-height:150px;
    }

    .corrected-box{
        background-color:#00695C;
        padding:15px;
        border-radius:10px;
        color:white;
        font-size:16px;
        min-height:150px;
    }

    .gt-box{
        background-color:#1B5E20;
        padding:15px;
        border-radius:10px;
        color:white;
        font-size:16px;
        min-height:150px;
    }

    .metric-box{
        padding: 18px;
        border-radius: 10px;
        background-color: #263238;
        color:white;
        border-left: 8px solid #00e676;
        margin-top: 10px;
        font-size:18px;
    }

</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------------
#                PAGE HEADER
# -----------------------------------------------------------
st.markdown("<div class='title'>🚆 Railway Speech-to-Text Bulk Evaluator</div>", unsafe_allow_html=True)
st.write("Upload **multiple railway audio files** (Hindi + English) to evaluate transcription quality using **WER, CER, Accuracy**.")


# -----------------------------------------------------------
#              LOAD WHISPER MODEL
# -----------------------------------------------------------
@st.cache_resource
def get_model():
    return load_model("medium", device="cpu")


# -----------------------------------------------------------
#              AUDIO LOADER
# -----------------------------------------------------------
def load_audio_fixed(path):
    y, _ = librosa.load(path, sr=16000, mono=True)
    y = y.astype("float32")
    if abs(y).max() > 0:
        y = y / abs(y).max()
    return y, 16000


# -----------------------------------------------------------
#              TEXT CLEANER
# -----------------------------------------------------------
def correct_text(text):
    text = text.replace(" ,", ",").replace(" .", ".").replace("  ", " ")
    if len(text) > 1:
        text = text[0].upper() + text[1:]
    return text.strip()


# -----------------------------------------------------------
#     GROUND TRUTH MATCHING (YOUR FORMAT)
# -----------------------------------------------------------
def get_ground_truth_filename(stem):
    nums = re.findall(r'\d+', stem)
    if not nums:
        return None
    num = nums[0]

    # Hindi GT
    if "hin" in stem.lower():
        return f"outputhin{num}.txt"

    # English GT
    return f"output_{num}.txt"


# -----------------------------------------------------------
#              DETECT LANGUAGE SAFELY
# -----------------------------------------------------------
def detect_text_lang(text):
    text = text.strip()
    if not text:
        return None
    return langid.classify(text)[0]


# -----------------------------------------------------------
#              FILE UPLOAD (MULTIPLE)
# -----------------------------------------------------------
uploaded_files = st.file_uploader(
    "📤 Upload Multiple Audio Files",
    type=["mp3", "wav", "m4a"],
    accept_multiple_files=True
)

model = get_model()

if uploaded_files:

    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)

    st.markdown("---")
    st.markdown("<div class='section-title'>📁 Processing Files</div>", unsafe_allow_html=True)

    summary = []

    for uploaded in uploaded_files:

        st.markdown(f"## 🎧 File: `{uploaded.name}`")

        # Save audio
        audio_path = out_dir / uploaded.name
        with open(audio_path, "wb") as f:
            f.write(uploaded.read())

        # Load audio
        y, sr = load_audio_fixed(audio_path)

        # -------------------------------
        # 1) SAFE LANGUAGE DETECTION
        # -------------------------------
        sample_pred = transcribe_numpy(model, y[:48000], sr).strip()
        detected_lang = detect_text_lang(sample_pred)

        # fallback if detection fails
        if detected_lang is None:
            if "hin" in audio_path.stem.lower():
                detected_lang = "hi"
            else:
                detected_lang = "en"

        st.info(f"Detected Language: **{detected_lang.upper()}**")

        # -------------------------------
        # 2) FULL TRANSCRIPTION
        # -------------------------------
        predicted_raw = transcribe_numpy(
            model, y, sr, forced_language=detected_lang
        ).strip()

        corrected = correct_text(predicted_raw)

        # save transcription JSON
        json.dump(
            {
                "file": uploaded.name,
                "predicted_raw": predicted_raw,
                "corrected_text": corrected,
                "detected_language": detected_lang
            },
            open(out_dir / (audio_path.stem + ".json"), "w", encoding="utf8"),
            ensure_ascii=False,
            indent=2
        )

        # -------------------------------
        # 3) LOAD GROUND TRUTH
        # -------------------------------
        gt_filename = get_ground_truth_filename(audio_path.stem)
        gt_path = Path("ground_truth") / gt_filename if gt_filename else None

        if gt_path and gt_path.exists():
            gt_text = gt_path.read_text(encoding="utf8").strip()
            gt_lang = detect_text_lang(gt_text)
        else:
            gt_text = None
            gt_lang = None

        # -------------------------------
        # 4) DISPLAY TEXT OUTPUTS (3 BOXES)
        # -------------------------------
        st.markdown("<div class='section-title'>📝 Text Outputs</div>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.write("### Raw Prediction")
            st.markdown(f"<div class='raw-box'>{predicted_raw}</div>", unsafe_allow_html=True)

        with col2:
            st.write("### Corrected Prediction")
            st.markdown(f"<div class='corrected-box'>{corrected}</div>", unsafe_allow_html=True)

        with col3:
            st.write("### Ground Truth")
            if gt_text:
                st.markdown(f"<div class='gt-box'>{gt_text}</div>", unsafe_allow_html=True)
            else:
                st.error(f"❌ Missing ground truth: {gt_filename}")


        # -------------------------------
        # 5) SHOW ACCURACY METRICS
        # -------------------------------
        if gt_text and gt_lang == detected_lang:

            W = wer(gt_text, predicted_raw)
            C = cer(gt_text, predicted_raw)
            A = (1 - W) * 100

            st.markdown("<div class='section-title'>📊 Accuracy Metrics</div>", unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class='metric-box'>
                    <b>Accuracy:</b> {A:.2f}%<br>
                    <b>WER:</b> {W:.4f}<br>
                    <b>CER:</b> {C:.4f}
                </div>
                """,
                unsafe_allow_html=True
            )

            summary.append([uploaded.name, gt_filename, detected_lang, A, W, C])

        else:
            st.warning("⚠ Accuracy skipped because GT is missing or language mismatched.")


    # -----------------------------------------------------------
    #                SUMMARY TABLE
    # -----------------------------------------------------------
    if summary:
        st.markdown("<div class='section-title'>📌 Summary (All Files)</div>", unsafe_allow_html=True)

        st.dataframe(
            {
                "File": [s[0] for s in summary],
                "GT File": [s[1] for s in summary],
                "Language": [s[2] for s in summary],
                "Accuracy %": [s[3] for s in summary],
                "WER": [s[4] for s in summary],
                "CER": [s[5] for s in summary],
            }
        )
