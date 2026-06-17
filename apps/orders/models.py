from django.db import models, transaction
from products.models import Product

class Order(models.Model):
    product = models.ForeignKey(
        Product, 
        on_delete=models.CASCADE, 
        related_name='orders'
    )
    quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.product.name} ({self.quantity})"

    def save(self, *args, **kwargs):
        # We perform stock decrement on creation (when the order doesn't have a primary key yet)
        if self.pk is None:
            # We use an atomic transaction block and select_for_update() to prevent race conditions
            with transaction.atomic():
                # Lock the specific product row to ensure accurate stock evaluation
                product = Product.objects.select_for_update().get(pk=self.product_id)
                if product.stock_quantity < self.quantity:
                    raise ValueError(f"Cannot place order. Stock quantity ({product.stock_quantity}) is less than requested quantity ({self.quantity}).")
                
                product.stock_quantity -= self.quantity
                product.save(update_fields=['stock_quantity'])
                
        super().save(*args, **kwargs)
