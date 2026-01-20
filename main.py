from crewai import Crew
from tasks.research_task import research_task
from tasks.analysis_task import analysis_task
from tasks.writing_task import writing_task

crew = Crew(
    tasks=[research_task, analysis_task, writing_task],
    verbose=True
)

result = crew.kickoff()
print(result)
