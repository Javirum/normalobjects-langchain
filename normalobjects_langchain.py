import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain.tools import tool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from typing import List, Dict
from tools import consult_demogorgon, check_hawkins_records, cast_interdimensional_spell, gather_party_wisdom, consult_eleven, mind_flayer_intel, tools
from tool_tracker import ToolUsageTracker
from environmental_impact import EnvironmentalImpactCalculator
 
load_dotenv()
 
# Initialize LLM
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in environment variables. Please create a .env file with your API key.")

llm = ChatOpenAI(
    model="gpt-4o-mini", 
    temperature=0.7
)

tools = [consult_demogorgon, check_hawkins_records, cast_interdimensional_spell, gather_party_wisdom, consult_eleven, mind_flayer_intel]

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that investigates complaints about the Upside Down from Stranger Things. Use the available tools to research and respond to complaints."),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

tracker = ToolUsageTracker()

agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    callbacks=[tracker]
)

# Sample complaints
complaints = [
    "Why do demogorgons sometimes eat people and sometimes don't?",
    "The portal opens on different days—is there a schedule?",
    "Why can some psychics see the Downside Up and others can't?",
    "Why do creatures and power lines react so strangely together?",
    "A Demogorgon is loose in Hawkins Lab — can Eleven stop it with her powers?",
    "There's a new portal opening at the school and it won't close. Can Eleven seal it?",
    "Someone is trapped in the Upside Down — can Eleven locate them with remote viewing?",
]

def handle_complaint(complaint: str) -> str:
    """Handle a single complaint"""
    print(f"\n{'='*60}")
    print(f"COMPLAINT: {complaint}")
    print(f"{'='*60}\n")
    result = agent_executor.invoke({"input": complaint}, config={"callbacks": [tracker]})
    return result["output"]

print("Testing agent with sample complaints...\n")
for complaint in complaints[4:]:
    response = handle_complaint(complaint)
    print(f"\nRESPONSE: {response}\n")

# Print tool usage stats
print("\n=== Tool Usage Analysis ===")
stats = tracker.get_statistics()
print(f"Total tool calls: {stats['total_tool_calls']}")
print(f"Tool usage counts: {stats['tool_counts']}")
print(f"Most used tool: {stats['most_used']}")

impact_calculator = EnvironmentalImpactCalculator(model="gpt-4o-mini")
impact_calculator.print_report(tracker.prompt_tokens, tracker.completion_tokens, tracker.llm_calls)

print("\n=== Logged Solutions ===")
for i, sol in enumerate(stats["solutions"], 1):
    print(f"\n--- Solution {i} ---")
    print(f"Complaint: {sol['complaint']}")
    print(f"Solution: {sol['solution']}")
