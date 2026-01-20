from crewai import Agent
from config.llm import llm

analyst = Agent(
    role="Analysis Agent",
    goal="Analyze research data and extract key insights",
    backstory="Senior data analyst skilled in critical thinking",
    llm=llm,
    verbose=True
)
