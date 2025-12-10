from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
import requests


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ExternalAPIViewSet(viewsets.ViewSet):
    @action(detail=False, methods=['get'])
    def users(self, request):
        try:
            url = 'https://jsonplaceholder.typicode.com/users'
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            users = response.json()
            return Response({'success': True, 'count': len(users), 'users': users[:5]})
        except requests.RequestException as e:
            return Response({'error': str(e)}, status=503)
