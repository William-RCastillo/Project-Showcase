from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from products.models import Product

User = get_user_model()

class ProductAPITests(APITestCase):
    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(
            username='testuser', 
            password='testpassword123',
            email='test@example.com'
        )
        # Create a sample product
        self.product = Product.objects.create(
            code='TEST001',
            name='Test Product',
            description='A test product description',
            price=19.99,
            stock_quantity=100
        )
        self.list_create_url = reverse('products:product-list')
        self.detail_url = reverse('products:product-detail', kwargs={'pk': self.product.pk})

    def test_list_products_unauthenticated(self):
        """Should return 200 OK even for anonymous users under AllowAny."""
        response = self.client.get(self.list_create_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_list_products_authenticated(self):
        """Should return 200 OK and list of products for authenticated users."""
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.list_create_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['code'], 'TEST001')

    def test_create_product_unauthenticated(self):
        """Should successfully create product anonymously under AllowAny."""
        data = {
            'code': 'TEST002',
            'name': 'New Product',
            'price': '29.99',
            'stock_quantity': 50
        }
        response = self.client.post(self.list_create_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)

    def test_create_product_authenticated(self):
        """Should successfully create product when authenticated."""
        self.client.force_authenticate(user=self.user)
        data = {
            'code': 'TEST002',
            'name': 'New Product',
            'price': '29.99',
            'stock_quantity': 50
        }
        response = self.client.post(self.list_create_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)
        self.assertEqual(Product.objects.get(code='TEST002').name, 'New Product')

    def test_update_product(self):
        """Should successfully update product details."""
        self.client.force_authenticate(user=self.user)
        data = {
            'code': 'TEST001',
            'name': 'Updated Name',
            'price': '24.99',
            'stock_quantity': 90
        }
        response = self.client.put(self.detail_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, 'Updated Name')
        self.assertEqual(float(self.product.price), 24.99)
        self.assertEqual(self.product.stock_quantity, 90)

    def test_delete_product(self):
        """Should successfully delete a product."""
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Product.objects.count(), 0)
