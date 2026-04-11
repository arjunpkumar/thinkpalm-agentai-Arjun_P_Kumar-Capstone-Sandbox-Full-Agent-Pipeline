import os
from langchain_openai import ChatOpenAI
from src.tools.github_tools import GitHubTools

class Navigator:
    def __init__(self):
        """
        Initializes the Navigator using the OSS 120B model.
        Ensure your .env has the correct API Key and the
        OPENAI_API_BASE is set to the provider (e.g., OpenRouter).
        """
        self.llm = ChatOpenAI(
            model="openai/gpt-oss-120b:free",
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1", # Update if using a different provider
            temperature=0
        )

    def plan_analysis(self, state: dict):
        repo_url = state['repo_url']
        # Initialize tools within the node for thread-safety in LangGraph
        tools = GitHubTools(repo_url)

        try:
            tree = tools.list_repository_structure()
        except Exception as e:
            return {"messages": [f"Navigator Error: Failed to fetch repo tree. {str(e)}"]}

        # Refined prompt with your specific Flutter pathing requirements
        prompt = f"""
        You are a Flutter Expert Navigator. Below is the file list for a GitHub repository.
        Identify the 3 to 5 most important files to understand the Flutter architecture.
        
        Prioritize:
        - `pubspec.yaml` (Dependencies & metadata)
        - `lib/main_dev.dart` or `lib/main.dart` (App entry point)
        - `lib/src/application/model/` or `lib/src/application/bloc` (State management/Data)
        - Any core navigation or routing files.
        
        FILE LIST:
        {tree}
        
        Return ONLY the file paths as a comma-separated list. No preamble, no explanation.
        """

        response = self.llm.invoke(prompt)

        # CLEANING LOGIC:
        # OSS models sometimes wrap output in backticks or add introductory text.
        content = response.content.strip()

        # 1. Remove Markdown code blocks if present
        if "```" in content:
            content = content.split("```")[1].replace("text", "").strip()

        # 2. Split and clean individual paths
        selected_files = [f.strip() for f in content.split(",") if f.strip()]

        return {
            "file_tree": tree,
            "selected_files": selected_files,
            "messages": [f"Navigator identified Flutter core: {', '.join(selected_files)}"]
        }