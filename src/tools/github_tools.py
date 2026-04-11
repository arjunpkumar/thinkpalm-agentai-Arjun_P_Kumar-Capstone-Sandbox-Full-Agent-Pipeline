import os
from github import Github
from dotenv import load_dotenv

load_dotenv()

class GitHubTools:
    def __init__(self, repo_url: str):
        """
        Parses the repo name from the URL and initializes the GitHub client.
        URL format: https://github.com/username/repository
        """
        self.gh = Github(os.getenv("GITHUB_TOKEN"))
        # Extract 'username/repository' from the URL
        self.repo_path = repo_url.replace("https://github.com/", "").strip("/")
        self.repo = self.gh.get_repo(self.repo_path)

    def list_repository_structure(self) -> str:
        """
        Recursively lists all files in the repository to provide
        the Navigator agent with a full project map.
        """
        contents = self.repo.get_contents("")
        file_list = []
        while contents:
            file_content = contents.pop(0)
            if file_content.type == "dir":
                # Avoid deep diving into hidden or massive folders like .git or node_modules
                if not file_content.path.startswith(('.', 'node_modules', 'venv')):
                    contents.extend(self.repo.get_contents(file_content.path))
            else:
                file_list.append(file_content.path)

        return "\n".join(file_list)

    def read_file(self, file_path: str) -> str:
        """
        Fetches the content of a specific file.
        Crucial for the Auditor agent to review code logic.
        """
        try:
            file_content = self.repo.get_contents(file_path)
            # Decodes the base64 content from GitHub API
            return file_content.decoded_content.decode("utf-8")
        except Exception as e:
            return f"Error reading {file_path}: {str(e)}"