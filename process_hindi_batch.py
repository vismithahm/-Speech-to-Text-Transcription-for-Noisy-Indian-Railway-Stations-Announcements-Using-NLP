import os
import json
import librosa
from jiwer import wer, cer
from pathlib import Path

# -----------------------------
# Folder Paths
# -----------------------------
AUDIO_DIR = Path(r"D:\RM FINAL\dataset")                # Hindi mp3 files
GT_DIR = Path(r"D:\RM FINAL\ground_truth_hindi")        # TXT files (outputhin1.txt)
OUT_DIR = Path(r"D:\RM FINAL\outputs_hindi")            # Output folder
OUT_DIR.mkdir(exist_ok=True)

batch_results = {}

# -----------------------------
# Dummy STT Model (Replace with Whisper)
# -----------------------------
def transcribe(audio, sr):
    return "Dummy Hindi predicted text"

# -----------------------------
# Dummy NLP Correction
# -----------------------------
def correct_text(text):
    return text


# -----------------------------
# Processing Hindi Files
# -----------------------------
for audio_file in AUDIO_DIR.glob("outputhin*.mp3"):

    base = audio_file.stem  # ex: outputhin1
    print(f"Processing: {base}")

    # Load audio
    audio, sr = librosa.load(audio_file, sr=16000)

    # Predict
    predicted = transcribe(audio, sr)

    # Correct
    corrected = correct_text(predicted)

    # Load Ground Truth
    gt_path = GT_DIR / f"{base}.txt"
    if gt_path.exists():
        ground_truth = open(gt_path, "r", encoding="utf-8").read().strip()
    else:
        ground_truth = ""
        print(f"⚠️ Missing GT: {gt_path.name}")

    # Accuracy Metrics
    if ground_truth.strip() != "":
        w = wer(ground_truth, corrected)
        c = cer(ground_truth, corrected)
        acc = round((1 - w) * 100, 2)
    else:
        w = c = acc = None

    # -----------------------------
    # Save Transcription JSON
    # -----------------------------
    json_data = {
        "file": audio_file.name,
        "predicted_text": predicted,
        "corrected_text": corrected,
        "ground_truth": ground_truth
    }

    with open(OUT_DIR / f"{base}.json", "w", encoding="utf-8") as f:
        json.dump(json_data, f, indent=4, ensure_ascii=False)

    # -----------------------------
    # Save Accuracy JSON
    # -----------------------------
    accuracy_json = {
        "file": audio_file.name,
        "wer": w,
        "cer": c,
        "accuracy": acc
    }

    with open(OUT_DIR / f"{base}_accuracy.json", "w", encoding="utf-8") as f:
        json.dump(accuracy_json, f, indent=4, ensure_ascii=False)

    # Add to batch summary
    batch_results[base] = accuracy_json


# -----------------------------
# Save Batch Accuracy Report
# -----------------------------
with open(OUT_DIR / "batch_accuracy_report_hindi.json", "w", encoding="utf-8") as f:
    json.dump(batch_results, f, indent=4, ensure_ascii=False)

print("\n🎉 ALL HINDI FILES PROCESSED SUCCESSFULLY!")
print("JSON saved to:", OUT_DIR)
