import librosa
import soundfile as sf
import noisereduce as nr
from pathlib import Path

def load_audio(path, sr=16000):
    y, sr = librosa.load(str(path), sr=sr, mono=True)
    return y, sr

def denoise(y, sr=16000):
    if len(y) < sr//4:
        return y
    try:
        noise = y[:sr//2]
        return nr.reduce_noise(y=y, y_noise=noise, sr=sr)
    except:
        return y

def save_wav(path, y, sr=16000):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(path), y, sr)
