#!/usr/bin/env python3
"""
Simple test script to verify security fixes are working
"""

import sys
sys.path.append('/Users/aaryan/CascadeProjects')

from cart_request import CartRequest
from offer_request import OfferRequest, OfferType

def test_sql_injection():
    """Test SQL injection attempts"""
    print("Testing SQL injection...")
    
    malicious_restaurant_ids = [
        "1 OR 1=1",
        "1; DROP TABLE restaurants;--",
        "1' OR '1'='1",
        "1 UNION SELECT * FROM restaurants",
        "1; WAITFOR DELAY '0:0:5'--"
    ]
    
    for restaurant_id in malicious_restaurant_ids:
        try:
            CartRequest(user_id=1, restaurant_id=restaurant_id, cart_value=100.0)
            print(f"❌ SQL injection test FAILED: {restaurant_id} was accepted")
            return False
        except (ValueError, TypeError) as e:
            print(f"✅ SQL injection test PASSED: {restaurant_id} raised {type(e).__name__}")
        except Exception as e:
            print(f"❌ SQL injection test FAILED: {restaurant_id} raised unexpected {type(e).__name__}: {e}")
            return False
    
    return True

def test_xss():
    """Test XSS attempts"""
    print("\nTesting XSS...")
    
    malicious_cart_values = [
        "<script>alert('XSS')</script>",
        "javascript:alert('XSS')",
        "<img src='x' onerror='alert(1)'>",
        "<svg onload='alert(1)'>",
        "'\"><script>alert(1)</script>",
        "<iframe src='javascript:alert(1)'>",
        "data:text/html,<script>alert(1)</script>"
    ]
    
    for cart_value in malicious_cart_values:
        try:
            CartRequest(user_id=1, restaurant_id=1, cart_value=cart_value)
            print(f"❌ XSS test FAILED: {cart_value} was accepted")
            return False
        except (ValueError, TypeError) as e:
            print(f"✅ XSS test PASSED: {cart_value} raised {type(e).__name__}")
        except Exception as e:
            print(f"❌ XSS test FAILED: {cart_value} raised unexpected {type(e).__name__}: {e}")
            return False
    
    return True

def test_parameter_tampering():
    """Test parameter tampering"""
    print("\nTesting parameter tampering...")
    
    # Test user_id tampering
    tampered_user_ids = [-1, 0, "abc", None]
    for user_id in tampered_user_ids:
        try:
            CartRequest(user_id=user_id, restaurant_id=1, cart_value=100.0)
            print(f"❌ User ID tampering test FAILED: {user_id} was accepted")
            return False
        except (ValueError, TypeError) as e:
            print(f"✅ User ID tampering test PASSED: {user_id} raised {type(e).__name__}")
        except Exception as e:
            print(f"❌ User ID tampering test FAILED: {user_id} raised unexpected {type(e).__name__}: {e}")
            return False
    
    # Test cart_value tampering
    tampered_cart_values = [-100.0, "abc", None]
    for cart_value in tampered_cart_values:
        try:
            CartRequest(user_id=1, restaurant_id=1, cart_value=cart_value)
            print(f"❌ Cart value tampering test FAILED: {cart_value} was accepted")
            return False
        except (ValueError, TypeError) as e:
            print(f"✅ Cart value tampering test PASSED: {cart_value} raised {type(e).__name__}")
        except Exception as e:
            print(f"❌ Cart value tampering test FAILED: {cart_value} raised unexpected {type(e).__name__}: {e}")
            return False
    
    return True

def test_valid_inputs():
    """Test that valid inputs still work"""
    print("\nTesting valid inputs...")
    
    try:
        # Test valid CartRequest
        cart = CartRequest(user_id=1, restaurant_id=1, cart_value=100.0)
        print(f"✅ Valid CartRequest PASSED: {cart}")
        
        # Test valid OfferRequest
        offer = OfferRequest(
            restaurant_id=1,
            offer_type=OfferType.PERCENTAGE,
            offer_value=10.0,
            customer_segments=["REGULAR"]
        )
        print(f"✅ Valid OfferRequest PASSED: {offer}")
        
        return True
    except Exception as e:
        print(f"❌ Valid inputs test FAILED: {type(e).__name__}: {e}")
        return False

def main():
    """Run all security tests"""
    print("Running security fix verification tests...\n")
    
    tests = [
        test_sql_injection,
        test_xss,
        test_parameter_tampering,
        test_valid_inputs
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n{'='*50}")
    print(f"Security Fix Verification Results:")
    print(f"Passed: {passed}/{total}")
    print(f"Status: {'✅ ALL TESTS PASSED' if passed == total else '❌ SOME TESTS FAILED'}")
    print(f"{'='*50}")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
