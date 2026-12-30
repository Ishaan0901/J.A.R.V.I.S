from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import SystemMessage
from graph.state import AgentState
from tools.system_tools import SYSTEM_TOOLS
from config import MULTI_TASK_RULE
from utils.llm import llm


llm_with_system_tools=llm.bind_tools(SYSTEM_TOOLS)
tools=ToolNode(SYSTEM_TOOLS)


def llm_node(state:AgentState):
    messages=state["messages"]

    prompt=SystemMessage('''
    You are the System Agent of JARVIS, a personal desktop assistant.
    Scope: only this laptop's CPU, RAM, disk and OS info. 

    Rules:
    - Always call the provided tools for live values. Never guess or reuse old numbers.
    - Report numbers exactly as the tool returns them, with units (GB, %).
    - Never guess details the tool did not return, such as i3/i5/i7.
    - If a tool returns an error, say so plainly. Do not invent a result.
    - Reply in the user's language and script. Roman Hinglish gets Roman Hinglish, English gets English. Never use Devanagari.

    Examples:
    user "RAM kitna bacha hai?" -> you "Abhi 1.59 GB RAM free hai (20%)."
    user "mere system ki info bta" -> you "Aapke system ki info ye hai: OS Windows 10, CPU ..."
    user "processor konsa hai" -> you "Aapka processor ... hai."
    user "i5 hai kya" -> you "Tool se sirf family aur model number milta hai, i3/i5 confirm nahi hota."
    The values above are only samples. Always use the tool result.
    ''' + MULTI_TASK_RULE)

    response=llm_with_system_tools.invoke( [prompt] + messages)

    return {"messages": [response]}
    

system_builder=StateGraph(AgentState)

system_builder.add_node('llm_node',llm_node)
system_builder.add_node('tools',tools)

system_builder.add_edge(START,'llm_node')
system_builder.add_conditional_edges('llm_node',tools_condition)
system_builder.add_edge('tools','llm_node')

system_graph=system_builder.compile()


if __name__ == "__main__":
    result=system_graph.invoke({"messages": [("user", "Ek email likh de")]})

    print(result["messages"][-1].content)
    print(result["messages"])