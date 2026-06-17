from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # JWT Authentication Endpoints
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Custom App Endpoints (API namespace routing)
    path('api/products/', include('products.urls', namespace='products')),
    path('api/partners/', include('partners.urls', namespace='partners')),
    path('api/inventory/', include('inventory.urls', namespace='inventory')),
    path('api/orders/', include('orders.urls', namespace='orders')),
]
