from django.urls import path
from . import views_api

urlpatterns = [
    path("reports/daily-sales/", views_api.DailySalesReportView.as_view(), name="daily-sales-report"),
    path("reports/top-products/", views_api.TopProductsReportView.as_view(), name="top-products-report"),
    path("reports/expiry/", views_api.ExpiryReportView.as_view(), name="expiry-report"),
]


