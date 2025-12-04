from django.db import transaction
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Sale, SaleItem
from .serializers import SaleSerializer
from inventory.models import Batch


class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.prefetch_related("items").all()
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        """
        Custom create to handle POS-style nested sale items and update stock.
        Expected payload:
        {
          "payment_method": "...",
          "items": [
            {"batch_id": 1, "product_id": 2, "quantity": 1, "unit_price": "100.00"}
          ]
        }
        """
        data = request.data
        items_data = data.pop("items", [])
        sale = Sale.objects.create(
            cashier=request.user if request.user.is_authenticated else None,
            payment_method=data.get("payment_method", "cash"),
        )

        total = 0
        for item in items_data:
            batch = Batch.objects.select_for_update().get(id=item["batch_id"])
            quantity = int(item["quantity"])
            unit_price = item["unit_price"]
            line_total = quantity * float(unit_price)
            total += line_total

            if batch.quantity < quantity:
                transaction.set_rollback(True)
                return Response(
                    {"detail": "Insufficient stock for batch."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            batch.quantity -= quantity
            batch.save()

            SaleItem.objects.create(
                sale=sale,
                product=batch.product,
                batch=batch,
                quantity=quantity,
                unit_price=unit_price,
                line_total=line_total,
            )

        sale.total_amount = total
        sale.save()
        serializer = self.get_serializer(sale)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


