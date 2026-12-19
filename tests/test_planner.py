import unittest

from app.planner import plan_trip
from app.schemas import Place, TripRequest


class PlannerTest(unittest.TestCase):
    def test_yilan_family_trip(self):
        req = TripRequest(destination="宜蘭", party="帶爸媽", lunch_preference="海鮮",
                          return_by_hour=16, needs_accessible=True)
        r = plan_trip(req)
        names = [t.place for t in r.timeline]
        self.assertIn("礁溪海鮮餐廳", names)
        self.assertNotIn("週六公休小吃", names)      # closed
        self.assertNotIn("山路觀景台", names)        # not accessible
        self.assertNotIn("低評分紀念品店", names)    # rating
        for t in r.timeline:
            self.assertTrue(t.source and t.reason)   # grounding required

    def test_no_source_no_output(self):
        req = TripRequest(destination="x")
        r = plan_trip(req, places=[Place("無來源店", "cafe", 5.0, True, True, "")])
        self.assertEqual(r.timeline, [])
        self.assertEqual(len(r.rejected), 1)

    def test_deadline_conflict_reported(self):
        req = TripRequest(destination="x", start_hour=15, return_by_hour=16)
        r = plan_trip(req, places=[Place("遠方景點", "attraction", 4.9, True, True,
                                         "mock", stay_minutes=120, travel_minutes_from_prev=60)])
        self.assertEqual(r.timeline, [])
        self.assertTrue(r.conflicts)


if __name__ == "__main__":
    unittest.main()
