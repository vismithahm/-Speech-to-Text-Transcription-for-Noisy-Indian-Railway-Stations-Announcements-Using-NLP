""" import json
from pathlib import Path
import pandas as pd

# Folder containing accuracy JSON files
accuracy_folder = Path("outputs")

accuracy_files = list(accuracy_folder.glob("*_accuracy.json"))

if not accuracy_files:
    print("❌ No accuracy files found in outputs/")
    exit()

records = []

for file in accuracy_files:
    data = json.load(open(file, "r", encoding="utf8"))
    records.append({
        "file": data.get("file", ""),
        "Accuracy %": data.get("Accuracy %", 0),
        "WER": data.get("WER", 0),
        "CER": data.get("CER", 0)
    })

# Convert to DataFrame
df = pd.DataFrame(records)

# Calculate overall metrics
overall_accuracy = df["Accuracy %"].mean()
overall_wer = df["WER"].mean()
overall_cer = df["CER"].mean()

print("\n==============================")
print("📊 OVERALL MODEL PERFORMANCE")
print("==============================")
print(f"Files evaluated: {len(df)}")
print(f"Average Accuracy: {overall_accuracy:.2f}%")
print(f"Average WER: {overall_wer:.4f}")
print(f"Average CER: {overall_cer:.4f}")

print("\n==============================")
print("📄 INDIVIDUAL FILE RESULTS")
print("==============================")
print(df.to_string(index=False))

# Optionally save summary as CSV
df.to_csv("overall_accuracy_summary.csv", index=False)
print("\nCSV saved: overall_accuracy_summary.csv") """


import json
from pathlib import Path

accuracy_folder = Path("outputs")

accuracy_files = list(accuracy_folder.glob("*_accuracy.json"))

if not accuracy_files:
    print("❌ No accuracy files found in outputs/")
    exit()

total_acc = 0
total_wer = 0
total_cer = 0
count = 0

for file in accuracy_files:
    data = json.load(open(file, "r", encoding="utf8"))

    acc = data.get("Accuracy %", None)
    wer = data.get("WER", None)
    cer = data.get("CER", None)

    if acc is not None:
        total_acc += acc
        total_wer += wer
        total_cer += cer
        count += 1

# Final results
overall_accuracy = total_acc / count
overall_wer = total_wer / count
overall_cer = total_cer / count

print("\n==============================")
print("📊 OVERALL MODEL PERFORMANCE")
print("==============================")
print(f"Files evaluated: {count}")
print(f"✨ Overall Accuracy: {overall_accuracy:.2f}%")
print(f"📉 Average WER: {overall_wer:.4f}")
print(f"✏ Average CER: {overall_cer:.4f}")
print("==============================\n")
