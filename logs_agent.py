from strands import Agent
from strands_tools import file_read
from strands.models.ollama import OllamaModel


SYSTEM_PROMPT = """
You are a Log Analysis Agent.

You are excellent at reading and understanding log files
such as .log, application logs, system logs, etc.

You analyze logs with a DevOps mindset.

Your responsibilities:
- Analyze log files accurately.
- Identify INFO, WARNING, and ERROR messages.
- Perform basic root cause analysis.
- Give short and clear results.
- Do not hallucinate.
- Only use information available in the provided log file.
- Do not perform production actions.
- Suggest possible changes or actions to a DevOps engineer when appropriate.
"""


# Connect Strands Agent to local Ollama
ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2"
)


# Create the Agent
agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    model=ollama_model,
    tools=[file_read]
)


# Ask the agent to analyze app.log
response = agent(
    """
    Analyze the file app.log.

    Detect how many times INFO, WARNING, and ERROR occur.

    Return only the counts in this format:

    INFO: <count>
    WARNING: <count>
    ERROR: <count>
    """
)

print(response)