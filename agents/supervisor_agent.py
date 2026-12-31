from langchain_core.messages import SystemMessage
from graph.state import AgentState
from utils.llm import llm

AGENT_NAMES = ["system", "communication","file","research","coding","productivity","finish"]

def supervisor_node(state:AgentState):
    messages=state['messages']


    steps = state.get("steps", 0)

    #check kra ki number of steps 3 se jada na ho wrna limit reach hojegi jldi.....
    if steps >= 3:       
        return {"next_agent": "finish"}


    # sirf user aur AI ke text messages (tool wale hata nhi uthane)
    chat = [m for m in messages
            if m.type in ("human", "ai") and m.content and not getattr(m, "tool_calls", None)]





    prompt=SystemMessage(f'''
    You are the supervisor of JARVIS. Pick ONE agent for the latest user message.

    Agents:
    - system: CPU, RAM, disk, OS info
    - file: list or search files
    - research: web search, facts, news, people, "who made X"
    - coding: write, explain, fix or save code
    - communication: chat, greetings, emails, messages, grammar
    - productivity: notes, tasks, reminders, to-do
    - Questions about JARVIS itself go to communication.
    - finish: the request is already answered
    - file: ONLY list or search files (cannot create or save)
    - coding: write, explain, fix code, and SAVE code to a file


    Reply with only one word from {AGENT_NAMES}
    For follow-ups, use the earlier messages to understand the topic.

    Examples:
    "ram kitni use ho rahi hai" -> system
    "python files dhundo" -> file
    "LangGraph kya hai, search karo" -> research
    "ye character kisne banaya" -> research
    "factorial ka code likho" -> coding
    "ye error fix karo" -> coding
    "isko fact.py me save karo" -> coding
    "boss ko leave ka email likho" -> communication
    "hello" -> communication
    "tera naam kya hai" -> communication
    "full form bta tere naam ki" -> communication
    "tu kya kya kar sakta hai" -> communication
    "kal 5 baje report bhejna yaad dilana" -> productivity
    "note kar lo: router restart karna" -> productivity
    "mere pending tasks dikhao" -> productivity
    "save this code in abc.py" -> coding
    "save this code in workspace folder" -> coding

    "disk check karo aur python files dikhao" -> system, then file, then finish

    - If an ai reply refused or skipped a part, pick the agent for that part, not finish.

    "ram kitni hai aur python files kitni hai" -> system, then file, then finish
''')

    #   Supervisor se pucha ki konsa agent use krna hai...
    if steps == 0:
        text = "Which agent should handle the latest user message? One word only. Do not say finish."
    else:
        text = "Which agent next? If everything is done, say finish. One word only."

    question = ("user", text)
    reply = llm.invoke([prompt] + chat[-5:] + [question]).content

    #   Agent ka naaam...
    name = reply.lower().strip(' .\'"\n')

    
    if name not in AGENT_NAMES:
        if steps :
            name = "finish"
        else :
            name = "communication"

    if name == "finish" and steps == 0:   
        name = "communication"

    if steps > 0 and name == state.get("next_agent"):   # same agent dobara nahi
        name = "finish"
        

    print("Route:", name)
    return {"next_agent": name, "steps": steps + 1}




if __name__ == "__main__":
    q='prime numbers find krne ka code dede'
    result = supervisor_node({"messages": [
        ("user", q),
    ]})
    print(q,'->',result["next_agent"])