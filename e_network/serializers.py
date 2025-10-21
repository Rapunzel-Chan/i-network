from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer

from .models import NetworkElement, Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class NetworkElementSerializer(serializers.ModelSerializer):
    debt = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = NetworkElement
        fields = "__all__"
        swagger_schema_fields = {
            "description": "Элемент сети электроники",
            "properties": {"debt": {"description": "Задолженность перед поставщиком", "readOnly": True}},
        }


class RegisterSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
