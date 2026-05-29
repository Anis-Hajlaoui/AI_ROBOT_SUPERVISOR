def execute_robot_action(state):

    decision = state["decision"]

    if decision == "CONTINUE_MISSION":

        robot_action = "MOVE_FORWARD"

    elif decision == "SLOW_DOWN_AND_MONITOR":

        robot_action = "REDUCE_SPEED"

    elif decision == "STOP_AND_ALERT":

        robot_action = "STOP_MOTORS"

    else:

        robot_action = "ACTIVATE_EMERGENCY_PROTOCOL"  

    return {
        "robot_action": robot_action
    }