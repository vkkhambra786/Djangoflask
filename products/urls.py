from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, ExternalAPIViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'external', ExternalAPIViewSet, basename='external')

urlpatterns = router.urls
