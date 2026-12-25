import unittest

from app.planner import plan_trip
from app.schemas import Place, TripRequest
from app.tools_mock import destinations, search_places


def names(r):
    return [t.place for t in r.timeline]


class PlannerTest(unittest.TestCase):
    def test_yilan_family_trip(self):
        req = TripRequest(destination="宜蘭", party="帶爸媽", lunch_preference="海鮮",
                          return_by_hour=16, needs_accessible=True)
        r = plan_trip(req)
        self.assertIn("mock-礁溪海鮮餐廳", names(r))
        self.assertNotIn("mock-宜蘭週六公休小吃", names(r))
        self.assertNotIn("mock-宜蘭山路觀景台", names(r))
        self.assertNotIn("mock-宜蘭低評分紀念品店", names(r))
        for t in r.timeline:
            self.assertTrue(t.source and t.reason)
            self.assertTrue(t.accessible)

    def test_no_source_no_output(self):
        r = plan_trip(TripRequest(destination="x"),
                      places=[Place("無來源店", "cafe", 5.0, True, True, "")])
        self.assertEqual(r.timeline, [])
        self.assertEqual(len(r.rejected), 1)

    def test_deadline_conflict_reported(self):
        r = plan_trip(TripRequest(destination="x", start_hour=15, return_by_hour=16),
                      places=[Place("遠方景點", "attraction", 4.9, True, True, "mock",
                                    stay_minutes=120, travel_minutes_from_prev=60)])
        self.assertEqual(r.timeline, [])
        self.assertTrue(r.conflicts)

    def test_rainy_indoor_first(self):
        sunny = plan_trip(TripRequest(destination="基隆", return_by_hour=19))
        rainy = plan_trip(TripRequest(destination="基隆", weather="rainy", return_by_hour=19))
        self.assertTrue(rainy.timeline[0].indoor)
        rainy_indoor = [t.indoor for t in rainy.timeline[:2]]
        self.assertEqual(rainy_indoor, [True, True])
        self.assertNotEqual(names(sunny), names(rainy))

    def test_indoor_only_rejects_outdoor(self):
        r = plan_trip(TripRequest(destination="基隆", weather="rainy",
                                  indoor_only=True, return_by_hour=19))
        self.assertTrue(all(t.indoor for t in r.timeline))
        self.assertTrue(any("室內限定" in why for _, why in r.rejected))

    def test_budget_total_enforced(self):
        r = plan_trip(TripRequest(destination="台中", budget_twd=1000))
        self.assertLessEqual(r.total_price_twd, 1000)
        self.assertTrue(any("預算" in why for _, why in r.rejected))

    def test_dietary_restriction(self):
        r = plan_trip(TripRequest(destination="台中", dietary_restrictions=["牛肉"]))
        self.assertNotIn("mock-台中牛肉餐廳", names(r))
        self.assertTrue(all("牛肉" not in t.dietary_tags for t in r.timeline))
        self.assertTrue(any("飲食禁忌" in why for _, why in r.rejected))

    def test_parking_filter(self):
        r = plan_trip(TripRequest(destination="淡水", needs_parking=True, return_by_hour=19))
        self.assertTrue(all(t.parking for t in r.timeline))
        self.assertTrue(any("停車" in why for _, why in r.rejected))

    def test_walking_limit(self):
        r = plan_trip(TripRequest(destination="宜蘭", max_walking_minutes=10,
                                  return_by_hour=19))
        self.assertNotIn("mock-宜蘭湖畔步道", names(r))
        self.assertTrue(any("步行" in why for _, why in r.rejected))

    def test_lunch_preference_prioritised(self):
        r = plan_trip(TripRequest(destination="台中", lunch_preference="素食"))
        food = [t for t in r.timeline if t.category == "restaurant"]
        self.assertTrue(food and "素食" in food[0].dietary_tags)

    def test_unknown_destination_no_fabrication(self):
        r = plan_trip(TripRequest(destination="花蓮"))
        self.assertEqual(r.timeline, [])
        self.assertTrue(any("不編造" in c for c in r.conflicts))

    def test_mock_destinations_labelled(self):
        self.assertGreaterEqual(len(destinations()), 3)
        for d in destinations():
            for p in search_places(d):
                self.assertEqual(p.source, "mock")
                self.assertTrue(p.name.startswith("mock-"))

    def test_every_rejection_has_reason(self):
        r = plan_trip(TripRequest(destination="台中", budget_twd=800,
                                  dietary_restrictions=["牛肉"], needs_parking=True))
        for name, why in r.rejected:
            self.assertTrue(name and why)


if __name__ == "__main__":
    unittest.main()
