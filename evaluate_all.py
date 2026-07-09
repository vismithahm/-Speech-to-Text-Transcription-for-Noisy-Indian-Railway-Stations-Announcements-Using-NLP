import os
import json
from jiwer import wer, cer

PRED_DIR = "predicted_json"
GT_EN_DIR = "ground_truth_english"
GT_HI_DIR = "ground_truth_hindi"

def load_gt(filename):
    if "hin" in filename.lower():
        path = os.path.join(GT_HI_DIR, filename)
    else:
        path = os.path.join(GT_EN_DIR, filename)
    return open(path, "r", encoding="utf-8").read().strip()

for file in os.listdir(PRED_DIR):
    if file.endswith(".json"):
        data = json.load(open(os.path.join(PRED_DIR, file), "r", encoding="utf-8"))
        pred = data.get("clean_text", "")

        base = file.replace(".json", ".txt")
        gt = load_gt(base)

        w = wer(gt, pred)
        c = cer(gt, pred)
        acc = (1 - w) * 100

        print(f"\nFile: {file}")
        print(f"WER: {w:.3f}")
        print(f"CER: {c:.3f}")
        print(f"Accuracy: {acc:.2f}%")
