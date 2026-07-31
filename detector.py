from ultralytics import YOLO
from config import MODEL_NAME

model = YOLO(MODEL_NAME)


def detect(frame):
    return model(frame)