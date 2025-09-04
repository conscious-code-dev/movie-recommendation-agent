from typing import List, Optional, Dict, Any
from typing_extensions import TypedDict

class CineState(TypedDict, total=False):
    preferences: Dict[str, Any]         # e.g. {"genre": "sci-fi", "mood": "fun"}
    recommended: Optional[str]          # last movie suggested
    history: List[str]                  # rejected movies
    accepted: bool                      # whether user accepted a rec
    user_input: Optional[str]           # raw input text
