# WaveDJ 🎶✋📹  

![WaveDJ Demo](docs/wavedj-demo.png)  
*Control music with your hands and a camera — be the DJ without touching any hardware!*  

WaveDJ is a **gesture-controlled DJ app** that lets you mix and manipulate audio tracks using only your **hands** and a **webcam**.  
Powered by **MediaPipe**, it tracks your hand landmarks in real-time and maps them to audio parameters like volume, speed, and frequency.  

---

## ✨ Features  
- **Volume Control** → Distance between two hands  
- **Speed Control** → Distance between two fingers on the **left hand**  
- **Frequency Control** → Distance between two fingers on the **right hand**  
- **Track Selection**  
  - 🖐️ Fully open **left hand** → Play **Track 1**  
  - 🖐️ Fully open **right hand** → Play **Track 2**  
- Interactive web interface for uploading and playing audio files  

---

## 🖥️ Demo  
1. Upload two `.mp3` files  
2. Turn on your webcam  
3. Use gestures to **control the music live**  

---

## 🚀 Installation  

### Prerequisites  
- Python 3.8+  
- pip package manager  
- Webcam  

### Clone the Repository  
```bash
git clone https://github.com/your-username/WaveDJ.git
cd WaveDJ
```

### Install Dependencies
```bash
pip install -r requirements.txt
```
(Dependencies: `Flask`, `mediapipe`, `opencv-python`, `numpy`)

---

## ▶️ Usage

Run the Flask server:
```bash
python app.py
```

---

## 🎛️ Controls

| Gesture | Action |
|---------|--------|
| ✋ Distance between both hands | Volume |
| 🤏 Distance between 2 fingers (left hand) | Speed |
| 🤏 Distance between 2 fingers (right hand) | Frequency |
| 🖐️ Open left hand | Play Track 1 |
| 🖐️ Open right hand | Play Track 2 |

---

## 📂 Project Structure
```bash
WaveDJ/
│── app.py
│── templates/
│    └── index.html
│── requirements.txt 
│── README.md      
│── docs/
     └── wavedj-demo.png
```

---

## 🛠️ Tech Stack
- **Frontend**: HTML5, CSS, JavaScript, Web Audio API  
- **Backend**: Python (Flask)  
- **Computer Vision**: MediaPipe, OpenCV

---

## 📜 License  

MIT License. Free to use and modify. 