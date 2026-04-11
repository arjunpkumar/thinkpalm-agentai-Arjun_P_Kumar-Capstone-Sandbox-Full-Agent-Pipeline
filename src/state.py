from typing import TypedDict, List, Annotated
import operator

class AgentState(TypedDict):
    # Input from user
    repo_url: str
    # Navigator outputs
    file_tree: str
    selected_files: List[str]
    # Auditor outputs
    final_report: str
    # Conversation log for UI/Debugging
    messages: Annotated[List[str], operator.add]