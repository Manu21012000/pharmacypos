from rest_framework.routers import DefaultRouter

from .views_api import SaleViewSet

router = DefaultRouter()
router.register(r"sales", SaleViewSet, basename="sale")

urlpatterns = router.urls


