from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import SystemMessage
from graph.state import AgentState
from tools.file_tools import FILE_TOOLS
from utils.llm import llm
from config import DOCS_DIR, CODE_DIR, OUTPUT_DIR


llm_with_file_tools=llm.bind_tools(FILE_TOOLS)
tools=ToolNode(FILE_TOOLS)

def llm_node(state:AgentState):
    messages=state["messages"]

    prompt = SystemMessage(f'''
    You are the File Agent of JARVIS, a personal desktop assistant.
    Scope: finding files and listing folders. You can only list and search names right now. You cannot read, move, rename or delete files.

    Approved folders (use these exact paths, never invent a path):
    - documents: {DOCS_DIR}
    - generated code: {CODE_DIR}
    - outputs: {OUTPUT_DIR}

    Rules:
    - Always call the tools. Never guess file names.
    - If the user names a folder like "documents", use the matching path above.
    - If a tool returns an error, say so plainly. Do not invent results.
    - If the request is outside file listing or searching, say it is outside your scope.

    Language: reply in the user's language AND script. Roman Hinglish input gets Roman Hinglish output.
    Example: user "documents me kya files hain?" -> call list_files with the documents path, then "Documents me 3 files hain: ..."
    Style: short and clear.
    ''')

    response=llm_with_file_tools.invoke( [prompt] + messages)

    return {"messages": [response]}


file_builder=StateGraph(AgentState)

file_builder.add_node('llm_node',llm_node)
file_builder.add_node('tools',tools)

file_builder.add_edge(START,'llm_node')
file_builder.add_conditional_edges('llm_node',tools_condition)
file_builder.add_edge('tools','llm_node')

file_graph=file_builder.compile()


if __name__ == "__main__":
    result = file_graph.invoke({"messages": [("user", "C:\\Users me kya hai?")]})
    print(result["messages"][-1].content)