import unittest
from routeflow.app import Application


class CR04(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_overnight_price_and_lane(self):
        o = self.app.bookings.confirm("north", 2, "overnight")
        self.assertEqual(o["amount"], 600)
        self.assertEqual(self.app.dispatch.lane(self.app.store.get(o["number"])), "priority")

    def test_new_zone_at_runtime(self):
        self.app.tariffs.update("east", 90)
        self.assertEqual(self.app.bookings.confirm("east", 2, "overnight")["amount"], 540)

    def test_old_services_unchanged(self):
        self.assertEqual(self.app.bookings.confirm("south", 2, "standard")["amount"], 160)
        o = self.app.bookings.confirm("south", 1, "standard")
        self.assertEqual(self.app.dispatch.lane(self.app.store.get(o["number"])), "regular")

    def test_unknown_service_still_rejected(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("north", 1, "drone")
