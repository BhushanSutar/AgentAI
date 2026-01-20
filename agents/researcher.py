from crewai import Agent
from config.llm import llm

researcher = Agent(
    role="Research Agent",
    goal="Find accurate and latest information on a topic",
    backstory="Expert internet researcher and data gatherer",
    llm=llm,
    verbose=True
)
