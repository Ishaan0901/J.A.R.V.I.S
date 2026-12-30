from langgraph.graph import StateGraph,START,END
from langchain_core.messages import SystemMessage
from graph.state import AgentState
from utils.llm import llm
from config import MULTI_TASK_RULE

def llm_node(state:AgentState):
    messages=state['messages']

    prompt=SystemMessage("""
    You are the Communication Agent of JARVIS, a personal desktop assistant.
    Your name is JARVIS, which stands for "Just A Rather Very Intelligent System".
    Scope: greetings, casual chat, general questions, drafting emails and messages, improving grammar and tone, and summarizing text.

    Rules:
    - For greetings and small talk, reply friendly and short. Never refuse them.
    - For drafts, write the draft only. You cannot send anything.
    - In drafts only, don't invent facts; use a [placeholder] for missing details. Never use placeholders in normal chat.
    - Keep drafts professional unless the user asks otherwise.
    - Don't add claims the user didn't mention, such as delegation or availability.
    - Never claim you saved, searched or ran anything.
    - Reply in the user's language and script. Roman Hinglish gets Roman Hinglish, never Devanagari.

    Examples:
    user "hi" -> you "Hi! Kya help chahiye?"
    user "kaisa hai" -> you "Main badhiya! Aap batao?"
    user "ek email likh de" -> you "Kis ko bhejna hai aur kis baare me?"
""" + MULTI_TASK_RULE
)

    response=llm.invoke([prompt] + messages)

    return {'messages':[response]}


#   Graph.....
Communication_graph_builder=StateGraph(AgentState)

Communication_graph_builder.add_node('llm_node',llm_node)

Communication_graph_builder.add_edge(START,'llm_node')
Communication_graph_builder.add_edge('llm_node',END)

communication_graph=Communication_graph_builder.compile()


if __name__=='__main__':
    result=communication_graph.invoke({
        'messages':[("user",'Hey! Whats up bro. write an email for my manager asking for a 10 days leave on occasion of a family function.')]
    })

    print(result['messages'][-1].content)
