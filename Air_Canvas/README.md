# 🖐️ Smart Air Canvas — Gesture-Based Drawing System

Draw in the air using only your hand and a webcam ✨
A real-time computer vision application that converts hand gestures into digital strokes.

---

## 🚀 Overview

Smart Air Canvas is a gesture-controlled virtual drawing system built using **Computer Vision and AI hand tracking**. It enables users to draw, erase, clear, and save sketches without touching any physical device — just by moving fingers in the air.

This project demonstrates real-time human–computer interaction using MediaPipe and OpenCV.

---

## 🖼️ Demo

> Replace `demo.png` with your screenshot filename

![Smart Air Canvas Demo](demo.png)

---

## ✨ Features

* 🖐️ Real-time hand tracking
* 🤏 Pinch gesture to draw
* 🎨 Multiple colors
* 🧽 Eraser tool
* 🧹 Clear canvas
* 💾 Save drawing as image
* 🔧 Adjustable brush size
* 🧠 Smooth stroke rendering
* ⚡ Real-time performance

---

## 🧠 How It Works

1. Webcam captures live video
2. MediaPipe detects 21 hand landmarks
3. Finger positions are analyzed
4. Pinch gesture triggers drawing
5. Strokes are rendered on a virtual canvas
6. Canvas overlays on live video

---

## 🏗️ Tech Stack

* **Python**
* **OpenCV** — image processing & UI rendering
* **MediaPipe Hands** — AI hand tracking
* **NumPy** — canvas operations

---

## 📦 Installation

### 1️⃣ Clone the Repository

git clone https://github.com/your-username/air-canvas.git
cd air-canvas

---

### 2️⃣ Create Virtual Environment

#### Windows

python -m venv air_env
air_env\Scripts\activate

#### Mac/Linux

python3 -m venv air_env
source air_env/bin/activate

---

### 3️⃣ Install Dependencies

pip install -r requirements.txt

---

## ▶️ Run the Application

python air_canvas.py

Make sure your webcam is enabled.

---

## 🎮 Controls

### ✏️ Draw

Pinch thumb + index finger together

### 🧽 Erase

Select ERASE tool → pinch

### 🎨 Change Color

Touch color boxes on toolbar

### 🧹 Clear Canvas

Touch CLEAR button

### 💾 Save Drawing

Touch SAVE button

### 🔧 Brush Size

Press + to increase
Press - to decrease

### ❌ Exit

Press ESC

---

## 📁 Project Structure

air-canvas/
│
├── air_canvas.py
├── requirements.txt
├── README.md
├── demo.png
└── .gitignore

---

## 🎯 Use Cases

* Virtual whiteboard
* Touchless interfaces
* Online teaching tools
* Gesture-based applications
* Accessibility solutions
* Interactive installations

---

## ⚠️ Requirements

* Python 3.8 – 3.11 recommended
* Webcam
* Good lighting conditions

---

## 🚧 Future Improvements

* Shape recognition
* Handwriting recognition
* Multi-user support
* Presentation control mode
* Web version
* Mobile integration

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

---

## 📜 License

This project is open source and available under the MIT License.

---

## 👩‍💻 Author

**Janu V**

---

## ⭐ If You Like This Project

Give it a star ⭐ on GitHub — it helps a lot!
