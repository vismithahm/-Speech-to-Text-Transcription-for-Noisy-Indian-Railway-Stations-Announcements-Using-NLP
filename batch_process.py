import json
import os
from pathlib import Path
from tqdm import tqdm
import pandas as pd
import jiwer

# ---------------------------------------------------------
# CONFIG
# ---------------------------------------------------------
OUTPUT_DIR = "outputs"      # folder where JSON files are saved
GROUND_TRUTH_CSV = "ground_truth.csv"   # CSV containing correct transcripts
RESULT_CSV = "evaluation_results.csv"   # Output metrics CSV
# ---------------------------------------------------------

# Load ground truth
df_gt = pd.read_csv(GROUND_TRUTH_CSV)
gt_map = dict(zip(df_gt["filename"], df_gt["text"]))

# WER + CER functions
def compute_metrics(ref, hyp):
    if not isinstance(ref, str): ref = ""
    if not isinstance(hyp, str): hyp = ""

    # Word Error Rate
    wer = jiwer.wer(ref, hyp)

    # Character Error Rate
    cer = jiwer.cer(ref, hyp)

    # Accuracy
    accuracy = max(0, (1 - wer) * 100)

    return wer, cer, accuracy

# Collect evaluation rows
rows = []

print("\nEvaluating all JSON outputs...\n")

for file in tqdm(os.listdir(OUTPUT_DIR)):
    if not file.endswith(".json"):
        continue

    json_path = Path(OUTPUT_DIR) / file
    data = json.load(open(json_path, "r", encoding="utf-8"))

    fname = os.path.basename(data["file"])
    raw = data.get("raw", "")
    clean = data.get("clean_text", "")

    # get ground truth
    gt = gt_map.get(fname, None)

    if gt is None:
        print(f"⚠ Ground truth missing for: {fname}")
        continue

    # compute metrics
    wer_raw, cer_raw, acc_raw = compute_metrics(gt, raw)
    wer_clean, cer_clean, acc_clean = compute_metrics(gt, clean)

    rows.append({
        "filename": fname,
        "ground_truth": gt,
        "raw_output": raw,
        "clean_output": clean,
        "WER_raw": wer_raw,
        "CER_raw": cer_raw,
        "Accuracy_raw": acc_raw,
        "WER_clean": wer_clean,
        "CER_clean": cer_clean,
        "Accuracy_clean": acc_clean,
    })

# Save results
df_out = pd.DataFrame(rows)
df_out.to_csv(RESULT_CSV, index=False, encoding="utf-8")

print(f"\n✅ Evaluation complete! Saved to: {RESULT_CSV}")
print(f"Total evaluated files: {len(df_out)}")

# Summary
print("\n📊 SUMMARY")
print("Average Raw Accuracy:", df_out["Accuracy_raw"].mean())
print("Average Clean Accuracy:", df_out["Accuracy_clean"].mean())
print("Improvement:",
      df_out["Accuracy_clean"].mean() - df_out["Accuracy_raw"].mean())
