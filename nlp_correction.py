import re

try:
    import language_tool_python
    tool = language_tool_python.LanguageTool("en-US")
except:
    tool = None

def correct_text_en(text):
    if not tool: return text
    matches = tool.check(text)
    return language_tool_python.utils.correct(text, matches)

# Hindi simple normalization + templates
MAP_HI = {
    "प्लात्फ": "प्लेटफ़ॉर्म",
    "नम्बर": "नंबर",
    "गाडी": "गाड़ी",
}

def correct_text_hi(text):
    t = text
    for k,v in MAP_HI.items():
        t = t.replace(k, v)

    # Fix number spacing
    t = re.sub(r"(\d)\s+(\d)", r"\1\2", t)

    # Basic template
    m = re.search(r"(\d{4,6})", t)
    if m:
        train = m.group(1)
        return f"ध्यान दें! गाड़ी संख्या {train} का प्रसारण सुनाया जा रहा है। कृपया प्लेटफ़ॉर्म पर सावधानी रखें।"

    return "ध्यान दें! " + t
