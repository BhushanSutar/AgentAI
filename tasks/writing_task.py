from crewai import Task
from agents.writer import writer

writing_task = Task(
    description="Write a concise professional report",
    expected_output="Well-structured markdown report",
    agent=writer
)
