from rest_framework import serializers

from .models import Supplier, Product, Batch


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class BatchSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        source="product", queryset=Product.objects.all(), write_only=True
    )

    class Meta:
        model = Batch
        fields = [
            "id",
            "product",
            "product_id",
            "batch_number",
            "expiry_date",
            "quantity",
            "supplier",
            "created_at",
        ]


