from datetime import date

from django.db.models import Sum
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from sales.models import Sale, SaleItem
from inventory.models import Batch


class DailySalesReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = date.today()
        qs = Sale.objects.filter(created_at__date=today)
        total = qs.aggregate(total=Sum("total_amount"))["total"] or 0
        return Response({"date": today, "total_sales": total})


class TopProductsReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = (
            SaleItem.objects.values("product__id", "product__name")
            .annotate(total_qty=Sum("quantity"))
            .order_by("-total_qty")[:10]
        )
        return Response(list(qs))


class ExpiryReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = Batch.objects.select_related("product").order_by("expiry_date")
        data = [
            {
                "product": b.product.name,
                "batch_number": b.batch_number,
                "expiry_date": b.expiry_date,
                "quantity": b.quantity,
            }
            for b in qs
        ]
        return Response(data)


