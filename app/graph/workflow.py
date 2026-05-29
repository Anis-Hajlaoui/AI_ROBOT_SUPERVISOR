from langgraph.graph import StateGraph
from langgraph.graph import END

from app.graph.state import RobotState

from app.agents.vision_agent import analyze_vision
from app.agents.sensor_agent import analyze_sensors
from app.agents.fusion_agent import fuse_information
from app.agents.planner_agent import make_plan
from app.agents.action_agent import execute_robot_action
from app.agents.reporter_agent import generate_report


workflow = StateGraph(RobotState)

# Nodes
workflow.add_node("vision", analyze_vision)

workflow.add_node("sensor", analyze_sensors)

workflow.add_node("fusion", fuse_information)

workflow.add_node("planner", make_plan)

workflow.add_node("action", execute_robot_action)

workflow.add_node("reporter", generate_report)

# Entry
workflow.set_entry_point("vision")

# Flow
workflow.add_edge("vision", "sensor")

workflow.add_edge("sensor", "fusion")

workflow.add_edge("fusion", "planner")

workflow.add_edge("planner", "action")

workflow.add_edge("action", "reporter")

workflow.add_edge("reporter", END)

graph = workflow.compile()