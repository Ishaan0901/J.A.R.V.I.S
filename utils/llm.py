from config import GROQ_MODEL,MAX_RETRIES,REQUEST_TIMEOUT
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()


GROQ_API_KEY=os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError('GROQ_API_KEY missing ... add it to .env')

llm=ChatGroq(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
    max_retries=MAX_RETRIES,
    timeout=REQUEST_TIMEOUT
)

def ask_llm(prompt):
    try:
        answer=llm.invoke(prompt).content
        return answer
    except Exception as e:
        return f"Error Occurred... reason={e}"

if __name__ == "__main__":
    print(ask_llm("hello"))
