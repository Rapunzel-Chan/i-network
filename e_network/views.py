from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, filters
from .models import Product, NetworkElement
from .serializers import ProductSerializer, NetworkElementSerializer
from rest_framework.permissions import BasePermission

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class IsActiveEmployee(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_active and request.user.is_staff


class NetworkElementViewSet(viewsets.ModelViewSet):
    permission_classes = [IsActiveEmployee]
    queryset = NetworkElement.objects.all()
    serializer_class = NetworkElementSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['country']

    def get_queryset(self):
        return super().get_queryset().filter(debt__gte=0)
