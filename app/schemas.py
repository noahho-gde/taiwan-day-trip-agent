"""Data contracts for the Taiwan Day Trip Agent.

These mirror the Structured Output idea from Day 4: the shape is agreed
up front, and every recommendation must carry a reason and a source.
Stdlib only, so the core runs without any API key.
"""
from dataclasses import dataclass, field


@dataclass
class TripRequest:
    destination: str
    party: str = ""
    max_walking: str = ""          # e.g. "不想走太多路"
    lunch_preference: str = ""     # e.g. "海鮮"
    return_by_hour: int = 16       # 下午四點前回台北
    start_hour: int = 9
    needs_accessible: bool = False


@dataclass
class Place:
    name: str
    category: str                  # restaurant / attraction / cafe
    rating: float
    open_on_trip_day: bool
    accessible: bool
    source: str                    # where this fact came from; required
    stay_minutes: int = 60
    travel_minutes_from_prev: int = 30


@dataclass
class TimelineItem:
    start: str                     # "09:30"
    end: str
    place: str
    reason: str
    source: str


@dataclass
class PlanResult:
    timeline: list = field(default_factory=list)
    rejected: list = field(default_factory=list)   # (name, why)
    conflicts: list = field(default_factory=list)  # human-readable adjustments
