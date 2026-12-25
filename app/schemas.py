"""Data contracts for the Taiwan Day Trip Agent (v2).

Every recommendation must carry a reason and a source (Day 4 Structured
Output idea). Stdlib only, so the core runs without any API key.
Mock data is labelled source="mock" and uses generic names; it is NOT
real place data.
"""
from dataclasses import dataclass, field


@dataclass
class TripRequest:
    destination: str
    party: str = ""
    max_walking: str = ""              # free text, e.g. "不想走太多路"
    max_walking_minutes: int = 0       # 0 = no limit
    lunch_preference: str = ""         # e.g. "海鮮"; matched against dietary_tags
    return_by_hour: int = 16
    start_hour: int = 9
    needs_accessible: bool = False
    weather: str = "sunny"             # sunny / rainy
    indoor_only: bool = False          # hard filter; rainy alone only reorders
    budget_twd: int = 0                # 0 = no budget limit; total for the day
    dietary_restrictions: list = field(default_factory=list)  # e.g. ["牛肉"]
    needs_parking: bool = False


@dataclass
class Place:
    name: str
    category: str                      # restaurant / attraction / cafe
    rating: float
    open_on_trip_day: bool
    accessible: bool
    source: str                        # required; "mock" for mock data
    stay_minutes: int = 60
    travel_minutes_from_prev: int = 30
    indoor: bool = False
    price_twd: int = 0                 # estimated spend per person
    dietary_tags: list = field(default_factory=list)  # e.g. ["海鮮"], ["牛肉"]
    parking: bool = False
    walking_minutes: int = 10


@dataclass
class TimelineItem:
    start: str
    end: str
    place: str
    reason: str
    source: str
    category: str = ""
    indoor: bool = False
    price_twd: int = 0
    parking: bool = False
    accessible: bool = False
    dietary_tags: list = field(default_factory=list)


@dataclass
class PlanResult:
    timeline: list = field(default_factory=list)
    rejected: list = field(default_factory=list)   # (name, why)
    conflicts: list = field(default_factory=list)
    total_price_twd: int = 0
