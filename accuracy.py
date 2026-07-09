import json
from jiwer import wer, cer

def load_json(path):
    return json.load(open(path, "r", encoding="utf8"))

def calculate_accuracy(reference, hypothesis):
    w = wer(reference, hypothesis)
    c = cer(reference, hypothesis)
    accuracy = (1 - w) * 100
    return {
        "WER": round(w, 4),
        "CER": round(c, 4),
        "Accuracy %": round(accuracy, 2)
    }

def evaluate_json(json_path, ground_truth):
    data = load_json(json_path)
    predicted = data["clean_text"]
    return calculate_accuracy(ground_truth, predicted)
