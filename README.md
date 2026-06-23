# mobility-agent
Urban Mobility Research Agent built with Google Antigravity SDK for Kaggle Capstone
# Urban Mobility Research Agent

A simple, secure, and focused AI agent built to help urban planners, researchers, and students stay updated on transportation, transit, and city planning trends. This project is designed as a beginner-level demonstration for a Kaggle capstone project.

---

## 🛠️ Problem It Solves
Urban mobility trends change rapidly (e.g., electrification, new micro-mobility services, zero-fare transit initiatives). Manual search and compilation of reports can be tedious and time-consuming. 

The **Urban Mobility Research Agent** automates this process:
1. It accepts an urban planning or transit question.
2. It uses search capabilities to look up up-to-date information on the web.
3. It synthesizes findings into a professional, structured report with cited source URLs, streaming its reasoning process in real time.

---

## 🏗️ Architecture Description
The project is built on the following stack:

* **Google Antigravity SDK**: An agentic orchestration library for building AI agents that use tool-calling and structured reasoning.
* **Gemini Model (Reasoning Engine)**: Powers the agent's logic, allowing it to determine when to search, evaluate search results, and synthesize reports.
* **Web Search (`BuiltinTools.SEARCH_WEB`)**: The web search engine tool integrated into the agent, giving it access to real-time, live internet data.

```
       [User Query]
            │
            ▼
┌───────────────────────┐
│     Antigravity       │
│     Local Agent       │
└───────────┬───────────┘
            │
      Tool calling
            ▼
┌───────────────────────┐
│   SEARCH_WEB Tool     │ ◄───► [Internet / Web Search]
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│   Gemini Model        │ ◄───► [Reasoning & Synthesis]
└───────────┬───────────┘
            │
            ▼
[Structured Report + Sources]
```

---

## 🎓 Core Concepts Demonstrated

1. **Antigravity SDK & Agent Lifecycle**: Demonstrates how to manage agent lifecycles asynchronously (`async with Agent(...)`), handle multi-turn conversations, and stream both internal thoughts (`response.thoughts`) and final text chunks in real time.
2. **Agent Skills & Capability Restrictions**: Showcases how to restrict the agent's capability surface area. By using `CapabilitiesConfig(enabled_tools=[BuiltinTools.SEARCH_WEB, BuiltinTools.FINISH])`, we disable all filesystem and command-line execution tools. This keeps the agent lightweight, secure, and fully focused on its research task.
3. **Deployability & Ease of Use**: Includes environment variable loading via `python-dotenv`, graceful fallback handling for API quota limits, and CLI arguments support, ensuring the script is easy to clone, run, and modify.

---

## 🚀 Setup Instructions

### 1. Prerequisites
Ensure you have Python 3.10+ installed on your machine.

### 2. Installation
Clone this repository to your local system and install the required dependencies:

```bash
# Install the Google Antigravity SDK and python-dotenv
pip install google-antigravity python-dotenv
```

### 3. Configure Credentials
Generate a free Gemini API key from [Google AI Studio](https://aistudio.google.com/app/api-keys).

Create a `.env` file in the root folder of this project:

```env
GEMINI_API_KEY=your_api_key_here
```

*(Note: Never commit your `.env` file or expose your API key in public repositories.)*

### 4. Run the Agent
Run the script to execute the default research query (*Brazil 2025 mobility trends*):

```bash
python3 mobility_agent.py
```

---

## 💬 Example Queries
You can customize the research query by passing it directly as command-line arguments:

```bash
# Research Bus Rapid Transit (BRT) challenges
python3 mobility_agent.py "What are the main challenges of bus rapid transit (BRT) systems?"

# Research micro-mobility integration
python3 mobility_agent.py "How are electric micro-mobility scooters integrated in European cities?"

# Research transit-oriented development
python3 mobility_agent.py "What is Transit-Oriented Development (TOD) and how does it affect property values?"
```
## 📋 Example Output

Query: *"What are the latest trends in urban mobility in Brazil in 2025?"*

The agent returns a structured report covering:
- **Tarifa Zero**: Zero-fare transit expansion across 115+ cities in Brazil
- **Fleet Electrification**: São Paulo, Curitiba and Belém ahead of COP30
- **Active Mobility**: Fortaleza's 450km cycling network as a global reference
- **Digital Integration**: Pix payments and MaaS platforms across major capitals
- **Rail Expansion**: São Paulo Metro Line 6 and intercity rail corridors
