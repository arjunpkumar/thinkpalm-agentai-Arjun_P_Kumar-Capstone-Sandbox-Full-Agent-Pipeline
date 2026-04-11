import streamlit as st
import os
from dotenv import load_dotenv
import uuid
from src.graph import create_graph
from src.utils.pdf_generator import generate_pdf

# Load environment variables
load_dotenv()

# Page Styling
st.set_page_config(
    page_title="Flutter Architect AI",
    page_icon="🐦",
    layout="wide"
)

# Custom CSS for a professional look
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stStatus {
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

def main():

    # --- 1. INITIALIZE ALL STATE KEYS FIRST ---
    if "thread_id" not in st.session_state:
        st.session_state.thread_id = str(uuid.uuid4())

    if "analysis_done" not in st.session_state:
        st.session_state.analysis_done = False

    if "final_output" not in st.session_state:
        st.session_state.final_output = None

    st.title("🏗️ Flutter AI Architecture Assistant")
    st.subheader("Agentic Code Reviewer for Professional Flutter Repositories")

    # Sidebar for project info and logs
    with st.sidebar:
        st.header("📋 Analysis Logs")
        log_container = st.container()
        st.divider()
        st.info("**Model:** openai/gpt-oss-120b:free\n\n**Framework:** LangGraph + Streamlit")

    # 1. Initialize Session State so data persists across reruns (like downloads)
    if "analysis_done" not in st.session_state:
        st.session_state.analysis_done = False
    if "final_output" not in st.session_state:
        st.session_state.final_output = None

    # User Input
    repo_url = st.text_input(
        "GitHub Repository URL",
        "https://github.com/arjunpkumar/flutter_base",
        placeholder="https://github.com/username/flutter_project",
        help="Paste the full link to a public Flutter repository."
    )

    # 2. Start Button
    if st.button("🚀 Start Architectural Review", type="primary"):
        if not repo_url:
            st.error("Please provide a GitHub URL to continue.")
            return

        if not os.getenv("GITHUB_TOKEN") or not os.getenv("OPENAI_API_KEY"):
            st.error("Missing API Keys! Ensure GITHUB_TOKEN and OPENAI_API_KEY are in your .env file.")
            return

        try:
            config = {"configurable": {"thread_id": st.session_state.thread_id}}
            with st.status("🕵️ Agents are collaborating...", expanded=True) as status:
                initial_state = {
                    "repo_url": repo_url,
                    "file_tree": "",
                    "selected_files": [],
                    "final_report": "",
                    "messages": []
                }

                app = create_graph()

                # Stream the events from LangGraph to show "live" collaboration
                for event in app.stream(initial_state, config=config):
                    for node_name, output in event.items():
                        st.write(f"### 🤖 Agent: {node_name.upper()}")
                        if "messages" in output:
                            for msg in output["messages"]:
                                st.info(msg)
                                with log_container:
                                    st.write(f"✔️ {msg}")

                # Capture and store final state in Session State
                st.session_state.final_output = app.invoke(initial_state, config=config)
                st.session_state.analysis_done = True
                status.update(label="✅ Analysis Complete!", state="complete", expanded=False)

        except Exception as e:
            st.error(f"An error occurred during analysis: {str(e)}")

    # 3. Persistent Results Display
    # This block runs regardless of whether the button was just clicked or the page was reran
    if st.session_state.analysis_done and st.session_state.final_output:
        final_output = st.session_state.final_output

        st.success("Review Generated Successfully!")
        tab1, tab2 = st.tabs(["📝 Architecture Report", "📂 Files Analyzed"])

        with tab1:
            report_content = final_output.get("final_report", "No report generated.")
            st.markdown(report_content)

            st.divider()
            col1, col2 = st.columns(2)

            with col1:
                st.download_button(
                    label="📥 Download Markdown",
                    data=report_content,
                    file_name="flutter_arch_review.md",
                    mime="text/markdown"
                )

            with col2:
                try:
                    pdf_bytes = generate_pdf(report_content)
                    st.download_button(
                        label="📄 Download PDF Report",
                        data=pdf_bytes,
                        file_name="flutter_arch_review.pdf",
                        mime="application/pdf"
                    )
                except Exception as pdf_err:
                    st.warning(f"PDF generation failed: {pdf_err}")

        with tab2:
            st.write("The Navigator focused on these files for the audit:")
            files = final_output.get("selected_files", [])
            if files:
                for f in files:
                    st.code(f)
            else:
                st.write("No specific files were selected.")

if __name__ == "__main__":
    main()