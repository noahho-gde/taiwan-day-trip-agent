"""CLI demo: python -m app.demo [--destination 宜蘭] [--rain] [--budget 1000]
[--accessible] [--parking] [--indoor-only] [--no-beef] [--lunch 海鮮]
[--start 9] [--return-by 16]
Mock data only; no API key needed, no real places.
"""
import argparse

from .planner import plan_trip
from .schemas import TripRequest
from .tools_mock import destinations


def main(argv=None):
    ap = argparse.ArgumentParser(description="Taiwan Day Trip Agent demo (mock data)")
    ap.add_argument("--destination", default="宜蘭", choices=destinations())
    ap.add_argument("--rain", action="store_true", help="雨天：室內優先")
    ap.add_argument("--indoor-only", action="store_true")
    ap.add_argument("--budget", type=int, default=0, help="全日預算（元），0=不限")
    ap.add_argument("--accessible", action="store_true")
    ap.add_argument("--parking", action="store_true")
    ap.add_argument("--no-beef", action="store_true")
    ap.add_argument("--lunch", default="")
    ap.add_argument("--start", type=int, default=9)
    ap.add_argument("--return-by", type=int, default=16)
    a = ap.parse_args(argv)

    req = TripRequest(
        destination=a.destination, weather="rainy" if a.rain else "sunny",
        indoor_only=a.indoor_only, budget_twd=a.budget,
        needs_accessible=a.accessible, needs_parking=a.parking,
        dietary_restrictions=["牛肉"] if a.no_beef else [],
        lunch_preference=a.lunch, start_hour=a.start, return_by_hour=a.return_by)
    r = plan_trip(req)
    print(f"== {a.destination} 一日行程（mock 資料，非真實地點）"
          f"{'｜雨天' if a.rain else ''}{'｜預算 ' + str(a.budget) + ' 元' if a.budget else ''} ==")
    for t in r.timeline:
        print(f"{t.start}-{t.end}  {t.place}  [{t.source}]")
        print(f"           理由：{t.reason}")
    print(f"預估總花費：{r.total_price_twd} 元")
    if r.rejected:
        print("-- 淘汰 --")
        for name, why in r.rejected:
            print(f"  {name}：{why}")
    if r.conflicts:
        print("-- 衝突/調整 --")
        for c in r.conflicts:
            print(f"  {c}")
    return r


if __name__ == "__main__":
    main()
