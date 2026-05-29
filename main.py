from app.graph.workflow import graph
import os 
from dotenv import load_dotenv
load_dotenv()

os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGSMITH_PROJECT"] = os.getenv("LANGSMITH_PROJECT")
os.environ["LANGCHAIN_TRACING_V2"] = "true"  # Enable LangSmith tracing


initial_state = {

    "camera_data": "app/vision/test.jpeg",

    "sensor_data": {
        "temperature": 60,
        "gas": False,
        "distance": 15
    }
}


result = graph.invoke(initial_state)

print("\n===== FINAL RESULT =====\n")

for key, value in result.items():

    print(f"\n{key}:\n{value}")