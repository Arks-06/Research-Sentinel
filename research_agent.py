from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
import uuid
from file_manager import save_report
from dotenv import load_dotenv

load_dotenv()

# Agent 1: The Planner
planner = Agent(
    name = "Planner",
    model = Groq(id="llama-3.3-70b-versatile"),
    instructions = [
        "You are a Research Planning Algorithm.",
        "Given a topic, break it into 3 distinct, search-friendly sub-questions.",
        "Return ONLY the 3 questions separated by newlines.",
        "Do not write introductions or bullet points. Just the questions."
    ]
)

# Agent 2: The Researcher
researcher = Agent(
    name="Deep Research Sentinel",
    model=Groq(id="llama-3.3-70b-versatile"),

    tools = [DuckDuckGo()],

    instructions = [
        "Search the web for the specific query provided.",
        "Extract key facts, statistics, and dates.",
        "Provide a concise summary of findings with source links."
    ],
    show_tool_calls = True,
    markdown = True
)

# Agent 3: The Writer
writer = Agent(
    name = "Writer",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "You are a Senior Technical Editor.",
        "You will receive research notes from multiple queries.",
        "Synthesize them into one comprehensive 'Deep Research Report'.",
        "Use Headers (##) for each section.",
        "Ensure the final report is cohesive and professional."
    ],
    markdown=True
)

def conduct_research(topic:str, job_id:str):
    print (f"[{job_id}] PHASE 1: Planning research for {topic}...")
    plan_response = planner.run(topic)
    sub_questions = [line.strip() for line in plan_response.content.split('\n') if line.strip()]
    print(f"[{job_id}] Plan generated: {sub_questions}")

    all_findings = ""
    for i, question in enumerate(sub_questions):
        print(f"[{job_id}] PHASE 2: Researching Q{i+1}: {question}...")
        res = researcher.run(question)
        all_findings += f"\n\n FINDINGS FOR: {question}\n\n{res.content}\n"

    print(f"[{job_id}] PHASE 3: Writing final report...")
    final_report = writer.run(f"Topic: {topic}\n\n Raw Data: \n{all_findings}")

    filepath = save_report(job_id, final_report.content)
    return filepath

if __name__ == "__main__":
    test_id = str(uuid.uuid4())[:8]
    topic = "Impact of Quantum Computing on Cybersecurity"

    conduct_research(topic, test_id)