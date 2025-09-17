from dataclasses import dataclass

@dataclass
class CartResponse:
    """DTO for cart offer response"""
    cart_value: float
    
    def __post_init__(self):
        """Validate the response data"""
        if self.cart_value < 0:
            raise ValueError("Cart value cannot be negative")
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "cart_value": self.cart_value
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'CartResponse':
        """Create from dictionary"""
        return cls(
            cart_value=data.get("cart_value", 0)
        )
