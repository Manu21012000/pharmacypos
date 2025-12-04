from datetime import date, timedelta

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Supplier, Product, Batch
from .serializers import SupplierSerializer, ProductSerializer, BatchSerializer


class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [IsAuthenticated]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"])
    def low_stock(self, request):
        low_stock_qs = self.queryset.filter(batches__quantity__lte=models.F("reorder_level"))
        serializer = self.get_serializer(low_stock_qs.distinct(), many=True)
        return Response(serializer.data)


class BatchViewSet(viewsets.ModelViewSet):
    queryset = Batch.objects.select_related("product", "supplier").all()
    serializer_class = BatchSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"])
    def expiring_soon(self, request):
        today = date.today()
        threshold = today + timedelta(days=30)
        qs = self.queryset.filter(expiry_date__range=(today, threshold))
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)


