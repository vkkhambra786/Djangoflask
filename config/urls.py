"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from django.http import JsonResponse


def api_root(request):
    """API root endpoint with available endpoints"""
    return JsonResponse({
        'message': 'Welcome to the Full Stack Data Engineer Demo API',
        'endpoints': {
            'admin': '/admin/',
            'api': {
                'products': '/api/products/',
                'categories': '/api/categories/',
                'reviews': '/api/reviews/',
                'external': {
                    'weather': '/api/external/weather/?city=London',
                    'placeholder_users': '/api/external/placeholder_users/',
                },
                'analytics': {
                    'dashboard': '/api/analytics/dashboard/',
                    'category_distribution': '/api/analytics/category-distribution/',
                    'price_analysis': '/api/analytics/price-analysis/',
                    'stock_analysis': '/api/analytics/stock-analysis/',
                    'rating_distribution': '/api/analytics/rating-distribution/',
                    'chart': '/api/analytics/chart/?type=category|price|stock|rating',
                },
            },
            'docs': '/api/docs/',
        },
        'version': '1.0.0',
    })


urlpatterns = [
    path('', api_root, name='api-root'),
    path('admin/', admin.site.urls),
    path('api/', include('products.urls')),
    path('api/analytics/', include('analytics.urls')),
    path('api/docs/', include('rest_framework.urls')),
]

