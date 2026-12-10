from django.shortcuts import render
from rest_framework import viewsets
from .models import Service,Transaction
from .serializers import ServiceSerializer, TransactionSerializer
# Create your views here.
# We are displaying the data for frontend use
class ServiceViewset(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer

class TransactionViewset(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer