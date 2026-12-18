
from crewai import Agent, Task, Crew, LLM

# Connect to Ollama
llm = LLM(
    model="ollama/llama3.2:3b",
    base_url="http://localhost:11434",
    temperature=0
)

# Agent 1: Researcher
researcher = Agent(
    role="Researcher",
    goal="Find three simple AI project ideas",
    backstory="You are an AI project researcher.",
    llm=llm,
    verbose=True
)

# Agent 2: Writer
writer = Agent(
    role="Writer",
    goal="Explain AI project ideas clearly",
    backstory="You are a technical content writer.",
    llm=llm,
    verbose=True
)

# Agent 3: Coder
coder = Agent(
    role="Python Developer",
    goal="Create a working Python calculator",
    backstory="You are a beginner-friendly Python developer.",
    llm=llm,
    verbose=True
)

# Task 1
task1 = Task(
    description="Research three simple AI project ideas.",
    expected_output="Three AI project ideas with brief descriptions.",
    agent=researcher
)

# Task 2
task2 = Task(
    description="Write clear, short explanations for the three AI project ideas from the research task.",
    expected_output="Three project explanations.",
    agent=writer,
    context=[task1]
)

# Task 3
task3 = Task(
    description="Write a complete Python calculator program supporting addition, subtraction, multiplication and division. Include input handling and division-by-zero protection.",
    expected_output="Complete, runnable Python calculator code.",
    agent=coder
)

# Create Crew
crew = Crew(
    agents=[researcher, writer, coder],
    tasks=[task1, task2, task3],
    verbose=True
)

# Execute
result = crew.kickoff()

print("\n========== FINAL OUTPUT ==========")
print(result)
