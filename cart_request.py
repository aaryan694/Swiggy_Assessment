from dataclasses import dataclass
from typing import Optional

@dataclass
class CartRequest:
    """DTO for cart offer request"""
    cart_value: float
    user_id: int
    restaurant_id: int
    
    def __post_init__(self):
        """Validate the request data"""
        if self.cart_value < 0:
            raise ValueError("Cart value cannot be negative")
        if self.user_id <= 0:
            raise ValueError("User ID must be positive")
        if self.restaurant_id <= 0:
            raise ValueError("Restaurant ID must be positive")
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "cart_value": self.cart_value,
            "user_id": self.user_id,
            "restaurant_id": self.restaurant_id
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'CartRequest':
        """Create from dictionary"""
        return cls(
            cart_value=data.get("cart_value", 0),
            user_id=data.get("user_id", 0),
            restaurant_id=data.get("restaurant_id", 0)
        )
