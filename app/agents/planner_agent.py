def make_plan(state):

    risk = state["global_risk"]

    if risk == "LOW":

        decision = "CONTINUE_MISSION"

    elif risk == "MEDIUM":

        decision = "SLOW_DOWN_AND_MONITOR"

    elif risk == "HIGH":

        decision = "STOP_AND_ALERT"

    else:

        decision = "EMERGENCY_SHUTDOWN"

    return {
        "decision": decision
    }