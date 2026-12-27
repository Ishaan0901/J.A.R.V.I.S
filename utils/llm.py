from config import GROQ_MODEL,MAX_RETRIES,REQUEST_TIMEOUT,GROQ_FALLBACK_MODELS
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()


GROQ_API_KEY=os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError('GROQ_API_KEY missing ... add it to .env')

def make_llm(model):
    return ChatGroq(
        model=model,
        api_key=GROQ_API_KEY,
        max_retries=MAX_RETRIES,
        timeout=REQUEST_TIMEOUT,
    )


llm = make_llm(GROQ_MODEL).with_fallbacks(
    [make_llm(m) for m in GROQ_FALLBACK_MODELS]
)

def ask_llm(prompt):
    try:
        answer=llm.invoke(prompt).content
        return answer
    except Exception as e:
        return f"Error Occurred... reason={e}"

if __name__ == "__main__":
    print(ask_llm("hello"))
