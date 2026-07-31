import cv2

from detector import detect
from config import PERSON_CLASS_ID, CONFIDENCE
from utils import load_alarm, play_alarm, stop_alarm
from config import ALARM_SOUND
from utils import start_recording
from config import RECORDING_FOLDER
from utils import save_log
from config import CSV_FILE

from utils import (
    load_alarm,
    play_alarm,
    stop_alarm,
    save_screenshot,
    start_recording,
    save_log
)

from config import (
    ALARM_SOUND,
    SCREENSHOT_FOLDER,
    CSV_FILE,
    RECORDING_FOLDER,
    

)


# Open Webcam
camera = cv2.VideoCapture(0)
alarm = load_alarm(ALARM_SOUND)

if not camera.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Press 'Q' to quit.")

screenshot_taken = False

video_writer = None
recording = False

while True:

    success, frame = camera.read()

    if not success:
        break

    results = detect(frame)
    person_found = False

    # Loop through detected objects
    for box in results[0].boxes:

        class_id = int(box.cls[0])

        confidence = float(box.conf[0])

        # Ignore everything except person
        if class_id != PERSON_CLASS_ID:
            continue

        # Ignore low confidence detections
        if confidence < CONFIDENCE:
            continue
        person_found = True

        # Get bounding box coordinates
        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        # Draw confidence
        text = f"Person {confidence:.2f}"

        cv2.putText(
            frame,
            text,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )
        if person_found:
            play_alarm(alarm)

            if not screenshot_taken:
                save_screenshot(frame, SCREENSHOT_FOLDER)
                save_log(CSV_FILE)
                screenshot_taken = True
            if not recording:
                video_writer = start_recording(frame,RECORDING_FOLDER)
                recording = True
            video_writer.write(frame)
        else:
            stop_alarm()
            screenshot_taken = False
            if recording:
                video_writer.release()                
                recording = False
                print("Recording stopped")

    cv2.imshow("AI Smart Surveillance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    

if recording:
    video_writer.release()
cv2.destroyAllWindows()