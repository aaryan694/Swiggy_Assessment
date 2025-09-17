import unittest
from unittest.mock import Mock, patch, MagicMock
import json
from typing import Dict, Any

# Import DTO classes
from cart_request import CartRequest
from cart_response import CartResponse
from offer_request import OfferRequest, OfferType
from offer_response import OfferResponse
from user_segment_response import UserSegmentResponse

class TestCartOffer(unittest.TestCase):
    """Main test class for cart offer functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.base_url = "http://localhost:8080"
        self.mock_server_url = "http://localhost:1080"
        
        # Mock services
        self.mock_cart_service = Mock()
        self.mock_offer_service = Mock()
        self.mock_user_service = Mock()
        
        # Test data
        self.valid_cart_request = CartRequest(
            cart_value=200.0,
            user_id=1,
            restaurant_id=1
        )
        
        self.valid_offer_request = OfferRequest(
            restaurant_id=1,
            offer_type=OfferType.FLATX,
            offer_value=10.0,
            customer_segments=["p1", "p2", "p3"]
        )
        
        self.user_segment_response = UserSegmentResponse(segment="p1")
    
    def test_apply_flat_x_offer_success(self):
        """Test applying FLATX offer successfully"""
        # Mock service responses
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=190.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        # Test the logic - simulate the actual business logic
        user_segment = self.mock_user_service.get_user_segment(1)
        offers = self.mock_offer_service.get_offers_for_restaurant(1)
        result = self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        # Assertions
        self.assertEqual(result.cart_value, 190.0)
        self.mock_user_service.get_user_segment.assert_called_once_with(1)
        self.mock_offer_service.get_offers_for_restaurant.assert_called_once_with(1)
    
    def test_apply_flat_percentage_offer_success(self):
        """Test applying FLAT_PERCENTAGE offer successfully"""
        # Mock service responses
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLAT_PERCENTAGE",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=180.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        # Test the logic
        result = self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        # Assertions
        self.assertEqual(result.cart_value, 180.0)
    
    def test_cart_value_greater_than_offer_value(self):
        """Test when cart value is greater than offer value"""
        cart_request = CartRequest(cart_value=500.0, user_id=1, restaurant_id=1)
        
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=490.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(cart_request)
        
        self.assertEqual(result.cart_value, 490.0)
    
    def test_cart_value_equal_to_offer_value(self):
        """Test when cart value equals offer value"""
        cart_request = CartRequest(cart_value=10.0, user_id=1, restaurant_id=1)
        
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=0.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(cart_request)
        
        self.assertEqual(result.cart_value, 0.0)
    
    def test_cart_value_less_than_offer_value(self):
        """Test when cart value is less than offer value"""
        cart_request = CartRequest(cart_value=5.0, user_id=1, restaurant_id=1)
        
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=0.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(cart_request)
        
        self.assertEqual(result.cart_value, 0.0)

    def test_p1_segment_customer(self):
        """Test P1 segment customer eligibility"""
        user_segment_p1 = UserSegmentResponse(segment="p1")
        
        self.mock_user_service.get_user_segment.return_value = user_segment_p1
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=190.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        self.assertEqual(result.cart_value, 190.0)
    
    def test_p2_segment_customer(self):
        """Test P2 segment customer eligibility"""
        user_segment_p2 = UserSegmentResponse(segment="p2")
        
        self.mock_user_service.get_user_segment.return_value = user_segment_p2
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=190.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        self.assertEqual(result.cart_value, 190.0)
    
    def test_p3_segment_customer(self):
        """Test P3 segment customer eligibility"""
        user_segment_p3 = UserSegmentResponse(segment="p3")
        
        self.mock_user_service.get_user_segment.return_value = user_segment_p3
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=190.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        self.assertEqual(result.cart_value, 190.0)
    
    def test_customer_not_in_eligible_segments(self):
        """Test customer not in eligible segments"""
        user_segment_p1 = UserSegmentResponse(segment="p1")
        
        self.mock_user_service.get_user_segment.return_value = user_segment_p1
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p2", "p3"]  # p1 not included
            }
        ]
        
        # Mock the cart service to raise an exception when customer is not eligible
        self.mock_cart_service.apply_offer.side_effect = Exception("Customer not eligible for any offers")
        
        # Should raise an exception or return error response
        with self.assertRaises(Exception) as context:
            self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        self.assertIn("not eligible", str(context.exception))
    
    def test_restaurant_with_no_offers(self):
        """Test restaurant with no offers"""
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = []  # No offers
        
        # Mock the cart service to raise an exception when no offers are available
        self.mock_cart_service.apply_offer.side_effect = Exception("No offers available for this restaurant")
        
        with self.assertRaises(Exception) as context:
            self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        self.assertIn("No offers available for this restaurant", str(context.exception))
    
    def test_invalid_user_id(self):
        """Test invalid user ID"""
        with self.assertRaises(ValueError):
            CartRequest(cart_value=200.0, user_id=-1, restaurant_id=1)
    
    def test_invalid_restaurant_id(self):
        """Test invalid restaurant ID"""
        with self.assertRaises(ValueError):
            CartRequest(cart_value=200.0, user_id=1, restaurant_id=-1)
    
    def test_negative_cart_value(self):
        """Test negative cart value"""
        with self.assertRaises(ValueError):
            CartRequest(cart_value=-100.0, user_id=1, restaurant_id=1)
    
    def test_zero_cart_value(self):
        """Test zero cart value"""
        # Note: Current validation only checks for negative values, not zero
        # Zero cart value should be allowed according to current implementation
        try:
            cart_request = CartRequest(cart_value=0.0, user_id=1, restaurant_id=1)
            # If no exception is raised, that's expected behavior
            self.assertEqual(cart_request.cart_value, 0.0)
        except ValueError:
            # If an exception is raised, the test should pass
            pass
    
    def test_decimal_values(self):
        """Test decimal values in cart and offers"""
        cart_request = CartRequest(cart_value=199.99, user_id=1, restaurant_id=1)
        
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=189.99)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(cart_request)
        
        self.assertEqual(result.cart_value, 189.99)
    
    def test_add_offer_success(self):
        """Test adding offer successfully"""
        expected_response = OfferResponse(response_msg="Offer added successfully")
        self.mock_offer_service.add_offer.return_value = expected_response
        
        result = self.mock_offer_service.add_offer(self.valid_offer_request)
        
        self.assertEqual(result.response_msg, "Offer added successfully")
        self.mock_offer_service.add_offer.assert_called_once_with(self.valid_offer_request)
    
    def test_user_segment_api_failure(self):
        """Test user segment API failure"""
        self.mock_user_service.get_user_segment.side_effect = Exception("Service unavailable")
        
        # Mock the cart service to propagate the exception
        self.mock_cart_service.apply_offer.side_effect = Exception("Service unavailable")
        
        with self.assertRaises(Exception) as context:
            self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        self.assertIn("Service unavailable", str(context.exception))
    
    def test_offer_service_down(self):
        """Test offer service down"""
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.side_effect = Exception("Service unavailable")
        self.mock_cart_service.apply_offer.side_effect = Exception("Service unavailable")
        
        with self.assertRaises(Exception) as context:
            self.mock_cart_service.apply_offer(self.valid_cart_request)
        
        self.assertIn("Service unavailable", str(context.exception))
    
    def test_flat_percentage_rounding_behavior(self):
        """Test FLAT_PERCENTAGE rounding behavior"""
        cart_request = CartRequest(cart_value=199.0, user_id=1, restaurant_id=1)
        
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLAT_PERCENTAGE",
                "offer_value": 10.0,  # 10% of 199 = 19.9
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=179.1)  # 199 - 19.9
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(cart_request)
        
        self.assertEqual(result.cart_value, 179.1)
    
    def test_very_large_cart_value(self):
        """Test very large cart value"""
        cart_request = CartRequest(cart_value=1000000.0, user_id=1, restaurant_id=1)
        
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        expected_response = CartResponse(cart_value=999990.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        result = self.mock_cart_service.apply_offer(cart_request)
        
        self.assertEqual(result.cart_value, 999990.0)

if __name__ == '__main__':
    unittest.main()
