from crewai import Task
from agents.researcher import researcher

research_task = Task(
    description="Research latest trends and tools in Agentic AI in 2025",
    expected_output="Bullet-point research summary",
    agent=researcher
)
