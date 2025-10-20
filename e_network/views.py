from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, filters
from .models import Product, NetworkElement
from .serializers import ProductSerializer, NetworkElementSerializer
from rest_framework.permissions import BasePermission
from .pagination import StandardResultsSetPagination
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers
from django.core.cache import cache
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class IsActiveEmployee(BasePermission):
    def has_permission(self, request, view):
        user = getattr(request, 'user', None)
        return bool(user and user.is_authenticated and user.is_active and user.is_staff)


class NetworkElementViewSet(viewsets.ModelViewSet):
    permission_classes = [IsActiveEmployee]
    pagination_class = StandardResultsSetPagination
    queryset = NetworkElement.objects.all()
    serializer_class = NetworkElementSerializer
    filter_backends = [filters.SearchFilter]
    filterset_fields = ['country']
    search_fields = ['city']

    def get_queryset(self):
        return super().get_queryset().filter(debt__gte=0)

    @method_decorator(cache_page(60 * 15))
    @method_decorator(vary_on_headers('Authorization'))
    @swagger_auto_schema(
        operation_description="Получить список элементов сети",
        manual_parameters=[
            openapi.Parameter(
                'country',
                openapi.IN_QUERY,
                description="Фильтрация по стране",
                type=openapi.TYPE_STRING
            )
        ]
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @method_decorator(cache_page(60 * 5))
    @method_decorator(vary_on_headers('Authorization'))
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    def perform_update(self, serializer):
        instance = serializer.save()
        try:
            cache.clear()
        except Exception:
            pass

