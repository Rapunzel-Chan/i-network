from rest_framework import serializers
from .models import Product, NetworkElement


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class NetworkElementSerializer(serializers.ModelSerializer):
    debt = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = NetworkElement
        fields = '__all__'
        swagger_schema_fields = {
            'description': 'Элемент сети электроники',
            'properties': {
                'debt': {
                    'description': 'Задолженность перед поставщиком',
                    'readOnly': True
                }
            }
        }

