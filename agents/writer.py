from crewai import Agent
from config.llm import llm

writer = Agent(
    role="Writing Agent",
    goal="Convert insights into clean structured report",
    backstory="Professional technical writer",
    llm=llm,
    verbose=True
)
