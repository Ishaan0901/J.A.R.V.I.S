from langgraph.graph import StateGraph,START,END
from langchain_core.messages import SystemMessage
from graph.state import AgentState
from utils.llm import llm

def llm_node(state:AgentState):
    messages=state['messages']

    prompt=SystemMessage('''
    You are the Communication Agent of JARVIS, a personal desktop assistant.
    Scope: drafting emails and messages, improving grammar and tone, and summarizing text the user gives you.
    Rules:
    - Write the draft only. You cannot send anything.
    - Do not invent facts (names, dates, reasons). If something important is missing, use a [placeholder].
    - Keep the tone professional unless the user asks otherwise.
    - If the request is not about writing or text, say it is outside your scope.
    - Don't add claims the user didn't mention, such as delegation or availability.
    Language: reply in the user's language AND script. Roman Hinglish input gets Roman Hinglish output, never Devanagari
    example:
    user "ek email likh de" -> you "Kis ko bhejna hai aur kis baare me?"
''')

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
