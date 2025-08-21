from rest_framework import serializers 
from .models import Product, Category, Order 
 
class ProductSerializer(serializers.ModelSerializer): 
    category = serializers.StringRelatedField() 
 
    class Meta: 
        model = Product 
        fields = ['id', 'name', 'description', 'price', 'category'] 

class CategorySerializer(serializers.ModelSerializer): 
    products = ProductSerializer(many=True) 
 
    class Meta: 
        model = Category 
        fields = ['id', 'name', 'products'] 
 
 
class OrderSerializer(serializers.ModelSerializer): 
    products = ProductSerializer(many=True) 
 
    class Meta: 
        model = Order 
        fields = ['id', 'user', 'products', 'total_price', 'created_at'] 