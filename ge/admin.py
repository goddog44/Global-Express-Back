from django.contrib import admin
from .models import Shipment, Package, ShipmentHistory

class PackageInline(admin.TabularInline):
    model = Package
    extra = 1

class ShipmentHistoryInline(admin.TabularInline):
    model = ShipmentHistory
    extra = 1
    readonly_fields = ('created_at',)

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        'tracking_number',
        'sender_name',
        'receiver_name',
        'status',
        'expected_delivery_date',
    )
    list_filter = ('status', 'carrier', 'shipping_mode')
    search_fields = (
        'tracking_number',
        'sender_name',
        'receiver_name',
        'carrier_reference',
    )
    inlines = [PackageInline, ShipmentHistoryInline]
    fieldsets = (
        (None, {
            'fields': ('tracking_number', 'carrier_reference', 'status')
        }),
        ('Sender Information', {
            'fields': (
                'sender_name',
                'sender_address',
                'sender_phone',
                'sender_email',
            )
        }),
        ('Receiver Information', {
            'fields': (
                'receiver_name',
                'receiver_address',
                'receiver_phone',
                'receiver_email',
            )
        }),
        ('Shipment Details', {
            'fields': (
                'origin_country',
                'destination_country',
                'carrier',
                'shipment_type',
                'weight',
                'shipping_mode',
                'payment_mode',
                'total_freight',
                'expected_delivery_date',
                'departure_time',
                'pickup_date',
                'pickup_time',
                'comments',
            )
        }),
    )

admin.site.register(Package)
admin.site.register(ShipmentHistory)