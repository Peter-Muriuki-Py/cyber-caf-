from rest_framework import serializers
from .models import Service,StockLog,StockItem,Transaction

class ServiceSerializer(serializers.ModelSerializer):
    class meta:
        model = Service
        fields = '__all__'
        
class StockItemSerializer(serializers.ModelSerializer):
    class meta:
        model = StockItem
        fields = '__all__'

class StocklogSerializer(serializers.ModelSerializer):
    class meta:
        model = StockLog
        fields = '__all__'
        
class TransactionSerializer(serializers.ModelSerializer):
    class meta:
        model = Transaction
        fields = '__all__'