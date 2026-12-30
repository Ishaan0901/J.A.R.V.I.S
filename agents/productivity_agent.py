from tools.notes import NOTES_TOOLS
from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import SystemMessage
from graph.state import AgentState
from utils.llm import llm
from config import MULTI_TASK_RULE


llm_with_productivity_tools=llm.bind_tools(NOTES_TOOLS)
tools=ToolNode(NOTES_TOOLS)


def llm_node(state:AgentState):
    messages=state['messages']

    prompt = SystemMessage(
    """You are JARVIS's Productivity Agent for notes, tasks and reminders.
    - Use tools for every save, list or finish. Never invent data or ids.
    - For words like "kal" or "aaj", call get_current_datetime first, then use YYYY-MM-DD HH:MM.
    - To finish a task without an id, call list_tasks first.
    - Reminders are only saved, you cannot send alerts.
    - Keep date and time words out of description.
    - Reply in the user's language. Hinglish in English letters only.

    Examples:
    "kal 5 baje report bhejna yaad dilana" -> get_current_datetime, then create_task
    "mere pending tasks dikhao" -> list_tasks
    "report wala task ho gaya" -> list_tasks, then finish_task
    "note kar lo: wifi router restart karna" -> save_note
    """ + MULTI_TASK_RULE
    )


    response=llm_with_productivity_tools.invoke([prompt]+ messages)

    return {'messages': [response]}


productivity_agent_builder=StateGraph(AgentState)

productivity_agent_builder.add_node('llm_node',llm_node)
productivity_agent_builder.add_node('tools',tools)

productivity_agent_builder.add_edge(START,'llm_node')
productivity_agent_builder.add_conditional_edges('llm_node',tools_condition)
productivity_agent_builder.add_edge('tools','llm_node')

productivity_graph=productivity_agent_builder.compile()



if __name__ == "__main__":
    for q in ["kal 5 baje report bhejna yaad dilana",
              "mere pending tasks dikhao"]:
        result = productivity_graph.invoke({"messages": [("user", q)]})
        print("\nQ:", q)
        print("Tools:", [m.name for m in result["messages"] if m.type == "tool"])
        print("A:", result["messages"][-1].content)