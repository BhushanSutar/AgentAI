from crewai import LLM

llm = LLM(
    model="groq/llama-3.1-8b-instant",
    temperature=0.3
)