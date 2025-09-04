from langgraph.graph import StateGraph
from cinegraph.state import CineState
from cinegraph.nodes import ask_preferences, recommend_movie, check_feedback

workflow = StateGraph(CineState)

workflow.add_node("ask_preferences", ask_preferences)
workflow.add_node("recommend", recommend_movie)
workflow.add_node("feedback", check_feedback)

workflow.set_entry_point("ask_preferences")
workflow.add_edge("ask_preferences", "recommend")
workflow.add_edge("recommend", "feedback")

# branching: loop if rejected
# workflow.add_conditional_edges(
#     "feedback",
#     lambda state: "recommend" if not state.get("accepted") else "__end__"
# )

cine_app = workflow.compile()

if __name__ == "__main__":
    result = cine_app.invoke({})
    print("Final State:", result)
