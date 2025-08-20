"""
Unit tests for the main application
"""
import unittest
import json
import os
from src.app import create_app

class TestApp(unittest.TestCase):
    
    def setUp(self):
        """Set up test client"""
        os.environ['ENVIRONMENT'] = 'development'
        os.environ['APP_NAME'] = 'Test App'
        
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True
    
    def test_home_endpoint(self):
        """Test home endpoint"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIn('message', data)
        self.assertEqual(data['status'], 'healthy')
        self.assertEqual(data['branch'], 'dev')
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'healthy')

if __name__ == '__main__':
    unittest.main()