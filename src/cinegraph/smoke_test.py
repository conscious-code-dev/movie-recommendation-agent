# src/cinegraph/smoke_test.py
from cinegraph.config import OPENAI_API_KEY
from cinegraph.config import llm
from langgraph.graph import StateGraph



def say_hi(state):
    return {"msg": llm.invoke("Say hi in one word").content}

workflow = StateGraph(dict)
workflow.add_node("hello", say_hi)
workflow.set_entry_point("hello")
app = workflow.compile()

print(app.invoke({}))
