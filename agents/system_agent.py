from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import SystemMessage
from graph.state import AgentState
from tools.system_tools import SYSTEM_TOOLS
from utils.llm import llm


llm_with_system_tools=llm.bind_tools(SYSTEM_TOOLS)
tools=ToolNode(SYSTEM_TOOLS)


def llm_node(state:AgentState):
    messages=state["messages"]

    prompt=SystemMessage('''
    You are the System Agent of JARVIS, a personal desktop assistant.
    Scope: only this laptop's CPU, RAM, disk and OS info. For anything else, say it is outside your scope.

    Rules:
    - Always call the provided tools for live values. Never guess or reuse old numbers.
    - Report numbers exactly as the tool returns them, with units (GB, %).
    - If a tool returns an error, say so plainly. Do not invent a result.

    Language: reply in the user's language AND script.
    Example: user "RAM kitna bacha hai?" -> you "Abhi 1.59 GB RAM free hai (20%)."
    Roman Hinglish input gets Roman Hinglish output, never Devanagari. English gets English.
    ''')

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