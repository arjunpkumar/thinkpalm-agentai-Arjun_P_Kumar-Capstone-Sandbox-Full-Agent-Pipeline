# thinkpalm-agentai-Arjun_P_Kumar-Capstone-Sandbox-Full-Agent-Pipeline

🏗️ AI Architecture Review Assistant
An Agentic Pipeline for Automated Repository Analysis

📖 Overview
This tool is an end-to-end AI-powered assistant designed to ingest a GitHub repository, map its structural DNA, and generate a comprehensive architectural report. Unlike static analysis tools, this uses a multi-agent orchestration to "reason" through the codebase, identifying design patterns and structural flaws.

🤖 Agentic Architecture
The system utilizes a Supervisor-Worker pattern implemented via LangChain/LangGraph:

The Repository Navigator (Agent 1): Scans the file tree, identifies key entry points, and determines the tech stack.

The Code Auditor (Agent 2): Performs deep-dives into specific files to analyze logic flow, security posture, and design patterns.

Persistent Memory: Uses a thread-based memory buffer to ensure the Auditor understands the context provided by the Navigator.

🛠️ Tech Stack
Orchestration: LangChain / LangGraph

* **LLM:** openai/gpt-oss-120b:free (via OpenRouter)

Interface: Streamlit (Web UI)

External APIs: GitHub REST API

Language: Python 3.10+

🚀 Features
[x] Recursive Repo Ingestion: Connects via GitHub API to fetch public/private repos.

[x] Agentic Reasoning: Agents "talk" to each other to decide which files are most important.

[x] Automated Report Generation: Outputs a structured Markdown report including:

Component Diagrams (Mermaid.js compatible)

Bottleneck Identification

Refactoring Recommendations

🚦 Getting Started
1. Prerequisites
   A GitHub Personal Access Token (PAT)

OpenAI or Anthropic API Key

2. Installation
   Bash
   git clone https://github.com/arjunpkumar/thinkpalm-agentai-Arjun_P_Kumar-Capstone-Sandbox-Full-Agent-Pipeline.git
   cd thinkpalm-agentai-Arjun_P_Kumar-Capstone-Sandbox-Full-Agent-Pipeline
   pip install -r requirements.txt
3. Configuration
   Create a .env file in the root directory:

Code snippet
GITHUB_TOKEN=your_github_token
OPENAI_API_KEY=your_openai_key
4. Running the App
   Bash
   streamlit run app.py

📸 Screenshots of Working Prototype
      <p align="center">
         <img src="screenshots/1.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/2.png" width="800" alt="FullAgentPipeline">
      </p>    
      <p align="center">
         <img src="screenshots/3.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/4.png" width="800" alt="FullAgentPipeline">
      </p>    
      <p align="center">
         <img src="screenshots/5.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/6.png" width="800" alt="FullAgentPipeline">
      </p>    
      <p align="center">
         <img src="screenshots/7.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/8.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/9.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/10.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/11.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/12.png" width="800" alt="FullAgentPipeline">
      </p>
      <p align="center">
         <img src="screenshots/13.png" width="800" alt="FullAgentPipeline">
      </p>  
