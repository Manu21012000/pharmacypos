from django.contrib import admin

# Register your models here.
from .models import Product, Batch, StockMovement, Supplier

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', "sku", "description"]
@admin.register(Batch)    
class BatchAdmin(admin.ModelAdmin):
    list_display = ["product", "batch_number"]