# 🤖 CrewAI Multi-Agent Research System

A simple yet powerful **Agentic AI system built with CrewAI** where multiple AI agents collaborate to research, analyze, and generate structured reports on any given topic.

This project demonstrates **agent orchestration, task decomposition, and LLM routing** using a clean, modular Python architecture.

---

## 🚀 Features

- Multi-agent collaboration (Researcher, Analyst, Writer)
- Task-based workflow with clear responsibility separation
- Centralized LLM configuration
- Groq-powered ultra-fast inference
- Clean, industry-style project structure
- Easy to extend with RAG, tools, UI, or API layer
- Beginner-friendly but production-aligned design

---

## 🧠 Agents

| Agent | Role | Responsibility |
|------|------|----------------|
| Research Agent | Researcher | Gathers relevant information on the topic |
| Analysis Agent | Analyst | Extracts insights and key findings |
| Writing Agent | Writer | Generates a structured final report |

---

## 📝 Tasks

| Task | Description |
|------|------------|
| Research Task | Collects information about the topic |
| Analysis Task | Analyzes research data and identifies insights |
| Writing Task | Produces a clean, professional report |

---

## 🏗️ Project Structure

```text
CrewAI_Project/
│
├── agents/
│   ├── __init__.py
│   ├── researcher.py
│   ├── analyst.py
│   └── writer.py
│
├── tasks/
│   ├── __init__.py
│   ├── research_task.py
│   ├── analysis_task.py
│   └── writing_task.py
│
├── config/
│   ├── __init__.py
│   └── llm.py
│
├── main.py
├── requirements.txt
└── README.md
````

## 👨‍💻 Author

**Bhushan Sutar**  
Aspiring AI Engineer specializing in **Generative AI** and **Agentic AI systems**.  
Focused on building **scalable, production-grade AI applications** with real-world impact.
