from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from app.models.incident_model import IncidentAnalysis
from app.prompts.analyzer_prompt import SYSTEM_PROMPT
from app.services.llm_service import llm


parser = PydanticOutputParser(
    pydantic_object=IncidentAnalysis
)


prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        (
            
            "human",

            """
            Analyze this incident:

            {incident}

            {format_instructions}

            """
        )
    ]
)

chain = prompt | llm | parser


def analyze_incident(state):

    incident = state["incident"]

    response = chain.invoke(
        {
            "incident": incident,
            "format_instructions": parser.get_format_instructions()
        }
    )

    return response.model_dump()