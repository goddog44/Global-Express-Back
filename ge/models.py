from django.db import models
from django.contrib.auth.models import User

class Shipment(models.Model):
    SHIPMENT_STATUS = [
        ('pre_transit', 'Pre-Transit'),
        ('in_transit', 'In Transit'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('returned', 'Returned'),
    ]
    
    SHIPMENT_TYPE = [
        ('envelope', 'Envelope'),
        ('package', 'Package'),
        ('pallet', 'Pallet'),
    ]
    
    SHIPPING_MODE = [
        ('land', 'Land Shipping'),
        ('air', 'Air Shipping'),
        ('sea', 'Sea Shipping'),
    ]
    
    PAYMENT_MODE = [
        ('bacs', 'BACS'),
        ('credit_card', 'Credit Card'),
        ('paypal', 'PayPal'),
    ]

    tracking_number = models.CharField(max_length=50, unique=True)
    carrier_reference = models.CharField(max_length=50, blank=True, null=True)
    
    # Sender information
    sender_name = models.CharField(max_length=100)
    sender_address = models.TextField()
    sender_phone = models.CharField(max_length=20)
    sender_email = models.EmailField()
    
    # Receiver information
    receiver_name = models.CharField(max_length=100)
    receiver_address = models.TextField()
    receiver_phone = models.CharField(max_length=20)
    receiver_email = models.EmailField()
    
    # Shipment details
    origin_country = models.CharField(max_length=100)
    destination_country = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=SHIPMENT_STATUS)
    carrier = models.CharField(max_length=50)
    shipment_type = models.CharField(max_length=20, choices=SHIPMENT_TYPE)
    weight = models.DecimalField(max_digits=10, decimal_places=2)  # in kg
    shipping_mode = models.CharField(max_length=20, choices=SHIPPING_MODE)
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_MODE)
    total_freight = models.DecimalField(max_digits=10, decimal_places=2)
    expected_delivery_date = models.DateField()
    departure_time = models.TimeField()
    pickup_date = models.DateField()
    pickup_time = models.TimeField()
    comments = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.tracking_number} - {self.get_status_display()}"

class Package(models.Model):
    shipment = models.ForeignKey(Shipment, related_name='packages', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    piece_type = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    length = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)  # in cm
    width = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)   # in cm
    height = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)  # in cm
    weight = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)  # in kg
    
    def __str__(self):
        return f"{self.quantity}x {self.piece_type} for {self.shipment.tracking_number}"

class ShipmentHistory(models.Model):
    shipment = models.ForeignKey(Shipment, related_name='history', on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    updated_by = models.CharField(max_length=50)
    remarks = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-time']
    
    def __str__(self):
        return f"{self.shipment.tracking_number} - {self.status} at {self.location}"