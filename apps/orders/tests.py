from django.test import TestCase
from django.utils import timezone
from products.models import Product
from orders.models import Order


class OrderModelTests(TestCase):
    def setUp(self):
        """Create a reusable product for all order tests."""
        self.product = Product.objects.create(
            code='PROD001',
            name='Test Product',
            description='A product for testing orders',
            price=25.00,
            stock_quantity=10,
        )

    def test_order_creates_and_decrements_stock(self):
        """Creating an order for 3 units should reduce stock from 10 to 7."""
        order = Order.objects.create(product=self.product, quantity=3)

        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 7)
        self.assertEqual(order.quantity, 3)
        self.assertEqual(order.product, self.product)

    def test_insufficient_stock_raises_error(self):
        """Ordering more units than available stock should raise ValueError."""
        with self.assertRaises(ValueError) as context:
            Order.objects.create(product=self.product, quantity=10_000)

        # Stock must remain unchanged after the failed order
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 10)
        self.assertIn("Stock quantity", str(context.exception))

    def test_order_creation_timestamp(self):
        """The created_at field should be automatically populated on creation."""
        before = timezone.now()
        order = Order.objects.create(product=self.product, quantity=1)
        after = timezone.now()

        self.assertIsNotNone(order.created_at)
        self.assertGreaterEqual(order.created_at, before)
        self.assertLessEqual(order.created_at, after)
