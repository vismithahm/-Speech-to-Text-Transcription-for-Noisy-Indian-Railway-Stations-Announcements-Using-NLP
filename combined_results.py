import json
import csv
import re
from pathlib import Path

# Paths
outputs = Path("outputs")
gt_folder = Path("ground_truth")

output_csv = "combined_results.csv"

rows = []

# Load all prediction JSONs (exclude accuracy)
prediction_files = [
    f for f in outputs.glob("*.json")
    if not f.name.endswith("_accuracy.json")
]

# Map accuracy JSON files by stem
accuracy_files = {
    f.stem.replace("_accuracy", ""): f
    for f in outputs.glob("*_accuracy.json")
}

for pred_file in prediction_files:

    raw = json.load(open(pred_file, "r", encoding="utf8"))

    # -------------------------------------------------------
    # FIX: If JSON is a list, extract first element
    # -------------------------------------------------------
    if isinstance(raw, list):
        data = raw[0] if len(raw) > 0 else {}
    else:
        data = raw

    # Extract prediction info
    predicted = data.get("predicted_text", "")
    corrected = data.get("corrected_text", "")
    language = data.get("detected_language", "")
    audio_file = data.get("file", "")
    stem = pred_file.stem

    # -------------------------------------------------------
    # Load Ground Truth file
    # -------------------------------------------------------
    m = re.search(r"(\d+)", stem)
    if m:
        index = m.group(1)
        gt_filename = f"output_{index}.txt"
    else:
        gt_filename = f"{stem}.txt"

    gt_path = gt_folder / gt_filename

    if gt_path.exists():
        ground_truth = gt_path.read_text(encoding="utf8").strip()
    else:
        ground_truth = ""

    # -------------------------------------------------------
    # Load Accuracy (if exists)
    # -------------------------------------------------------
    if stem in accuracy_files:
        acc_raw = json.load(open(accuracy_files[stem], "r", encoding="utf8"))
        accuracy = acc_raw.get("Accuracy %", "")
        wer = acc_raw.get("WER", "")
        cer = acc_raw.get("CER", "")
    else:
        accuracy = ""
        wer = ""
        cer = ""

    # -------------------------------------------------------
    # Add row to CSV
    # -------------------------------------------------------
    rows.append([
        stem,
        audio_file,
        ground_truth,
        predicted,
        corrected,
        language,
        accuracy,
        wer,
        cer
    ])

# -------------------------------------------------------
# Write CSV
# -------------------------------------------------------
with open(output_csv, "w", newline="", encoding="utf8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "file_stem",
        "audio_file",
        "ground_truth",
        "predicted_text",
        "corrected_text",
        "language",
        "accuracy_percent",
        "WER",
        "CER"
    ])
    writer.writerows(rows)

print("✅ Combined CSV generated successfully!")
print(f"📄 File saved: {output_csv}")
print(f"📦 Total rows: {len(rows)}")
