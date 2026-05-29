from typing import TypedDict
from typing import List
from typing import Dict

class RobotState(TypedDict):

    # Raw Inputs
    camera_data: str
    sensor_data: Dict

    # Vision Analysis
    detected_objects: List[str]
    vision_risk: str

    # Sensor Analysis
    sensor_risk: str
    sensor_alerts: List[str]

    # Fusion
    global_risk: str
    environment_summary: str

    # Planning
    decision: str

    # Action
    robot_action: str

    # Reporting
    report: str