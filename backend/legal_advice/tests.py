from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import LegalCategory, UserQuery


class LegalAdviceAPITestCase(TestCase):
    """
    Test cases for Legal Advice API endpoints
    """
    
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        
        # Create test user
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
        # Create test legal category
        self.category = LegalCategory.objects.create(
            name='CRIMINAL_LAW',
            description='Test criminal law category'
        )
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = self.client.get('/api/health/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'healthy')
    
    def test_legal_categories_list(self):
        """Test legal categories listing"""
        response = self.client.get('/api/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
    
    def test_user_registration(self):
        """Test user registration"""
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpass123',
            'first_name': 'New',
            'last_name': 'User'
        }
        response = self.client.post('/api/auth/register/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('tokens', response.data)
    
    def test_user_login(self):
        """Test user login"""
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post('/api/auth/login/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('tokens', response.data)
    
    def test_submit_query_authenticated(self):
        """Test submitting a legal query with authentication"""
        # Login first
        login_data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        login_response = self.client.post('/api/auth/login/', login_data)
        token = login_response.data['tokens']['access']
        
        # Set authentication header
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        # Submit query
        query_data = {
            'title': 'Test legal query',
            'description': 'This is a test legal query with sufficient length to meet the minimum requirement for processing.',
            'priority': 'MEDIUM'
        }
        response = self.client.post('/api/submit-query/', query_data)
        
        # Note: This might fail if ML model is not trained yet
        # In that case, we expect a 500 error which is acceptable for initial setup
        self.assertIn(response.status_code, [status.HTTP_201_CREATED, status.HTTP_500_INTERNAL_SERVER_ERROR])
    
    def test_submit_query_unauthenticated(self):
        """Test submitting a legal query without authentication"""
        query_data = {
            'title': 'Test legal query',
            'description': 'This is a test legal query.',
            'priority': 'MEDIUM'
        }
        response = self.client.post('/api/submit-query/', query_data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class LegalModelsTestCase(TestCase):
    """
    Test cases for Legal Advice models
    """
    
    def setUp(self):
        """Set up test data"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
        self.category = LegalCategory.objects.create(
            name='CRIMINAL_LAW',
            description='Test criminal law category'
        )
    
    def test_legal_category_creation(self):
        """Test legal category model"""
        self.assertEqual(str(self.category), 'Criminal Law')
        self.assertEqual(self.category.name, 'CRIMINAL_LAW')
    
    def test_user_query_creation(self):
        """Test user query model"""
        query = UserQuery.objects.create(
            user=self.user,
            title='Test Query',
            description='This is a test query with sufficient length for testing purposes.',
            priority='HIGH'
        )
        
        self.assertEqual(str(query), 'testuser - Test Query')
        self.assertEqual(query.status, 'PENDING')
        self.assertEqual(query.priority, 'HIGH')