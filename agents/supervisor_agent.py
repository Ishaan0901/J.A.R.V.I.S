from langchain_core.messages import SystemMessage
from graph.state import AgentState
from utils.llm import llm

AGENT_NAMES = ["system", "communication","file","research"]

def supervisor_node(state:AgentState):
    messages=state['messages']

    prompt=SystemMessage('''
    You are the router of JARVIS, a personal desktop assistant.
    Choose the one agent that should handle the user's latest message.
    Use earlier messages only to understand follow-ups like "what about D drive?". Route based on the latest message.

    Agents:
    - system: laptop CPU, RAM, disk, battery and OS info
    - communication: writing or improving emails and messages, grammar, summarizing text the user gives
    - file: listing folders and finding files by name or extension inside the laptop's documents, code and outputs folders only
    - research: finding information on the internet (facts, news, weather, "what is X", "who is Y")

    Rule: file is only for files on this laptop. Anything that needs the internet goes to research.

    Reply with exactly one name from this list: system, communication, file, research
    No explanation, no punctuation, no extra words.

    Examples:
    RAM kitna bacha hai? -> system
    Disk full ho raha hai kya? -> system
    Manager ko leave ka email likh de -> communication
    Ye paragraph chhota kar de -> communication
    documents me kya files hain? -> file
    pdf files dhundh de -> file
    LangGraph kya hai? -> research
    Aaj mausam kaisa hai? -> research
    internet pe doctor doom ke baare me dhundh -> research

    If unsure, reply: communication
''')

    response=llm.invoke([prompt] + messages[-3:]).content

    agent_name=response.lower().strip(' .\'"\n')

    if agent_name in AGENT_NAMES:
        return {"next_agent": agent_name}

    else:
        print(f"router fallback used, model said: {response!r}")
        return {"next_agent": 'communication'}


if __name__ == "__main__":
    result = supervisor_node({"messages": [
        ("user", "aaj mausam kaisa hai"),
    ]})
    print(result["next_agent"])