# Speech-to-Text-Conversion-for-Indian-Railway-Announcements-using-Whisper-model


## 📌 Overview

This project focuses on developing an intelligent Speech-to-Text (STT) system capable of accurately transcribing noisy Indian railway announcements. Railway station announcements are often affected by environmental noise, overlapping conversations, train sounds, and reverberation, which significantly reduce the performance of conventional Automatic Speech Recognition (ASR) systems. This project leverages Natural Language Processing (NLP), audio preprocessing, and deep learning-based speech recognition techniques to improve transcription accuracy in such challenging acoustic environments.

---

## 🎯 Problem Statement

Public announcement systems in Indian railway stations operate in highly noisy environments, making it difficult for traditional speech recognition systems to accurately convert speech into text. Background noise, varying speaker accents, and multilingual announcements often result in poor transcription quality, affecting accessibility and automated information systems.

---

## 💡 Solution

The proposed system preprocesses noisy audio by applying speech enhancement and noise reduction techniques before passing the processed audio to an Automatic Speech Recognition (ASR) model. The generated text is further refined using NLP-based post-processing to improve readability and transcription accuracy.

---

## ✨ Features

- Speech-to-Text transcription from railway announcements
- Noise reduction and speech enhancement
- Audio preprocessing and feature extraction
- Deep Learning-based Automatic Speech Recognition
- NLP-based text post-processing
- Improved transcription accuracy in noisy environments
- Modular and scalable pipeline

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| NLP | Hugging Face Transformers, NLTK |
| Speech Recognition | Whisper / Wav2Vec2 |
| Audio Processing | Librosa, PyDub |
| Noise Reduction | Noisereduce |
| Deep Learning | PyTorch |
| Development Environment | Jupyter Notebook, VS Code |

---

## ⚙️ System Workflow

```
Noisy Railway Announcement Audio
              │
              ▼
Audio Preprocessing
(Resampling & Normalization)
              │
              ▼
Noise Reduction
              │
              ▼
Feature Extraction
(MFCC / Spectrogram)
              │
              ▼
Automatic Speech Recognition
(Whisper / Wav2Vec2)
              │
              ▼
NLP-based Text Processing
              │
              ▼
Final Text Transcription
```

---


## 🚀 Installation

```bash
git clone https://github.com/yourusername/Speech-To-Text-Railway.git

cd Speech-To-Text-Railway

pip install -r requirements.txt
```



## ▶️ Usage

1. Add the noisy railway announcement audio file.
2. Run the preprocessing module.
3. Execute the speech recognition model.
4. View the generated transcription.
5. Evaluate transcription accuracy using WER and CER metrics.

---

## 📊 Evaluation Metrics

- Word Error Rate (WER)
- Character Error Rate (CER)
- Signal-to-Noise Ratio (SNR)
- Transcription Accuracy



## 📸 Results

- Model prediction
- Final transcription


## 🔮 Future Enhancements

- Real-time railway announcement transcription
- Support for multiple Indian languages
- Translation into regional languages
- Speaker identification
- Cloud deployment
- Mobile application integration



## 👩‍💻 Contributors

- Vismitha H M

## 📜 License

This project is intended for educational and research purposes.
