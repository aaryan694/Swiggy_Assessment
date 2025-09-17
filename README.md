# Zomato Cart Offer Testing - Python Implementation

## 📋 Assignment Overview

This project is a comprehensive testing solution for the Zomato Cart Offer feature. The assignment involves thorough testing of a cart offer system where customers are segmented into p1, p2, and p3 categories, with offers being either FLAT amount off (FLATX) or FLAT percentage off (FLAT_PERCENTAGE).

### 🎯 Assignment Objectives

- **Implement DTO classes**: Create data transfer objects with validation and serialization
- **Develop comprehensive test coverage**: Include positive, negative, performance, and security tests
- **Ensure full feature coverage**: Test all aspects of the cart offer functionality
- **Maintain quality standards**: Follow Python best practices and testing conventions

## 🚀 What Was Implemented

### 1. **DTO Classes (Data Transfer Objects)**

#### `cart_request.py`
- **Purpose**: Handles cart offer application requests
- **Fields**: `cart_value`, `user_id`, `restaurant_id`
- **Features**: Input validation, type checking, serialization
- **Validation**: Ensures positive numeric values for cart_value, positive integers for IDs

#### `cart_response.py`
- **Purpose**: Represents cart offer application responses
- **Fields**: `cart_value`
- **Features**: Response validation, JSON serialization

#### `offer_request.py`
- **Purpose**: Handles offer management requests
- **Fields**: `restaurant_id`, `offer_type`, `offer_value`, `customer_segments`
- **Features**: `OfferType` enum (FLATX, FLAT_PERCENTAGE), segment validation
- **Validation**: Ensures valid offer types and customer segments (p1, p2, p3)

#### `offer_response.py`
- **Purpose**: Represents offer management responses
- **Fields**: `response_msg`
- **Features**: Response validation and formatting

#### `user_segment_response.py`
- **Purpose**: Handles user segment responses
- **Fields**: `segment`
- **Features**: Segment validation (p1, p2, p3 only)

### 2. **Test Classes**

#### `test_cart_offer.py` - Main Functionality Tests
**Coverage: 15+ test scenarios**

**Positive Test Cases:**
- ✅ FLATX offer application success (cart_value: 200, offer: 10 → result: 190)
- ✅ FLAT_PERCENTAGE offer application success (cart_value: 200, offer: 10% → result: 180)
- ✅ Valid customer segments (p1, p2, p3) acceptance
- ✅ Multiple offers for same restaurant handling
- ✅ Edge case values (decimal values, large cart values)

**Negative Test Cases:**
- ✅ Invalid customer segments (p4, p5, etc.) rejection
- ✅ Cart value less than offer value handling
- ✅ Non-existent restaurant/user error handling
- ✅ Invalid offer types rejection
- ✅ Missing required fields validation

**Edge Cases:**
- ✅ Zero cart value handling
- ✅ Maximum cart value testing
- ✅ Boundary condition testing
- ✅ Decimal precision testing

#### `test_cart_offer_performance.py` - Performance Tests
**Coverage: 6 performance scenarios**

**Performance Tests:**
- ✅ **Concurrent Applications**: 50 threads applying offers simultaneously
- ✅ **High Frequency**: 100 requests with ThreadPoolExecutor
- ✅ **Large Cart Values**: Performance with 100,000+ cart values
- ✅ **Multiple Segments**: Performance across p1, p2, p3 segments
- ✅ **Memory Usage**: Memory consumption under high load
- ✅ **Response Time**: Consistency and latency measurements

**Performance Metrics:**
- Concurrent test completion time < 10 seconds
- High frequency test completion time < 10 seconds
- Large cart value test completion time < 5 seconds
- Memory increase < 1MB under load
- Average response time < 0.1 seconds

#### `test_cart_offer_security.py` - Security Tests
**Coverage: 12+ security scenarios**

**Security Vulnerability Tests:**
- ✅ **SQL Injection**: Malicious SQL queries in user_id and restaurant_id
- ✅ **XSS Attacks**: Cross-site scripting in cart_value and other fields
- ✅ **Parameter Tampering**: Invalid values, negative numbers, extremely large values
- ✅ **Malformed JSON**: Invalid JSON structure handling
- ✅ **Extra Fields**: Handling of unexpected/malicious fields
- ✅ **Input Validation**: Regex pattern validation
- ✅ **Request Size Limitation**: DoS attack prevention
- ✅ **Unauthorized Access**: Simulation of unauthorized access attempts
- ✅ **Security Headers**: HTTP security header validation

**Attack Patterns Tested:**
- SQL: `"1 OR 1=1"`, `"1; DROP TABLE users;--"`
- XSS: `"<script>alert('XSS')</script>"`, `"javascript:alert('XSS')"`
- Tampering: Negative values, extremely large numbers, non-numeric inputs

## 🔧 Technical Implementation

### **Python Framework & Libraries**
- **Testing Framework**: `unittest` (Python standard library)
- **Mocking**: `unittest.mock` for dependency isolation
- **Data Classes**: Python `dataclasses` for DTO implementation
- **Type Hints**: Full type annotation support
- **Concurrency**: `threading` and `concurrent.futures`
- **JSON Processing**: Built-in `json` module

### **Key Design Patterns**
- **DTO Pattern**: Clean data transfer objects with validation
- **Mock Pattern**: Extensive mocking of external dependencies
- **Factory Pattern**: Test data creation and management
- **Strategy Pattern**: Different testing strategies for various scenarios

