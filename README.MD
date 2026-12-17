# 🎨 Virtual Painter – Hand Gesture-Based Drawing Application

A real-time virtual painting application built using **Python, OpenCV, and MediaPipe**. It allows users to draw on a virtual canvas using hand gestures without touching a mouse, keyboard, or screen.

## 🚀 Project Overview

Virtual Painter uses computer vision and hand tracking to detect hand landmarks and recognize finger gestures. Users can select colours, draw, erase, and clear the entire canvas using simple hand movements.

## ✨ Features

- **Real-Time Hand Detection:** Detects and tracks hands using MediaPipe.
- **Hand Landmark Tracking:** Identifies 21 hand landmarks.
- **Finger Gesture Recognition:** Recognizes raised fingers to control drawing actions.
- **Colour Selection:** Select different drawing colours using hand gestures.
- **Virtual Drawing:** Draw on the screen using the index finger.
- **Eraser:** Erase unwanted strokes using a hand gesture.
- **Clear Canvas:** Clear the entire drawing canvas with one selection.
- **Live Webcam Interaction:** Displays the drawing directly over the webcam feed.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Computer Vision

## 🖥️ How It Works

1. The webcam captures real-time video.
2. MediaPipe detects the hand and identifies its 21 landmarks.
3. The application tracks the index and middle fingertips.
4. Finger gestures determine whether the user is selecting a toolbar option or drawing.
5. OpenCV processes the drawing canvas and overlays the strokes on the webcam feed.

## 🎮 Gesture Controls

| Hand Gesture | Action |
|---|---|
| Index + Middle fingers raised | Select toolbar options |
| Index finger raised | Draw or erase |
| Select a colour | Change drawing colour |
| Select Eraser | Erase existing strokes |
| Select Clear | Clear the entire canvas |

## 📂 Project Structure

```text
virtual_painter/
│
├── main.py
├── HandTrackingModule.py
├── requirements.txt
├── README.md
└── screenshots/
    ├── virtual_painter.png
    └── drawing_output.png
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/biyajomon11/virtual_painter.git
```

**2. Navigate to the project folder**

```bash
cd virtual_painter
```

**3. Install dependencies**

```bash
pip install opencv-python mediapipe numpy
```

**4. Run the application**

```bash
python main.py
```

Make sure your webcam is connected and accessible.

## 📸 Screenshots

Add your actual project screenshots here:

### Virtual Painter Interface
![Virtual Painter Interface](screenshots/virtual_painter.png)

### Drawing Output
![Drawing Output](screenshots/drawing_output.png)

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Real-time computer vision applications.
- Hand landmark detection and tracking.
- Gesture recognition.
- Image processing using OpenCV.
- Working with webcam video streams.
- Combining multiple computer vision operations.

## 👩‍💻 Author

**Biya Jomon**

- GitHub: [biyajomon11](https://github.com/biyajomon11)
- LinkedIn: [Biya Jomon](https://linkedin.com/in/biya-jomon-7558biya/)

---

⭐ If you find this project interesting, feel free to explore the repository!