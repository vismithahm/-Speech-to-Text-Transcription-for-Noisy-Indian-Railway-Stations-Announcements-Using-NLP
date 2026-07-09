import csv
from pathlib import Path

# Folder that contains your ground_truth .txt files
gt_folder = Path("ground_truth")

output_csv = "ground_truth.csv"

rows = []

# Loop through all .txt files in ground_truth
for gt_file in sorted(gt_folder.glob("*.txt")):
    try:
        text = gt_file.read_text(encoding="utf8").strip()
    except:
        text = ""

    rows.append([gt_file.name, text])

# Write CSV
with open(output_csv, "w", newline="", encoding="utf8") as f:
    writer = csv.writer(f)
    writer.writerow(["filename", "ground_truth_text"])  # header
    writer.writerows(rows)

print(f"✅ CSV created successfully: {output_csv}")
print(f"📄 Total GT files exported: {len(rows)}")
