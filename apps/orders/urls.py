from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import OrderViewSet

app_name = 'orders' 

router = SimpleRouter()
router.register(r'', OrderViewSet)

urlpatterns = [
    path('', include(router.urls)),
]