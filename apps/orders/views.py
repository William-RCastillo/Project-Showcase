from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import Order
from .serializers import OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    """
    API endpoint for managing orders.

    list:   GET    /api/orders/
    create: POST   /api/orders/
    read:   GET    /api/orders/{id}/
    update: PUT    /api/orders/{id}/
    delete: DELETE /api/orders/{id}/
    """
    queryset = Order.objects.select_related('product').all()
    serializer_class = OrderSerializer
    ordering = ['-created_at']