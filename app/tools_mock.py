"""Mock place search. Replace with Maps MCP later; keep the same return shape."""
from .schemas import Place

_MOCK = {
    "宜蘭": [
        Place("蘭陽博物館", "attraction", 4.6, True, True, "mock:places", 90, 60),
        Place("礁溪海鮮餐廳", "restaurant", 4.5, True, True, "mock:places", 60, 25),
        Place("週六公休小吃", "restaurant", 4.8, False, True, "mock:places", 45, 15),
        Place("山路觀景台", "attraction", 4.7, True, False, "mock:places", 60, 40),
        Place("低評分紀念品店", "attraction", 3.9, True, True, "mock:places", 30, 10),
    ],
}


def search_places(destination: str) -> list:
    """Tool interface the agent will call (Day 5 Function Calling shape)."""
    return list(_MOCK.get(destination, []))
