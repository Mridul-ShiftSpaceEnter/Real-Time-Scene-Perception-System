# Real-Time-Scene-Perception-System
# 🚀 Real-Time Scene Perception System for Visually Impaired Individuals

## Empowering Independence Through AI-Powered Spatial Audio Feedback

[![GitHub license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-ultralytics-green)](https://docs.ultralytics.com/)
[![Gradio UI](https://img.shields.io/badge/UI-Gradio-orange)](https://www.gradio.app/)

---

### Vision Statement

Navigating the world can be challenging for visually impaired individuals. This project aims to bridge that gap by providing a real-time, AI-driven scene perception system that verbally describes the immediate environment, fostering greater independence and safety. Imagine having an intelligent companion that tells you "⚠️ Warning! Car very close on your left" or "Two people nearby ahead." This system turns visual data into actionable audio insights.

---

## ✨ Features

*   **👁️ Real-Time Object Detection:** Utilizes state-of-the-art YOLOv8 object detection to identify a wide range of objects (persons, vehicles, animals, etc.) in a live camera feed.
*   **🔊 Intelligent Audio Feedback:** Converts visual information into clear, natural-language speech announcements.
*   **📍 Spatial Awareness:** Identifies the precise location of objects relative to the user (e.g., "ahead," "on your left," "on your right").
*   **📏 Proximity Estimation:** Provides crucial distance cues, describing objects as "very close," "close," "nearby," or "far" based on their perceived size in the frame.
*   **🚨 Urgency Alerts:** Prioritizes critical objects (like cars or people) and those in close proximity, delivering "Warning!" announcements with higher priority and speech rate.
*   **📊 Grouped Announcements:** Intelligently groups similar objects in the same area to avoid repetitive speech (e.g., "Three cars ahead" instead of "Car ahead, car ahead, car ahead").
*   **⚙️ Customizable Speech Settings:** Adjust speech rate in real-time via the intuitive Gradio web interface.
*   **🌐 User-Friendly Web UI (Gradio):** Provides a clear visual feed with bounding boxes, an announcement log, and system statistics, making it easy for sighted assistants or developers to monitor.
*   **✅ Robust System Health Monitoring:** Pre-flight checks ensure all dependencies (Python, OpenCV, PyTorch, Camera, YOLO model) are ready before startup.

---

## 💡 How It Works

The system operates as a multi-modal pipeline:

1.  **Camera Input:** Captures video frames from a connected webcam.
2.  **Object Detection:** Frames are fed into a YOLOv8 model, which identifies objects and their bounding boxes with confidence scores.
3.  **Spatial Mapping:** Each detected object's bounding box is analyzed to determine its position within three distinct zones: left, center, and right.
4.  **Proximity & Urgency Analysis:** Object size (area ratio) is used to estimate proximity and assign urgency levels. Priority objects (configured in `config.py`) also trigger urgency.
5.  **Temporal Gating & Aggregation:** To prevent overwhelming the user, announcements are gated by a cooldown period. Multiple similar objects in the same spatial zone are intelligently grouped and counted.
6.  **Speech Synthesis:** A Python Text-to-Speech (pyttsx3) engine converts the processed information into clear, descriptive audio announcements, with urgent alerts taking priority.
7.  **Gradio UI:** All visual output (annotated frames, logs, stats) is displayed in an interactive web interface.


---

## 📸 Screenshots

Here's a glimpse of the system's interactive Gradio interface:
<img width="1024" height="1024" alt="image" src="https://github.com/user-attachments/assets/9ea84fe8-bddf-48fa-ab48-3f8cf7c53613" />


🛠️ Installation & Setup

To run this project locally, follow these steps:

Clone the Repository:

code
Bash
download
content_copy
expand_less
git clone https://github.com/Mridul-ShiftSpaceEnter/Real-Time-Scene-Perception-System.git
cd Real-Time-Scene-Perception-System


Create a Virtual Environment (Recommended):

code
Bash
download
content_copy
expand_less
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate


Install Dependencies:

code
Bash
download
content_copy
expand_less
pip install -r requirements.txt

(If you don't have a requirements.txt yet, create one by running pip freeze > requirements.txt after installing all dependencies like opencv-python, ultralytics, gradio, pyttsx3, torch)

Download YOLOv8 Model:
The ultralytics library usually handles this automatically on the first run of the ObjectDetector. Ensure you have an internet connection. By default, the system uses yolov8s.pt (small model for good balance of speed and accuracy, configurable in config.py).

Run the System:

code
Bash
download
content_copy
expand_less
python main.py

The Gradio web interface will launch in your default browser at http://localhost:7860.



⚙️ Configuration

The config.py file allows you to customize various aspects of the system:

CAMERA_INDEX: Adjust if you have multiple cameras.

YOLO_MODEL: Change to yolov8n.pt for faster but less accurate detection, or yolov8m.pt for higher accuracy (requires more powerful hardware).

CONFIDENCE_THRESHOLD: Adjust the detection confidence level.

PRIORITY_CLASSES: Define objects that should always trigger urgent alerts.

SPEECH_RATE, SPEECH_VOLUME: Control the voice output.

LEFT_ZONE_END, RIGHT_ZONE_START: Define spatial boundaries.


🤝 Contributing

This project is part of a final year endeavor, but contributions and suggestions are always welcome! If you have ideas for improvements, new features, or bug fixes, please feel free to:

Open an issue

Submit a pull request


📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