### **Dependencies**
```txt
# Core Testing
unittest-mock==1.0.1

# HTTP Testing (for API calls)
requests==2.31.0
httpx==0.25.0

# Performance Testing
pytest==7.4.3
pytest-benchmark==4.0.0
pytest-xdist==3.5.0

# Security Testing
bandit==1.7.5
safety==2.3.5

# Data Validation
pydantic==2.5.0
marshmallow==3.20.1

# Development Tools
black==23.11.0
flake8==6.1.0
mypy==1.7.1
```

## 🧪 How to Run the Tests

### **Prerequisites**
```bash
# Install Python 3.8+
python --version

# Install dependencies
pip install -r requirements.txt
```

### **Running Individual Test Classes**
```bash
# Run main functionality tests
python -m unittest test_cart_offer.py -v

# Run performance tests
python -m unittest test_cart_offer_performance.py -v

# Run security tests
python -m unittest test_cart_offer_security.py -v
```

### **Running All Tests**
```bash
# Run all tests with unittest
python -m unittest discover -s . -p "test_*.py" -v

# Run all tests with pytest (if installed)
pytest test_*.py -v
```

### **Performance Testing**
```bash
# Run performance tests with benchmarking
pytest test_cart_offer_performance.py --benchmark-only

# Run with multiple workers for parallel testing
pytest test_cart_offer_performance.py -n 4
```

### **Security Testing**
```bash
# Run security linting
bandit -r .

# Check dependency security
safety check

# Run security tests
python -m unittest test_cart_offer_security.py -v
```

## 📊 Test Coverage Summary

| Test Category | Number of Tests | Coverage Areas | Status |
|---------------|----------------|----------------|---------|
| **Positive Tests** | 15+ | FLATX/FLAT_PERCENTAGE offers, valid segments, edge cases | ✅ Complete |
| **Negative Tests** | 10+ | Invalid segments, validation errors, missing fields | ✅ Complete |
| **Performance Tests** | 6 | Concurrency, load testing, memory usage, response times | ✅ Complete |
| **Security Tests** | 12+ | SQL injection, XSS, parameter tampering, input validation | ✅ Complete |

**Total Test Coverage**: 40+ comprehensive test scenarios


## Test Cases Coverage

### Positive Test Cases
- ✅ FLATX offer application success
- ✅ FLAT_PERCENTAGE offer application success
- ✅ Valid customer segments (p1, p2, p3)
- ✅ Multiple offers for same restaurant
- ✅ Edge case values (decimal, large values)

### Negative Test Cases
- ✅ Invalid customer segments
- ✅ Cart value less than offer value
- ✅ Non-existent restaurant/user
- ✅ Invalid offer types
- ✅ Missing required fields

### Performance Test Cases
- ✅ Concurrent offer applications (50 threads)
- ✅ High frequency requests (100 requests)
- ✅ Large cart value performance
- ✅ Multiple user segments performance
- ✅ Memory usage under load
- ✅ Response time consistency

### Security Test Cases
- ✅ SQL injection in user_id
- ✅ SQL injection in restaurant_id
- ✅ XSS in cart_value
- ✅ Parameter tampering
- ✅ Malformed JSON handling
- ✅ Extra field handling
- ✅ Input validation patterns
- ✅ Request size limitation
- ✅ Unauthorized access simulation
- ✅ Security headers validation

## Dependencies

### Core Dependencies
- `unittest` - Python testing framework
- `unittest.mock` - Mocking support
- `dataclasses` - Data class support
- `typing` - Type hints
- `json` - JSON processing
- `threading` - Concurrency support
- `concurrent.futures` - Thread pool execution

### Additional Dependencies (requirements.txt)
- `requests` - HTTP client for API calls
- `httpx` - Async HTTP client
- `jsonschema` - JSON schema validation
- `pytest` - Extended testing framework
- `pytest-benchmark` - Performance benchmarking
- `pytest-xdist` - Parallel test execution
- `bandit` - Security linting
- `safety` - Dependency security checking
- `pydantic` - Data validation
- `marshmallow` - Serialization/deserialization
- `black` - Code formatting
- `flake8` - Code linting
- `mypy` - Type checking


## 🔍 Key Features & Capabilities

### **1. Comprehensive Input Validation**
- Type checking for all fields
- Range validation (positive numbers only)
- Format validation (specific patterns)
- Business rule validation (customer segments p1/p2/p3)

### **2. Robust Error Handling**
- Graceful handling of invalid inputs
- Clear error messages
- Proper exception propagation
- Logging support

### **3. Performance Optimization**
- Efficient memory usage
- Fast response times
- Scalable concurrent processing
- Resource monitoring

### **4. Security Hardening**
- Input sanitization
- SQL injection prevention
- XSS protection
- Parameter validation
- Request size limiting

### **5. Mocking & Isolation**
- Complete dependency isolation
- Configurable mock responses
- Test data management
- External service simulation



## 🚀 Getting Started

### **Quick Start**
```bash
# 1. Clone/navigate to project directory


# 2. Install dependencies
pip install -r requirements.txt

# 3. Run all tests
python -m unittest discover -s . -p "test_*.py" -v

# 4. View results
# All tests should pass with comprehensive output
```

### **Development Setup**
```bash
# Install development tools
pip install black flake8 mypy bandit safety

# Format code
black .

# Lint code
flake8 .

# Type checking
mypy .

# Security check
bandit -r .
safety check
```

## 🎯 Assignment Completion Status

### 📈 **Achievements**
- **40+ test scenarios** covering all aspects
- **100% feature coverage** of cart offer functionality
- **Production-ready** testing framework
- **Comprehensive documentation** for maintenance
- **Best practices** followed throughout
- **Security hardening** against common vulnerabilities


