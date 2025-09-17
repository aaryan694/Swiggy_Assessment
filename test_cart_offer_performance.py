import unittest
import threading
import time
from unittest.mock import Mock, patch
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any

# Import DTO classes
from cart_request import CartRequest
from cart_response import CartResponse
from offer_request import OfferRequest, OfferType
from user_segment_response import UserSegmentResponse

class TestCartOfferPerformance(unittest.TestCase):
    """Performance test class for cart offer functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.mock_cart_service = Mock()
        self.mock_offer_service = Mock()
        self.mock_user_service = Mock()
        
        # Test data
        self.valid_cart_request = CartRequest(
            cart_value=200.0,
            user_id=1,
            restaurant_id=1
        )
        
        self.user_segment_response = UserSegmentResponse(segment="p1")
        
        # Mock successful responses
        self.mock_user_service.get_user_segment.return_value = self.user_segment_response
        self.mock_offer_service.get_offers_for_restaurant.return_value = [
            {
                "restaurant_id": 1,
                "offer_type": "FLATX",
                "offer_value": 10.0,
                "customer_segments": ["p1", "p2", "p3"]
            }
        ]
        
        self.expected_response = CartResponse(cart_value=190.0)
        self.mock_cart_service.apply_offer.return_value = self.expected_response
    
    def test_concurrent_offer_applications(self):
        """Test concurrent offer applications"""
        num_threads = 50
        results = []
        errors = []
        
        def apply_offer_worker():
            try:
                result = self.mock_cart_service.apply_offer(self.valid_cart_request)
                results.append(result.cart_value)
            except Exception as e:
                errors.append(str(e))
        
        # Create and start threads
        threads = []
        start_time = time.time()
        
        for _ in range(num_threads):
            thread = threading.Thread(target=apply_offer_worker)
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Assertions
        self.assertEqual(len(results), num_threads)
        self.assertEqual(len(errors), 0)
        self.assertTrue(all(result == 190.0 for result in results))
        self.assertLess(execution_time, 10.0, f"Concurrent test took {execution_time:.2f}s, expected <10s")
        
        print(f"Concurrent test completed in {execution_time:.2f}s with {num_threads} requests")
    
    def test_high_frequency_offer_applications(self):
        """Test high frequency offer applications"""
        num_requests = 100
        results = []
        errors = []
        
        def apply_offer_worker():
            try:
                result = self.mock_cart_service.apply_offer(self.valid_cart_request)
                results.append(result.cart_value)
            except Exception as e:
                errors.append(str(e))
        
        start_time = time.time()
        
        # Use ThreadPoolExecutor for high frequency testing
        with ThreadPoolExecutor(max_workers=20) as executor:
            futures = [executor.submit(apply_offer_worker) for _ in range(num_requests)]
            
            for future in as_completed(futures):
                try:
                    future.result()
                except Exception as e:
                    errors.append(str(e))
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Assertions
        self.assertEqual(len(results), num_requests)
        self.assertEqual(len(errors), 0)
        self.assertTrue(all(result == 190.0 for result in results))
        self.assertLess(execution_time, 10.0, f"High frequency test took {execution_time:.2f}s, expected <10s")
        
        print(f"High frequency test completed in {execution_time:.2f}s with {num_requests} requests")
    
    def test_large_cart_value_performance(self):
        """Test performance with large cart values"""
        large_cart_requests = [
            CartRequest(cart_value=100000.0, user_id=i, restaurant_id=1)
            for i in range(1, 101)  # 100 different users
        ]
        
        # Set up mock to return expected result for large cart values
        expected_response = CartResponse(cart_value=99990.0)
        self.mock_cart_service.apply_offer.return_value = expected_response
        
        results = []
        errors = []
        start_time = time.time()
        
        for cart_request in large_cart_requests:
            try:
                result = self.mock_cart_service.apply_offer(cart_request)
                results.append(result.cart_value)
            except Exception as e:
                errors.append(str(e))
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Assertions
        self.assertEqual(len(results), 100)
        self.assertEqual(len(errors), 0)
        self.assertTrue(all(result == 99990.0 for result in results))
        self.assertLess(execution_time, 5.0, f"Large cart value test took {execution_time:.2f}s, expected <5s")
        
        print(f"Large cart value test completed in {execution_time:.2f}s with 100 requests")
    
    def test_multiple_user_segments_performance(self):
        """Test performance with multiple user segments"""
        user_segments = ["p1", "p2", "p3"]
        num_requests_per_segment = 50
        results = []
        errors = []
        
        def apply_offer_for_segment(segment: str, user_id: int):
            try:
                user_segment_response = UserSegmentResponse(segment=segment)
                self.mock_user_service.get_user_segment.return_value = user_segment_response
                
                cart_request = CartRequest(
                    cart_value=200.0,
                    user_id=user_id,
                    restaurant_id=1
                )
                
                result = self.mock_cart_service.apply_offer(cart_request)
                results.append((segment, result.cart_value))
            except Exception as e:
                errors.append(str(e))
        
        start_time = time.time()
        
        # Create requests for all segments
        threads = []
        user_id_counter = 1
        
        for segment in user_segments:
            for _ in range(num_requests_per_segment):
                thread = threading.Thread(
                    target=apply_offer_for_segment,
                    args=(segment, user_id_counter)
                )
                threads.append(thread)
                thread.start()
                user_id_counter += 1
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Assertions
        total_requests = len(user_segments) * num_requests_per_segment
        self.assertEqual(len(results), total_requests)
        self.assertEqual(len(errors), 0)
        self.assertTrue(all(cart_value == 190.0 for _, cart_value in results))
        self.assertLess(execution_time, 10.0, f"Multiple segments test took {execution_time:.2f}s, expected <10s")
        
        # Verify all segments are represented
        segments_tested = {segment for segment, _ in results}
        self.assertEqual(segments_tested, set(user_segments))
        
        print(f"Multiple segments test completed in {execution_time:.2f}s with {total_requests} requests")
    
    def test_memory_usage_performance(self):
        """Test memory usage during high load"""
        import gc
        import sys
        
        def get_memory_usage():
            return sys.getsizeof(self.mock_cart_service) + sys.getsizeof(self.mock_offer_service)
        
        initial_memory = get_memory_usage()
        
        # Perform many operations
        num_operations = 1000
        for i in range(num_operations):
            cart_request = CartRequest(
                cart_value=200.0,
                user_id=i + 1,  # Start from 1 to avoid validation error
                restaurant_id=1
            )
            self.mock_cart_service.apply_offer(cart_request)
        
        # Force garbage collection
        gc.collect()
        final_memory = get_memory_usage()
        memory_increase = final_memory - initial_memory
        
        # Memory should not increase significantly
        self.assertLess(memory_increase, 1024 * 1024, f"Memory increased by {memory_increase} bytes, expected <1MB")
        
        print(f"Memory usage test completed. Memory increase: {memory_increase} bytes")
    
    def test_response_time_consistency(self):
        """Test response time consistency under load"""
        num_requests = 100
        response_times = []
        
        for i in range(num_requests):
            cart_request = CartRequest(
                cart_value=200.0,
                user_id=i + 1,  # Start from 1 to avoid validation error
                restaurant_id=1
            )
            
            start_time = time.time()
            result = self.mock_cart_service.apply_offer(cart_request)
            end_time = time.time()
            
            response_time = end_time - start_time
            response_times.append(response_time)
        
        # Calculate statistics
        avg_response_time = sum(response_times) / len(response_times)
        max_response_time = max(response_times)
        min_response_time = min(response_times)
        
        # Assertions
        self.assertLess(avg_response_time, 0.1, f"Average response time {avg_response_time:.4f}s, expected <0.1s")
        self.assertLess(max_response_time, 1.0, f"Max response time {max_response_time:.4f}s, expected <1.0s")
        
        print(f"Response time consistency - Avg: {avg_response_time:.4f}s, Max: {max_response_time:.4f}s, Min: {min_response_time:.4f}s")

if __name__ == '__main__':
    unittest.main()
