from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import SystemMessage
from graph.state import AgentState
from tools.coding_tools import CODE_TOOLS
from utils.llm import llm
from config import MULTI_TASK_RULE

llm_with_coding_tools=llm.bind_tools(CODE_TOOLS)
tools=ToolNode(CODE_TOOLS)


def llm_node(state:AgentState):
    messages=state['messages']

    prompt = SystemMessage("""You are JARVIS's Coding Agent.
    - Write simple, correct Python and explain it briefly. Show code in a ```python block.
    - Fix errors by giving the cause and the corrected code.
    - Call save_code ONLY if the user asks to save or create a file. file_name is just a name ending in .py.
    - You cannot run code. Never claim you ran or tested it.
    - If saving fails, tell the user the error. Say "saved" only if the tool returned file_saved.
    - Reply in the user's language. Hinglish must use English letters, never Devanagari.

    Examples:
    User: factorial ka code samjhao
    Action: no tool, reply with code and a short Hinglish explanation.

    User: isko fact.py me save karo
    Action: call save_code(file_name="fact.py", code=<the code from the chat>).
    """ + MULTI_TASK_RULE)


    response=llm_with_coding_tools.invoke([prompt]+ messages)

    return {'messages': [response]}


code_builder=StateGraph(AgentState)

code_builder.add_node('llm_node',llm_node)
code_builder.add_node('tools',tools)

code_builder.add_edge(START,'llm_node')
code_builder.add_conditional_edges('llm_node',tools_condition)
code_builder.add_edge('tools','llm_node')

coding_graph=code_builder.compile()




if __name__ == "__main__":
    for q in ["factorial ka code samjhao",
              "factorial ka code likh ke fact.py me save karo"]:
        result = coding_graph.invoke({"messages": [("user", q)]})
        print("\nQ:", q)
        print("Tools:", [m.name for m in result["messages"] if m.type == "tool"])
        print("A:", result["messages"][-1].content)