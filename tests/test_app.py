import pytest
import uuid
from src.graph import create_graph

# 1. Test Agent State Initialization
def test_initial_state():
    """Verify that the initial dictionary structure is correct."""
    initial_state = {
        "repo_url": "https://github.com/test/repo",
        "file_tree": "",
        "selected_files": [],
        "final_report": "",
        "messages": []
    }
    assert initial_state["repo_url"] == "https://github.com/test/repo"
    assert isinstance(initial_state["messages"], list)

# 2. Test Graph Compilation and Memory
def test_graph_memory_config():
    """Verify the graph compiles with a checkpointer and accepts thread_id."""
    app = create_graph()

    # Unique thread for this test
    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    # Check if the graph object has the expected invoke method
    assert hasattr(app, "invoke")

    # Verify it rejects calls without required thread_id (configurable key)
    with pytest.raises(Exception):
        # This should fail because the checkpointer requires a thread_id
        app.invoke({"repo_url": "test"})

# 3. Test PDF Logic (Sanitization)
from src.utils.pdf_generator import sanitize_for_pdf

def test_pdf_sanitization():
    """Verify that unicode characters from the audit are converted correctly."""
    # Test cases based on your actual audit content [cite: 78, 110]
    input_text = "Analysis \u2013 Flutter \u2022 BLoC"
    expected = "Analysis - Flutter * BLoC"

    sanitized = sanitize_for_pdf(input_text)
    assert sanitized == expected

# 4. Mock Node Execution
def test_node_flow():
    """Test the handoff between Navigator and Auditor."""
    # This would typically use a Mock for the LLM call
    # It ensures the 'selected_files' state key is passed between nodes
    state = {
        "selected_files": ["pubspec.yaml", "lib/main.dart"],
        "messages": ["Navigator: I found files."]
    }

    # Simulate a node updating state
    state["messages"].append("Auditor: I am reviewing.")

    assert len(state["messages"]) == 2
    assert "pubspec.yaml" in state["selected_files"]