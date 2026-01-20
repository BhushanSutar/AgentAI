from crewai import Task
from agents.analyst import analyst

analysis_task = Task(
    description="Analyze research and identify top 5 insights",
    expected_output="Ranked insights with reasoning",
    agent=analyst
)
