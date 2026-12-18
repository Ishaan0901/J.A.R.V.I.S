from langchain_core.messages import SystemMessage
from graph.state import AgentState
from utils.llm import llm

AGENT_NAMES = ["system", "communication","file"]

def supervisor_node(state:AgentState):
    messages=state['messages']

    prompt=SystemMessage('''
    You are the router of JARVIS, a personal desktop assistant.
    Choose the one agent that should handle the user's latest message.
    Use earlier messages only to understand follow-ups like "what about D drive?". Route based on the latest message.

    Agents:
    - system: laptop CPU, RAM, disk, battery and OS info
    - communication: writing or improving emails and messages, grammar, summarizing text the user gives
    - file: listing folders and finding files by name or extension in the documents, code and outputs folders

    Reply with exactly one name from this list: system, communication, file
    No explanation, no punctuation, no extra words.

    Examples:
    RAM kitna bacha hai? -> system
    Disk full ho raha hai kya? -> system
    Manager ko leave ka email likh de -> communication
    Ye paragraph chhota kar de -> communication
    documents me kya files hain? -> file
    pdf files dhundh de -> file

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
        ("user", "disk space kitna hai"),
        ("assistant", "C: pe 7 GB free hai"),
        ("user", "what about d drive"),
    ]})
    print(result["next_agent"])