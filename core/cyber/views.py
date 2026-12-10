from django.shortcuts import render
from rest_framework import viewsets
from .models import Service,Transaction
from .serializers import ServiceSerializer, TransactionSerializer
from .permissions import IsOwnerOrReadOnly
class ServiceViewset(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [IsOwnerOrReadOnly]

class TransactionViewset(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [IsOwnerOrReadOnly]