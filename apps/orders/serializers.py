from rest_framework import serializers
from products.models import Product
from .models import Order

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = [
            'id', 
            'product', 
            'quantity', 
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']

    def validate(self, attrs):
        product = attrs.get('product')
        quantity = attrs.get('quantity')

        if quantity <= 0:
            raise serializers.ValidationError(
                {"quantity": "Quantity must be greater than zero."}
            )

        # Basic check to avoid redundant database calls if we already know stock is low.
        # Note: Under high load, concurrent transactions might pass this check, but the
        # database-level atomic lock in Order.save() will serve as the final source of truth.
        if product.stock_quantity < quantity:
            raise serializers.ValidationError(
                {"quantity": f"Cannot place order. Stock quantity ({product.stock_quantity}) is less than requested quantity ({quantity})."}
            )

        return attrs

    def create(self, validated_data):
        try:
            return super().create(validated_data)
        except ValueError as e:
            # Catch ValueError raised from model's save() method and convert to ValidationError.
            # This ensures we return 400 Bad Request instead of 500 Internal Server Error.
            raise serializers.ValidationError({"non_field_errors": str(e)})
