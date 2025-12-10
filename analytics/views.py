from rest_framework.decorators import api_view
from rest_framework.response import Response
from products.models import Product
from django.db.models import Sum, Avg, Count
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64


@api_view(['GET'])
def dashboard_stats(request):
    products = Product.objects.all()
    return Response({
        'total_products': products.count(),
        'total_inventory_value': float(products.aggregate(Sum('price'))['price__sum'] or 0),
        'average_price': float(products.aggregate(Avg('price'))['price__avg'] or 0),
        'total_stock': products.aggregate(Sum('stock_quantity'))['stock_quantity__sum'] or 0
    })


@api_view(['GET'])
def generate_chart(request):
    products = Product.objects.values('name').annotate(stock=Sum('stock_quantity'))[:10]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    names = [p['name'][:15] for p in products]
    stocks = [p['stock'] for p in products]
    
    ax.bar(names, stocks, color='#667eea')
    ax.set_xlabel('Products')
    ax.set_ylabel('Stock Quantity')
    ax.set_title('Product Stock Distribution')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close()
    
    return Response({'chart': f'data:image/png;base64,{image_base64}'})
