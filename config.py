"""
Configuration file for Real-Time Scene Perception System
"""

# === CAMERA SETTINGS ===
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS_TARGET = 30

# === OBJECT DETECTION SETTINGS ===
YOLO_MODEL = "yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.55
FRAME_SKIP = 2

# === SPATIAL MAPPING ===
LEFT_ZONE_END = 0.33
RIGHT_ZONE_START = 0.67

# === PROXIMITY URGENCY ===
URGENCY_THRESHOLD = 0.15

# === TEMPORAL GATING ===
ANNOUNCEMENT_COOLDOWN = 2.0
OBJECT_PERSISTENCE_TIME = 3.0

# === SPEECH SETTINGS ===
SPEECH_RATE = 150
SPEECH_VOLUME = 0.99

# === UI SETTINGS ===
UI_THEME = "soft"
SHOW_CONFIDENCE = True
SHOW_FPS = True

# === PRIORITY OBJECTS ===
PRIORITY_CLASSES = [
    "person",
    "car", 
    "truck",
    "bus",
    "motorcycle",
    "bicycle",
    "dog",
    "cat",
    "pen",
    "pencil",
    "book",
    "cell phone",
    "knife",     
    "mouse",
    "remote",  
    "keyboard",
    "laptop"
]

# === COLOR SCHEME (BGR format for OpenCV) ===
COLORS = {
    "urgent": (0, 0, 255),
    "normal": (0, 255, 0),
    "background": (30, 30, 30),
    "text": (255, 255, 255)
}