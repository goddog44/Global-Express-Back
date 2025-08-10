from rest_framework import serializers
from .models import Shipment, Package, ShipmentHistory

class PackageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Package
        fields = '__all__'

class ShipmentHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ShipmentHistory
        fields = '__all__'

class ShipmentSerializer(serializers.ModelSerializer):
    packages = PackageSerializer(many=True, read_only=True)
    history = ShipmentHistorySerializer(many=True, read_only=True)
    
    class Meta:
        model = Shipment
        fields = '__all__'