import tempfile, os, soundfile as sf

try:
    from faster_whisper import WhisperModel
    FAST = True
except:
    FAST = False


def load_model(model_name="medium", device="cpu"):
    if FAST:
        return ("faster", WhisperModel(model_name, device=device, compute_type="int8"))
    import whisper
    return ("whisper", whisper.load_model(model_name))


def transcribe_numpy(tuple_model, audio_np, sr=16000, forced_language=None):
    backend, model = tuple_model

    # ----------------------------------------------------
    # FASTER WHISPER
    # ----------------------------------------------------
    if backend == "faster":
        seg, info = model.transcribe(
            audio_np,
            beam_size=5,
            vad_filter=True,
            language=forced_language  # <--- FORCE LANGUAGE
        )
        return " ".join([s.text for s in seg]).strip()

    # ----------------------------------------------------
    # NORMAL OPENAI WHISPER
    # ----------------------------------------------------
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    sf.write(tmp.name, audio_np, sr)

    result = model.transcribe(
        tmp.name,
        language=forced_language,   # <--- FORCE LANGUAGE
        temperature=0,
        beam_size=5,
        best_of=5,
        patience=2,
        fp16=False,
    )

    os.unlink(tmp.name)
    return result["text"].strip()
