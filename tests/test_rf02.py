import unittest
from routeflow.app import Application


class RF02(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_new_rate_applies_without_refresh(self):
        self.assertEqual(self.app.quotes.quote("north", 2, "standard"), 200)
        self.app.tariffs.update("north", 150)
        self.assertEqual(self.app.quotes.quote("north", 2, "standard"), 300)

    def test_new_rate_applies_to_new_booking(self):
        self.app.bookings.confirm("south", 1, "standard")
        self.app.tariffs.update("south", 90)
        self.assertEqual(self.app.bookings.confirm("south", 1, "standard")["amount"], 90)