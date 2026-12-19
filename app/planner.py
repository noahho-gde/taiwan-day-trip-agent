"""Planner: filter places, build a timeline, surface conflicts instead of hiding them."""
from .schemas import PlanResult, TimelineItem, TripRequest
from .tools_mock import search_places

MIN_RATING = 4.3


def _fmt(minutes: int) -> str:
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def plan_trip(req: TripRequest, places=None) -> PlanResult:
    result = PlanResult()
    candidates = places if places is not None else search_places(req.destination)

    kept = []
    for p in candidates:
        if not p.source:
            result.rejected.append((p.name, "沒有來源，不輸出（防幻覺）"))
        elif not p.open_on_trip_day:
            result.rejected.append((p.name, "當天公休"))
        elif p.rating < MIN_RATING:
            result.rejected.append((p.name, f"評分 {p.rating} 低於 {MIN_RATING}"))
        elif req.needs_accessible and not p.accessible:
            result.rejected.append((p.name, "不符合無障礙需求"))
        else:
            kept.append(p)

    # Morning attractions first, restaurant towards lunch, by rating within each.
    kept.sort(key=lambda p: (p.category == "restaurant", -p.rating))

    clock = req.start_hour * 60
    deadline = req.return_by_hour * 60
    for p in kept:
        arrive = clock + p.travel_minutes_from_prev
        leave = arrive + p.stay_minutes
        if leave > deadline:
            result.conflicts.append(
                f"{p.name} 排不下（預計 {_fmt(leave)} 結束，超過 {_fmt(deadline)} 回程期限），已略過"
            )
            continue
        result.timeline.append(TimelineItem(
            start=_fmt(arrive), end=_fmt(leave), place=p.name,
            reason=f"評分 {p.rating}、當天有營業" + ("、無障礙友善" if p.accessible else ""),
            source=p.source,
        ))
        clock = leave
    return result
