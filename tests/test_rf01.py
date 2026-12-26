import unittest
from routeflow.app import Application


class RF01(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_standard_then_express(self):
        q = self.app.quotes
        self.assertEqual(q.quote("north", 2, "standard"), 200)
        self.assertEqual(q.quote("north", 2, "express"), 400)

    def test_express_then_standard(self):
        q = self.app.quotes
        self.assertEqual(q.quote("south", 3, "express"), 480)
        self.assertEqual(q.quote("south", 3, "standard"), 240)

    def test_two_bookings_same_weight(self):
        a = self.app.bookings.confirm("north", 2, "standard")
        b = self.app.bookings.confirm("north", 2, "express")
        self.assertEqual((a["amount"], b["amount"]), (200, 400))
