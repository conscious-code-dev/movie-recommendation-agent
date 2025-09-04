from typing import Dict
from cinegraph.state import CineState
from cinegraph.config import llm

# Node 1: ask for preferences
def ask_preferences(state: CineState) -> CineState:
    # Don’t print anything here, CLI handles the actual prompt
    # Just return whatever the CLI already stored in state
    return state

# Node 2: recommend a movie
def recommend_movie(state: CineState) -> CineState:
    prefs = state.get("preferences", {})
    history = state.get("history", [])
    genre = prefs.get("genre", "any")
    region = prefs.get("region", "any")
    history_str = ", ".join(history) if history else "none"

    prompt = f"""
You are a movie recommender AI.
Recommend **one {genre} movie from {region}** that the user has not already rejected: {history_str}.
Give the recommendation in 2–3 sentences with a short plot summary.
Start the recommendation with the movie title in quotes.
"""
    rec = llm.invoke(prompt).content.strip()
    return {**state, "recommended": rec}



# Node 3: feedback
def check_feedback(state: CineState) -> CineState:
    # Again, don’t guess what the user says. CLI loop updates `accepted` and `history`.
    # This node just passes state through.
    return state
