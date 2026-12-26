import unittest
from routeflow.app import Application


class RF03(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_receipt_amount_frozen_after_tariff_update(self):
        order = self.app.bookings.confirm("north", 2, "standard")
        self.app.tariffs.update("north", 150)
        self.assertEqual(self.app.receipts.receipt(order["number"])["amount"], 200)

    def test_receipt_amount_frozen_after_refresh(self):
        order = self.app.bookings.confirm("south", 3, "express")
        self.app.tariffs.update("south", 10)
        self.app.quotes.refresh()
        self.assertEqual(self.app.receipts.receipt(order["number"])["amount"], 480)

    def test_receipt_equals_confirmed_amount(self):
        order = self.app.bookings.confirm("north", 1, "express")
        self.assertEqual(self.app.receipts.receipt(order["number"])["amount"], order["amount"])


class Validation(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_zero_weight(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("north", 0, "standard")

    def test_unknown_zone_is_value_error(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("moon", 1, "standard")

    def test_non_integer_weight(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("north", 1.5, "standard")

    def test_bool_weight(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("north", True, "standard")

    def test_failed_confirm_creates_no_booking(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("moon", 1, "standard")
        self.assertEqual(self.app.bookings.confirm("north", 1, "standard")["number"], 1)
