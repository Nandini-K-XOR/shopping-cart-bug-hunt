import unittest

from shopping_cart import (
    CartItem,
    calculate_subtotal,
    calculate_tax,
    calculate_total,
    discount_for_members,
    find_item,
)


class ShoppingCartTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            CartItem("Notebook", 4.50, 2),
            CartItem("Pen", 1.25, 3),
        ]

    def test_subtotal(self):
        self.assertEqual(calculate_subtotal(self.items), 12.75)

    def test_tax(self):
        self.assertEqual(calculate_tax(100), 8.25)

    def test_total(self):
        self.assertAlmostEqual(calculate_total(self.items), 13.80)

    def test_member_discount_threshold(self):
        self.assertEqual(discount_for_members([CartItem("Book", 20)], True), 20)
        self.assertEqual(discount_for_members([CartItem("Book", 21)], True), 16)

    def test_find_item_is_case_insensitive(self):
        found = find_item(self.items, "notebook")
        self.assertIsNotNone(found)
        self.assertEqual(found.name, "Notebook")


if __name__ == "__main__":
    unittest.main()
