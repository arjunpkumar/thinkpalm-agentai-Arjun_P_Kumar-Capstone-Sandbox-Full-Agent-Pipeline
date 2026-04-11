from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.agents.navigator import Navigator
from src.agents.auditor import Auditor
from langgraph.checkpoint.memory import MemorySaver

def create_graph():
    # 1. Initialize our specialized Flutter agents
    nav = Navigator()
    aud = Auditor()

    # 2. Initialize the StateGraph with our Memory schema (AgentState)
    workflow = StateGraph(AgentState)

    # 3. Add Nodes: These represent the tasks/agents
    # 'navigator' will call nav.plan_analysis
    workflow.add_node("navigator", nav.plan_analysis)

    # 'auditor' will call aud.analyze_code
    workflow.add_node("auditor", aud.analyze_code)

    # 4. Define the Flow (Edges)
    # Start at navigator -> then go to auditor -> then END
    workflow.set_entry_point("navigator")
    workflow.add_edge("navigator", "auditor")
    workflow.add_edge("auditor", END)

    memory = MemorySaver()

    # 5. Compile the graph into a runnable application
    return workflow.compile(checkpointer=memory)