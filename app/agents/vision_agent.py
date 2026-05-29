from app.vision.detector import detect_objects

def analyze_vision(state):

    image_path = state["camera_data"]
    detections = detect_objects(image_path) # return label and confidence
    detected_objects = []
    risk = "LOW"

    for detection in detections:

        label = detection["label"]

        detected_objects.append(label)

        if label == "person":

            risk = "HIGH"

        elif label == "truck":

            risk = "HIGH"

        elif label == "fire hydrant":

            risk = "MEDIUM"

    return {
        "detected_objects": detected_objects,
        "vision_risk": risk
    }