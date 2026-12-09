import streamlit as st
from database.db import init_db,save_message,get_history
from utils.llm import ask_llm
import uuid

init_db()

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

for role,content in get_history(st.session_state.get('session_id')):
    with st.chat_message(role):
        st.write(content)


query=st.chat_input('enter your query!!')

if query:
    with st.chat_message('user'):
        st.write(query)
    save_message(st.session_state.get('session_id'),
                 'user',
                 query)

    history=get_history(st.session_state.session_id)
    
    answer=ask_llm(history)
    with st.chat_message('assistant'):
        st.write(answer)

    save_message(st.session_state.get('session_id'),
                 'assistant',
                 answer)