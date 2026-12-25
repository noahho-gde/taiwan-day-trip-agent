"""Planner v2: filter places, build a timeline, surface conflicts.

Filters (each rejection is recorded with a reason): no source, closed,
low rating, accessibility, indoor-only, parking, dietary restrictions,
walking limit, single-place price over budget. Rainy weather reorders
indoor places first instead of deleting outdoor ones, unless
indoor_only is set. Cumulative budget and return deadline are enforced
while building the timeline and reported as conflicts.
"""
from .schemas import PlanResult, TimelineItem, TripRequest
from .tools_mock import search_places

MIN_RATING = 4.3


def _fmt(minutes: int) -> str:
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def _reject_reason(req: TripRequest, p):
    if not p.source:
        return "沒有來源，不輸出（防幻覺）"
    if not p.open_on_trip_day:
        return "當天公休"
    if p.rating < MIN_RATING:
        return f"評分 {p.rating} 低於 {MIN_RATING}"
    if req.needs_accessible and not p.accessible:
        return "不符合無障礙需求"
    if req.indoor_only and not p.indoor:
        return "戶外地點，不符合室內限定"
    if req.needs_parking and not p.parking:
        return "沒有停車位"
    bad = [t for t in req.dietary_restrictions if t in p.dietary_tags]
    if bad:
        return f"含飲食禁忌：{'、'.join(bad)}"
    if req.max_walking_minutes and p.walking_minutes > req.max_walking_minutes:
        return f"步行 {p.walking_minutes} 分鐘超過上限 {req.max_walking_minutes} 分鐘"
    if req.budget_twd and p.price_twd > req.budget_twd:
        return f"單點花費 {p.price_twd} 元超過總預算 {req.budget_twd} 元"
    return None


def _sort_key(req: TripRequest, p):
    lunch_match = bool(req.lunch_preference) and req.lunch_preference in p.dietary_tags
    return (
        not lunch_match,                                 # preferred lunch first among food
        req.weather == "rainy" and not p.indoor,         # rainy: indoor first
        -p.rating,
    )


def _order(req: TripRequest, kept):
    """Two sights, then lunch, then the rest — so food is not squeezed out."""
    sights = sorted([p for p in kept if p.category != "restaurant"],
                    key=lambda p: _sort_key(req, p))
    food = sorted([p for p in kept if p.category == "restaurant"],
                  key=lambda p: _sort_key(req, p))
    return sights[:2] + food[:1] + sights[2:] + food[1:]


def _reason(req: TripRequest, p) -> str:
    parts = [f"評分 {p.rating}", "當天有營業", "室內" if p.indoor else "戶外"]
    if p.accessible:
        parts.append("無障礙友善")
    if req.weather == "rainy" and p.indoor:
        parts.append("雨天優先室內")
    if p.parking:
        parts.append("有停車位")
    if p.price_twd:
        parts.append(f"預估 {p.price_twd} 元")
    if req.lunch_preference and req.lunch_preference in p.dietary_tags:
        parts.append(f"符合午餐偏好「{req.lunch_preference}」")
    return "、".join(parts)


def plan_trip(req: TripRequest, places=None) -> PlanResult:
    result = PlanResult()
    candidates = places if places is not None else search_places(req.destination)
    if not candidates:
        result.conflicts.append(f"目的地「{req.destination}」沒有可用資料（mock 僅含宜蘭、基隆、淡水、台中），不編造地點")
        return result

    kept = []
    for p in candidates:
        why = _reject_reason(req, p)
        if why:
            result.rejected.append((p.name, why))
        else:
            kept.append(p)
    kept = _order(req, kept)

    clock = req.start_hour * 60
    deadline = req.return_by_hour * 60
    for p in kept:
        arrive = clock + p.travel_minutes_from_prev
        leave = arrive + p.stay_minutes
        if leave > deadline:
            result.conflicts.append(
                f"{p.name} 排不下（預計 {_fmt(leave)} 結束，超過 {_fmt(deadline)} 回程期限），已略過")
            continue
        if req.budget_twd and result.total_price_twd + p.price_twd > req.budget_twd:
            result.rejected.append(
                (p.name, f"累計花費將達 {result.total_price_twd + p.price_twd} 元，超過預算 {req.budget_twd} 元"))
            continue
        result.timeline.append(TimelineItem(
            start=_fmt(arrive), end=_fmt(leave), place=p.name,
            reason=_reason(req, p), source=p.source, category=p.category,
            indoor=p.indoor, price_twd=p.price_twd, parking=p.parking,
            accessible=p.accessible, dietary_tags=list(p.dietary_tags)))
        result.total_price_twd += p.price_twd
        clock = leave
    if not result.timeline:
        result.conflicts.append("條件過濾後沒有可排入的地點，請放寬條件")
    return result
