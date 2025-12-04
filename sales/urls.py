from django.urls import path

from .views import PosScreenView

urlpatterns = [
    path("pos/", PosScreenView.as_view(), name="pos-screen"),
]


