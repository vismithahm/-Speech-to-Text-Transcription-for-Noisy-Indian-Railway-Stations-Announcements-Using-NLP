import re
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0

DEV = re.compile(r'[\u0900-\u097F]')

def detect_language(text):
    if DEV.search(text): return "hi"
    try:
        lang = detect(text)
        return "hi" if lang=="hi" else "en"
    except:
        return "en"
