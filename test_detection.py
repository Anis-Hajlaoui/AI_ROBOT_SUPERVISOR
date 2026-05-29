from app.vision.detector import detect_objects

detections = detect_objects("app/vision/test.jpeg")

print("\n=== DETECTIONS ===\n")

for detection in detections:
    print(detection)

