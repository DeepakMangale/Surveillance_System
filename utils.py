import pygame
import os
from datetime import datetime
import cv2
import csv

pygame.mixer.init()


def load_alarm(sound_path):
    """
    Load the alarm sound.
    """
    return pygame.mixer.Sound(sound_path)


def play_alarm(sound):

    if not pygame.mixer.get_busy():
        sound.play()


def stop_alarm():

    pygame.mixer.stop()

def save_screenshot(frame, folder):

    # Create folder if it doesn't exist
    os.makedirs(folder, exist_ok=True)

    # Current date and time
    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.jpg")

    # Complete path
    path = os.path.join(folder, filename)

    # Save image
    cv2.imwrite(path, frame)

    print("Screenshot Saved:", filename)


def start_recording(frame, folder):

    import os
    from datetime import datetime

    os.makedirs(folder, exist_ok=True)

    height, width = frame.shape[:2]

    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.mp4")

    path = os.path.join(folder, filename)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        path,
        fourcc,
        20,
        (width, height)
    )

    print("Recording Started:", filename)

    return writer

def save_log(csv_file):

    # Create logs folder if it doesn't exist
    os.makedirs(os.path.dirname(csv_file), exist_ok=True)

    # Check if file already exists
    file_exists = os.path.exists(csv_file)

    with open(csv_file, "a", newline="") as file:

        writer = csv.writer(file)

        # Write header only once
        if not file_exists:
            writer.writerow(["Date", "Time", "Event"])

        now = datetime.now()

        writer.writerow([
            now.strftime("%d-%m-%Y"),
            now.strftime("%H:%M:%S"),
            "Person Detected"
        ])

    print("Log Saved")