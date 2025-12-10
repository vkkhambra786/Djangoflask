from django.core.management.base import BaseCommand
from products.models import Product
import random


class Command(BaseCommand):
    help = 'Seeds the database with sample product data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')
        
        # Clear existing products
        Product.objects.all().delete()
        
        # Create sample products
        products_data = [
            {'name': 'Laptop Pro 15', 'price': 1299.99, 'stock': 25},
            {'name': 'Wireless Mouse', 'price': 29.99, 'stock': 150},
            {'name': 'USB-C Cable', 'price': 12.99, 'stock': 200},
            {'name': 'Bluetooth Headphones', 'price': 89.99, 'stock': 75},
            {'name': 'Smartphone X', 'price': 899.99, 'stock': 50},
            {'name': 'Cotton T-Shirt', 'price': 19.99, 'stock': 100},
            {'name': 'Jeans Classic', 'price': 49.99, 'stock': 80},
            {'name': 'Winter Jacket', 'price': 129.99, 'stock': 30},
            {'name': 'Running Shoes', 'price': 79.99, 'stock': 60},
            {'name': 'Python Programming Book', 'price': 39.99, 'stock': 45},
            {'name': 'Data Science Handbook', 'price': 49.99, 'stock': 35},
            {'name': 'Fiction Novel', 'price': 14.99, 'stock': 90},
            {'name': 'Garden Tools Set', 'price': 69.99, 'stock': 40},
            {'name': 'LED Light Bulbs', 'price': 24.99, 'stock': 120},
            {'name': 'Kitchen Knife Set', 'price': 89.99, 'stock': 55},
            {'name': 'Yoga Mat', 'price': 29.99, 'stock': 70},
            {'name': 'Dumbbells Set', 'price': 119.99, 'stock': 25},
            {'name': 'Tennis Racket', 'price': 149.99, 'stock': 20},
            {'name': 'Board Game Classic', 'price': 34.99, 'stock': 65},
            {'name': 'Building Blocks', 'price': 24.99, 'stock': 85},
            {'name': 'Remote Control Car', 'price': 59.99, 'stock': 40},
            {'name': 'Organic Coffee Beans', 'price': 15.99, 'stock': 100},
            {'name': 'Green Tea Pack', 'price': 9.99, 'stock': 150},
            {'name': 'Protein Powder', 'price': 39.99, 'stock': 60},
            {'name': 'Face Cream', 'price': 29.99, 'stock': 80},
            {'name': 'Shampoo & Conditioner', 'price': 19.99, 'stock': 110},
            {'name': 'Makeup Kit', 'price': 79.99, 'stock': 45},
            {'name': 'Coffee Maker', 'price': 89.99, 'stock': 30},
        ]
        
        for prod_data in products_data:
            product = Product.objects.create(
                name=prod_data['name'],
                description=f"High-quality {prod_data['name'].lower()} for everyday use. Great value and performance.",
                price=prod_data['price'],
                stock_quantity=prod_data['stock']
            )
            self.stdout.write(f'Created product: {product.name}')
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created {len(products_data)} products'))
