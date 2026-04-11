import os
from langchain_openai import ChatOpenAI
from src.tools.github_tools import GitHubTools

class Auditor:
    def __init__(self):
        self.llm = ChatOpenAI(
            model="openai/gpt-oss-120b:free",
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            temperature=0
        )

    def analyze_code(self, state: dict):
        repo_url = state['repo_url']
        tools = GitHubTools(repo_url)

        code_context = ""
        for file_path in state['selected_files']:
            content = tools.read_file(file_path)
            code_context += f"\n--- FILE: {file_path} ---\n{content}\n"

        # 2. Flutter-specific architectural prompt
        prompt = f"""
        You are a Senior Flutter Architect. Analyze the following source code snippets 
        to provide a formal Architecture Review.
        
        CODE SNIPPETS:
        {code_context}
        
        Your report must include:
        1. **State Management Analysis**: Identify if the project uses BLoC, Provider, Riverpod, or others based on the imports and logic.
        2. **Domain/Application Layer Review**: Evaluate the structure within `lib/src/application/`. Is it following Clean Architecture principles?
        3. **Dependency Health**: Review `pubspec.yaml` for versioning issues or redundant packages.
        4. **Component Decoupling**: Are the UI components strictly separated from the business logic?
        5. **Critical Recommendations**: Provide 3 technical steps to improve the code's scalability.
        
        Format the output in clean Markdown.
        """

        response = self.llm.invoke(prompt)

        return {
            "final_report": response.content,
            "messages": ["Flutter Auditor has finished the architectural deep-dive."]
        }