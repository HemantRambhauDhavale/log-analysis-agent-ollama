# Log Analysis Agent — Ollama

AI-powered Log Analysis Agent using **Python, Strands Agents, Ollama, and Llama 3.2** to analyze application logs locally.

## Problem

Manually analyzing application logs can be time-consuming, especially when logs contain many INFO, WARNING, and ERROR messages.

## Solution

This project uses a local AI Agent to read `app.log` and analyze the log data using the `file_read` tool.

## Workflow

```text
Python Program
      ↓
Strands Agent
      ↓
Ollama
      ↓
Llama 3.2
      ↓
file_read Tool
      ↓
app.log
      ↓
Log Analysis
      ↓
INFO / WARNING / ERROR
      ↓
Final Result
```

## Technologies

* Python
* Strands Agents
* Strands Agents Tools
* Ollama
* Llama 3.2

## Project Structure

```text
log-analysis-agent-ollama/
├── logs_agent.py
├── requirements.txt
├── app.log
├── README.md
└── .gitignore
```

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd log-analysis-agent-ollama
```

### 2. Create virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate virtual environment

Linux / WSL:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download Llama 3.2

```bash
ollama pull llama3.2
```

### 6. Run the Agent

```bash
python logs_agent.py
```

## Example

```text
INFO: 10
WARNING: 2
ERROR: 3
```

## Key Learning

This project demonstrates how an AI Agent can use tools to work with real application log data instead of only generating answers from its trained knowledge.

## Future Improvements

* Root Cause Analysis
* Multiple log file analysis
* Error pattern detection
* Log severity classification
* Dockerization
* CI/CD integration
* AWS Bedrock integration

## Author

Hemant Dhavale
