<div align="center">

# 🖼️➡️🔊 Image Reader

### 👓 Turn any image into speech: it reads the text out loud for you

*Snap it 📸 → Read it 🧠 → Hear it 🔊*

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![EasyOCR](https://img.shields.io/badge/EasyOCR-Text_Recognition-FF6F00?style=for-the-badge&logo=pytorch&logoColor=white)](https://github.com/JaidedAI/EasyOCR)
[![pyttsx3](https://img.shields.io/badge/pyttsx3-Text_to_Speech-4CAF50?style=for-the-badge&logo=python&logoColor=white)](https://pypi.org/project/pyttsx3/)
[![Offline](https://img.shields.io/badge/Speech-Works_Offline-blueviolet?style=for-the-badge)](#-why-image-reader)

[✨ Features](#-features) •
[⚙️ How It Works](#️-how-it-works) •
[🚀 Getting Started](#-getting-started) •
[🧪 Example](#-example) •
[🗺️ Roadmap](#️-roadmap)

</div>

---

## 📖 About

**Image Reader** is a lightweight Python tool that **sees text in an image and speaks it aloud**. Give it a photo of a page, a sign, a screenshot, or a poster. It uses **deep-learning OCR** ([EasyOCR](https://github.com/JaidedAI/EasyOCR)) to find and recognise every piece of text, then reads it out with a **text-to-speech engine** ([pyttsx3](https://pypi.org/project/pyttsx3/)).

The whole pipeline is about **15 lines of Python**: a small, readable example of chaining computer vision with speech synthesis.

### 💡 Why Image Reader?

- ♿ **Accessibility:** helps people with visual impairments or reading difficulties access printed text
- 📚 **Hands-free reading:** listen to notes, documents, or screenshots instead of reading them
- 🔌 **Offline speech:** pyttsx3 uses your system's built-in voices, so there are no API keys and no internet needed to speak
- 🎓 **Learning project:** a clear, minimal introduction to OCR and TTS in Python

---

## ✨ Features

| | Feature | Details |
|---|---|---|
| 🔍 | **Deep-learning OCR** | Detects and recognises text with EasyOCR's neural networks |
| 🗣️ | **Text-to-speech** | Reads the extracted text aloud with pyttsx3 |
| 🐢 | **Comfortable pace** | Speech rate set to **125 words per minute** for clear listening |
| 🧩 | **Smart joining** | Merges every detected text block into one flowing sentence |
| 🖥️ | **Cross-platform voices** | Uses SAPI5 on Windows 🪟, NSSpeechSynthesizer on macOS 🍎, and eSpeak on Linux 🐧 |
| 🪶 | **Tiny and simple** | A single script, easy to read, change, and extend |

---

## ⚙️ How It Works

```mermaid
flowchart LR
    A[📂 Image path<br/>entered by user] --> B[🧠 EasyOCR Reader<br/>detects text regions]
    B --> C[📝 Recognised text<br/>+ boxes + confidence]
    C --> D[🧩 Join text<br/>into one string]
    D --> E[🔊 pyttsx3 engine<br/>125 wpm]
    E --> F[👂 You hear it!]
```

<details>
<summary><b>🔍 Under the hood: click to expand</b></summary>

<br>

1. **Initialise TTS:** `pyttsx3.init()` creates a speech engine, and the rate is set to `125`.
2. **Load OCR:** `easyocr.Reader(["en"])` loads the English detection and recognition models once, so they can be reused.
3. **Read the image:** `reader.readtext(path)` returns a list of results, one per text block:
   ```python
   [
     ([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], "Hello", 0.98),  # (bounding box, text, confidence)
     ...
   ]
   ```
4. **Extract the text:** `text_extraction()` takes the text (`obj[1]`) from each result and joins the pieces with spaces.
5. **Speak:** `engine.say(...)` queues the text and `engine.runAndWait()` plays it.

</details>

---

## 🚀 Getting Started

### 📋 Prerequisites

- 🐍 Python 3.8+
- 🔈 Speakers or headphones
- 🐧 **Linux only:** install eSpeak for pyttsx3 → `sudo apt install espeak-ng`

### 📦 Installation

```bash
# 1️⃣ Clone the repo
git clone https://github.com/paritosh264/image_reader.git
cd image_reader

# 2️⃣ (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3️⃣ Install dependencies
pip install easyocr pyttsx3
```

> ⏳ **First run:** EasyOCR downloads its model files automatically the first time it runs, so the first run takes longer. Later runs are faster.

> ⚡ **Got a GPU?** EasyOCR uses [PyTorch](https://pytorch.org/) and runs much faster with a CUDA GPU. On a CPU it still works, just more slowly.

### ▶️ Run it

```bash
python ocr_research.py
```

When prompted, enter the path to your image:

```
enyter the path of file  photos/notice.jpg
```

…and listen! 🎧

---

## 🧪 Example

| 🖼️ Input image | 📝 Text found | 🔊 What you hear |
|---|---|---|
| A photo of a sign that says **"NO PARKING"** above **"Tow-Away Zone"** | `["NO PARKING", "Tow-Away Zone"]` | *"NO PARKING Tow-Away Zone"* |

<details>
<summary><b>🖨️ Want to see the text too? Click here</b></summary>

<br>

Uncomment the last line of `ocr_research.py` to print the text as well as speaking it:

```python
print(text_extraction(output))
```

Or uncomment `#print(output)` to see the raw OCR results, including bounding boxes and confidence scores.

</details>

---

## 🎛️ Customisation

<details>
<summary><b>🌍 Read other languages</b></summary>

<br>

EasyOCR supports **80+ languages**. Pass their codes to the reader:

```python
img_reader = oc.Reader(["en", "hi"])   # English + Hindi
```

See the [full language list](https://www.jaided.ai/easyocr/).

</details>

<details>
<summary><b>🐇 Change the speaking speed</b></summary>

<br>

```python
engine.setProperty('rate', 175)   # faster
engine.setProperty('rate', 100)   # slower
```

</details>

<details>
<summary><b>🎙️ Switch the voice</b></summary>

<br>

```python
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)   # try a different installed voice
```

</details>

<details>
<summary><b>💾 Save the speech to an audio file</b></summary>

<br>

```python
engine.save_to_file(text_extraction(output), 'output.mp3')
engine.runAndWait()
```

</details>

---

## 🗂️ Project Structure

```
image_reader/
└── 🐍 ocr_research.py    # OCR + text-to-speech pipeline
```

---

## 🛠️ Tech Stack

| Purpose | Library |
|---|---|
| 👁️ Optical character recognition | [EasyOCR](https://github.com/JaidedAI/EasyOCR) (built on [PyTorch](https://pytorch.org/)) |
| 🔊 Text-to-speech | [pyttsx3](https://pypi.org/project/pyttsx3/) |

---

## 🗺️ Roadmap

- [ ] 📷 Read text live from the webcam
- [ ] 🖱️ Simple GUI with a file picker (Tkinter or Streamlit)
- [ ] 🌍 Choose the language from the command line
- [ ] 🎯 Skip low-confidence results to avoid reading noise
- [ ] 📄 Support PDFs and multi-page documents
- [ ] 💾 Option to export the text or audio
- [ ] 📦 `requirements.txt` and command-line arguments (`python ocr_research.py image.jpg`)

---

## 🤝 Contributing

Got an idea? Contributions are welcome! 💡

1. 🍴 Fork the repo
2. 🌿 Create a branch: `git checkout -b feature/cool-idea`
3. 💾 Commit your changes: `git commit -m "Add cool idea"`
4. 🚀 Push the branch: `git push origin feature/cool-idea`
5. 🔃 Open a Pull Request

---

<div align="center">

### 👨‍💻 Made by [Kumar Paritosh](https://github.com/paritosh264)

⭐ **Found it useful? Drop a star!** ⭐

</div>
