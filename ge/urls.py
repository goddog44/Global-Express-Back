from django.urls import path
from .views import ShipmentDetailView

urlpatterns = [
    path('shipments/<str:tracking_number>/', ShipmentDetailView.as_view(), name='shipment-detail'),
]