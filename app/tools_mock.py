"""Mock place search v2. Generic names, source="mock" — NOT real data.
Replace with Maps MCP later; keep the same return shape."""
from .schemas import Place

_MOCK = {
    "宜蘭": [
        Place("mock-宜蘭室內博物館", "attraction", 4.6, True, True, "mock", 90, 60, indoor=True, price_twd=200, dietary_tags=[], parking=True, walking_minutes=5),
        Place("mock-礁溪海鮮餐廳", "restaurant", 4.5, True, True, "mock", 60, 25, indoor=True, price_twd=600, dietary_tags=['海鮮'], parking=True, walking_minutes=5),
        Place("mock-宜蘭週六公休小吃", "restaurant", 4.8, False, True, "mock", 45, 15, indoor=True, price_twd=200, dietary_tags=['小吃'], parking=False, walking_minutes=5),
        Place("mock-宜蘭山路觀景台", "attraction", 4.7, True, False, "mock", 60, 40, indoor=False, price_twd=0, dietary_tags=[], parking=True, walking_minutes=35),
        Place("mock-宜蘭低評分紀念品店", "attraction", 3.9, True, True, "mock", 30, 10, indoor=True, price_twd=300, dietary_tags=[], parking=False, walking_minutes=5),
        Place("mock-宜蘭溫泉會館", "attraction", 4.4, True, True, "mock", 90, 20, indoor=True, price_twd=800, dietary_tags=[], parking=True, walking_minutes=8),
        Place("mock-宜蘭牛肉麵店", "restaurant", 4.6, True, True, "mock", 45, 15, indoor=True, price_twd=250, dietary_tags=['牛肉'], parking=False, walking_minutes=5),
        Place("mock-宜蘭湖畔步道", "attraction", 4.5, True, False, "mock", 60, 30, indoor=False, price_twd=0, dietary_tags=[], parking=True, walking_minutes=40),
    ],
    "基隆": [
        Place("mock-基隆海洋展示館", "attraction", 4.6, True, True, "mock", 90, 50, indoor=True, price_twd=250, dietary_tags=[], parking=True, walking_minutes=8),
        Place("mock-基隆海鮮食堂", "restaurant", 4.5, True, True, "mock", 60, 20, indoor=True, price_twd=550, dietary_tags=['海鮮'], parking=False, walking_minutes=10),
        Place("mock-基隆港邊步道", "attraction", 4.4, True, True, "mock", 45, 15, indoor=False, price_twd=0, dietary_tags=[], parking=True, walking_minutes=25),
        Place("mock-基隆山丘觀景點", "attraction", 4.7, True, False, "mock", 60, 25, indoor=False, price_twd=0, dietary_tags=[], parking=False, walking_minutes=45),
        Place("mock-基隆公休咖啡館", "cafe", 4.8, False, True, "mock", 60, 10, indoor=True, price_twd=250, dietary_tags=['咖啡'], parking=False, walking_minutes=5),
        Place("mock-基隆素食餐廳", "restaurant", 4.4, True, True, "mock", 45, 15, indoor=True, price_twd=300, dietary_tags=['素食'], parking=True, walking_minutes=5),
        Place("mock-基隆室內市集", "attraction", 4.3, True, True, "mock", 60, 15, indoor=True, price_twd=200, dietary_tags=[], parking=False, walking_minutes=12),
    ],
    "淡水": [
        Place("mock-淡水河岸步道", "attraction", 4.5, True, True, "mock", 60, 40, indoor=False, price_twd=0, dietary_tags=[], parking=True, walking_minutes=30),
        Place("mock-淡水老街小吃", "restaurant", 4.4, True, False, "mock", 45, 10, indoor=False, price_twd=250, dietary_tags=['小吃'], parking=False, walking_minutes=20),
        Place("mock-淡水歷史建築館", "attraction", 4.6, True, True, "mock", 60, 15, indoor=True, price_twd=100, dietary_tags=[], parking=True, walking_minutes=10),
        Place("mock-淡水海鮮餐廳", "restaurant", 4.5, True, True, "mock", 60, 15, indoor=True, price_twd=650, dietary_tags=['海鮮'], parking=True, walking_minutes=8),
        Place("mock-淡水低評分商店", "attraction", 3.8, True, True, "mock", 30, 10, indoor=True, price_twd=200, dietary_tags=[], parking=False, walking_minutes=5),
        Place("mock-淡水夕陽觀景台", "attraction", 4.7, True, False, "mock", 45, 20, indoor=False, price_twd=0, dietary_tags=[], parking=True, walking_minutes=35),
        Place("mock-淡水素食咖啡館", "cafe", 4.4, True, True, "mock", 60, 10, indoor=True, price_twd=300, dietary_tags=['素食', '咖啡'], parking=False, walking_minutes=6),
    ],
    "台中": [
        Place("mock-台中科學展示館", "attraction", 4.7, True, True, "mock", 120, 60, indoor=True, price_twd=150, dietary_tags=[], parking=True, walking_minutes=10),
        Place("mock-台中牛肉餐廳", "restaurant", 4.6, True, True, "mock", 60, 20, indoor=True, price_twd=700, dietary_tags=['牛肉'], parking=True, walking_minutes=5),
        Place("mock-台中素食餐廳", "restaurant", 4.5, True, True, "mock", 45, 15, indoor=True, price_twd=350, dietary_tags=['素食'], parking=True, walking_minutes=5),
        Place("mock-台中公園草地", "attraction", 4.4, True, True, "mock", 60, 20, indoor=False, price_twd=0, dietary_tags=[], parking=True, walking_minutes=25),
        Place("mock-台中高價景觀餐廳", "restaurant", 4.8, True, True, "mock", 90, 25, indoor=True, price_twd=1800, dietary_tags=['海鮮'], parking=True, walking_minutes=5),
        Place("mock-台中公休書店", "attraction", 4.6, False, True, "mock", 60, 15, indoor=True, price_twd=200, dietary_tags=[], parking=False, walking_minutes=8),
        Place("mock-台中夜市小吃", "restaurant", 4.3, True, False, "mock", 60, 20, indoor=False, price_twd=300, dietary_tags=['小吃'], parking=False, walking_minutes=30),
        Place("mock-台中室內市集", "attraction", 4.4, True, True, "mock", 60, 15, indoor=True, price_twd=250, dietary_tags=[], parking=True, walking_minutes=12),
    ],
}


def search_places(destination: str) -> list:
    """Tool interface the agent will call (Day 5 Function Calling shape)."""
    return list(_MOCK.get(destination, []))

def destinations() -> list:
    return list(_MOCK)
