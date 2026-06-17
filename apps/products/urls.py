from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import ProductViewSet

app_name = 'products'

router = SimpleRouter()
router.register(r'', ProductViewSet, basename='product')

urlpatterns = [
    path('', include(router.urls)),
]
