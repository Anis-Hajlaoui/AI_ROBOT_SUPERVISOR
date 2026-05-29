def analyze_sensors(state):

    alerts = []

    risk = "LOW"

    sensor_data = state["sensor_data"]

    temperature = sensor_data.get("temperature", 0)

    gas = sensor_data.get("gas", False)

    distance = sensor_data.get("distance", 100)

    if temperature > 70:
        alerts.append("High Temperature")

        risk = "HIGH"

    if gas:
        
        alerts.append("Gas Leak")
        risk = "CRITICAL"

    if distance < 20:
        alerts.append("Obstacle Very Close")

        if risk != "CRITICAL":
            risk = "HIGH"

    return {
        "sensor_alerts": alerts,
        "sensor_risk": risk
    }