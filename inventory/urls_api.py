from rest_framework.routers import DefaultRouter

from .views_api import SupplierViewSet, ProductViewSet, BatchViewSet

router = DefaultRouter()
router.register(r"suppliers", SupplierViewSet, basename="supplier")
router.register(r"products", ProductViewSet, basename="product")
router.register(r"batches", BatchViewSet, basename="batch")

urlpatterns = router.urls


