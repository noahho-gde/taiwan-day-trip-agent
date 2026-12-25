"""Eval runner: python -m eval.run_eval
Runs planner on each case and checks machine-verifiable conditions.
Checks of kind "manual" are reported separately and never counted as pass.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from app.planner import plan_trip
from app.schemas import TripRequest


def check(kind, value, r):
    tl = r.timeline
    if kind == "has_timeline": return bool(tl)
    if kind == "empty_timeline": return not tl
    if kind == "all_have_source_reason": return bool(tl) and all(t.source and t.reason for t in tl)
    if kind == "all_indoor": return bool(tl) and all(t.indoor for t in tl)
    if kind == "indoor_first": return bool(tl) and tl[0].indoor
    if kind == "all_accessible": return bool(tl) and all(t.accessible for t in tl)
    if kind == "all_parking": return bool(tl) and all(t.parking for t in tl)
    if kind == "no_dietary": return all(value not in t.dietary_tags for t in tl)
    if kind == "total_price_lte": return r.total_price_twd <= value
    if kind == "ends_by": return all(int(t.end[:2]) < value or t.end == f"{value:02d}:00" for t in tl)
    if kind == "lunch_tag":
        food = [t for t in tl if t.category == "restaurant"]
        return bool(food) and value in food[0].dietary_tags
    if kind == "rejected_reason_contains":
        return any(value in why for _, why in r.rejected)
    if kind == "conflict_contains":
        return any(value in c for c in r.conflicts)
    raise ValueError(f"unknown check kind: {kind}")


def main():
    cases = json.loads((pathlib.Path(__file__).parent / "cases.json").read_text())
    auto_total = auto_pass = manual_total = cases_pass = 0
    for c in cases:
        r = plan_trip(TripRequest(**c["request"]))
        fails, manuals = [], 0
        for chk in c["checks"]:
            if chk["kind"] == "manual":
                manuals += 1
                continue
            auto_total += 1
            if check(chk["kind"], chk.get("value"), r):
                auto_pass += 1
            else:
                fails.append(chk["kind"])
        manual_total += manuals
        ok = not fails
        cases_pass += ok
        print(f"#{c['id']:02d} {'PASS' if ok else 'FAIL ' + ','.join(fails)}"
              f"{f' (manual x{manuals})' if manuals else ''}  {c['prompt']}")
    print(f"\n自動檢查：{auto_pass}/{auto_total} 通過"
          f"（{auto_pass / auto_total:.1%}）；案例全過：{cases_pass}/{len(cases)}；"
          f"manual 檢查 {manual_total} 項未計入（需真實資料/人工核對）")
    return 0 if auto_pass == auto_total else 1


if __name__ == "__main__":
    raise SystemExit(main())
