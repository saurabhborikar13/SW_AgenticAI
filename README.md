# Agentic AI Lab

## Introduction
This repository contains the complete implementation of the **Software Lab: Introduction to Agentic AI Systems**.

The objective of this lab is to understand how AI agents work, how they make decisions, use tools, integrate language models, and solve multi-step problems using planning and reasoning.

The assignments are implemented progressively from simple rule-based agents to advanced multi-step planning agents.

---

## Objective
The main objectives of this lab are:

- Understand the concept of AI agents and agent workflows
- Build simple task-oriented AI agents
- Integrate external tools (functions/APIs) with AI models
- Design multi-step reasoning systems
- Create modular and reusable AI agent components
- Implement automation pipelines using agents

---

## Technologies Used
- Python 3.9+
- pip
- LangChain / AutoGen / CrewAI (optional)
- GitHub for version control

---

## Repository Structure

```text
agentic-ai-lab
│
├── day1
│   ├── agent.py
│   └── README.md
│
├── day2
│   ├── agent.py
│   ├── tools.py
│   └── README.md
│
├── day3
│   ├── agent.py
│   ├── tools.py
│   ├── logs.txt
│   └── README.md
│
├── day4
│   ├── planner_agent.py
│   ├── tools.py
│   └── README.md
│
└── README.md
```

---

# Assignment 1: Rule-Based AI Agent

## Objective
The objective of this assignment is to understand the basic architecture of an AI agent using simple rule-based logic.

## Approach
The agent takes user input and identifies the intent using keyword matching.

Example intents:
- Greeting
- Date request
- Mathematical calculation

Based on the detected keyword, the agent performs the corresponding action.

## Workflow
Input → Decision → Action → Output

## Example
Input:
```text
calculate 2 + 3
```

Output:
```text
Result: 5
```

## Learning Outcome
- Basic agent architecture
- Rule-based reasoning
- Intent detection
- Input → action pipeline

---

# Assignment 2: Tool-Using Agent

## Objective
The objective of this assignment is to enable the agent to use external tools/functions.

## Tools Implemented
1. Calculator Tool
2. Weather Tool
3. Text Summarizer Tool

## Approach
The agent first identifies the user’s intent and then selects the appropriate tool.

The tools are stored in a separate `tools.py` file for modularity.

## Workflow
Input → Tool Selection → Tool Execution → Output

## Example
Input:
```text
What is the weather today?
```

Output:
```text
Current weather is sunny, 30°C
```

## Learning Outcome
- Tool abstraction
- Function calling
- Modular programming
- Better code structure

---

# Assignment 3: LLM-Based Agent

## Objective
The objective of this assignment is to improve the decision-making ability of the agent using an LLM.

## Approach
Instead of manually defined rules, the LLM is used to determine which tool should be called.

The process includes:
- Taking user input
- Sending query to LLM
- Selecting appropriate tool
- Executing tool
- Returning result

## Logs Maintained
- User input
- Selected tool
- Output result

## Workflow
Input → LLM Decision → Tool Selection → Execution → Output

## Learning Outcome
- Prompt-based decision making
- LLM integration
- Intelligent tool selection

---

# Assignment 4: Multi-Step Agent (Planning)

## Objective
The objective of this assignment is to design an agent capable of solving multi-step problems.

## Example Problem
Input:
```text
Find the average of 5, 10, 15 and summarize the result
```

## Steps Performed
1. Extract numbers
2. Compute average
3. Generate summary

## Intermediate Output
```text
Extracted numbers: [5, 10, 15]
Average: 10
Summary: The average of the given numbers is 10.
```

## Workflow
Input → Planning → Sequential Execution → Final Output

## Learning Outcome
- Task decomposition
- Sequential reasoning
- Planning-based execution
- Multi-step automation

---

# How to Run

## Step 1
Clone the repository

```bash
git clone <your-github-repository-link>
```

## Step 2
Move into project directory

```bash
cd agentic-ai-lab
```

## Step 3
Run assignment files

Example:

```bash
python day1/agent.py
```

```bash
python day2/agent.py
```

```bash
python day3/agent.py
```

```bash
python day4/planner_agent.py
```

---

# Conclusion
This lab helped in understanding the complete workflow of modern AI agents, starting from simple rule-based logic to intelligent planning-based systems.

The progressive assignments provided practical exposure to:
- reasoning
- tool usage
- modular design
- LLM integration
- multi-step planning

---

# Author
**Name:** Saurabh Borikar  
**Course:** B.Tech CSE  
**Lab:** Software Lab – Agentic AI Systems
