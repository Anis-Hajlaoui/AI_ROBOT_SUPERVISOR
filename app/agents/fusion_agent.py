def fuse_information(state):

    vision_risk = state["vision_risk"]

    sensor_risk = state["sensor_risk"]

    detected_objects = state["detected_objects"]

    sensor_alerts = state["sensor_alerts"]

    risk_levels = {
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3,
        "CRITICAL": 4
    }

    max_risk = max (
        risk_levels[vision_risk],
        risk_levels[sensor_risk]
    )

    reverse_risk = {
        1: "LOW",
        2: "MEDIUM",
        3: "HIGH",
        4: "CRITICAL"
    }

    global_risk = reverse_risk[max_risk]

    summary = f"""
    Objects detected: {detected_objects}

    Sensor alerts: {sensor_alerts}

    Final global risk: {global_risk}
    """

    return {
        "global_risk": global_risk,
        "environment_summary": summary
    }