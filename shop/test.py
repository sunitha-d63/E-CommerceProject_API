from rest_framework.test import APITestCase 
from rest_framework import status 
from .models import Product 
 
class ProductTests(APITestCase): 
    def test_create_product(self): 
        url = '/api/products/' 
        data = {'name': 'Laptop', 'description': 'A high-end laptop', 'price': 1500.00} 
        response = self.client.post(url, data, format='json') 
        self.assertEqual(response.status_code, status.HTTP_201_CREATED) 
        self.assertEqual(response.data['name'], 'Laptop') 