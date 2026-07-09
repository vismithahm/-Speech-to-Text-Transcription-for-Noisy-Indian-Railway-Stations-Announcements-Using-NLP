from jiwer import wer, cer

def calculate_metrics(reference, hypothesis):
    w = wer(reference, hypothesis)
    c = cer(reference, hypothesis)

    accuracy = (1 - w) * 100

    return {
        "WER": round(w, 4),
        "CER": round(c, 4),
        "Accuracy %": round(accuracy, 2)
    }
