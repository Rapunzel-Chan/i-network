from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, filters
from .models import Product, NetworkElement
from .serializers import ProductSerializer, NetworkElementSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class NetworkNodeViewSet(viewsets.ModelViewSet):
    queryset = NetworkElement.objects.all()
    serializer_class = NetworkElementSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['country']

    def get_queryset(self):
        return super().get_queryset().filter(debt__gte=0)
