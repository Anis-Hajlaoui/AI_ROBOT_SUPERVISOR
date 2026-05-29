import cv2

from ultralytics import YOLO
from app.vision.detector import detect_objects

model = YOLO("yolov8n.pt")

def realtime_detection():

    cap = cv2.VideoCapture(0)

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model(frame)

        annotated_frame = results[0].plot()
        # detect_objects(frame)

        cv2.imshow(
            "AI Robot Vision",
            annotated_frame
        )

        key = cv2.waitKey(1)

        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()