from django.test import TestCase
from core.utils import Rectangle


class RectangleTest(TestCase):
    def test_iteration_order_and_values(self):
        rect = Rectangle(length=7, width=2)
        self.assertEqual(list(rect), [{'length': 7}, {'width': 2}])
