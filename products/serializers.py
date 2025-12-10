from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    """
    Simple Product serializer for basic CRUD operations
    Task Requirement: Basic CRUD functionality via REST APIs
    """
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock_quantity', 
                  'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

