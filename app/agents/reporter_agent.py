def generate_report(state):

    report = f"""
    ===== ROBOT INCIDENT REPORT =====

    Detected Objects:
    {state["detected_objects"]}

    Sensor Alerts:
    {state["sensor_alerts"]}

    Global Risk:
    {state["global_risk"]}

    Decision:
    {state["decision"]}

    Executed Action:
    {state["robot_action"]}
    """

    return {
        "report": report
    }