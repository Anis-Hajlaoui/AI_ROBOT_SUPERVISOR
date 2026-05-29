def make_decision(state):

    risk = state["risk_level"]

    if risk == "LOW":
        decision = "MONITOR"

    elif risk == "MEDIUM":
        decision = "SLOW_DOWN"

    elif risk == "HIGH":
        decision = "STOP_ROBOT"

    else:
        decision = "EMERGENCY_STOP"

    return {
        "decision": decision
    }