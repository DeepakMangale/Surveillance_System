from ultralytics import YOLO
from config import MODEL_NAME

# Load YOLO model
model = YOLO(MODEL_NAME)


def detect(frame):
    """
    Detect objects in a frame.
    """
    return model(frame)