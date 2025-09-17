from dataclasses import dataclass
from typing import List
from enum import Enum

class OfferType(Enum):
    """Offer type enumeration"""
    FLATX = "FLATX"
    FLAT_PERCENTAGE = "FLAT_PERCENTAGE"

@dataclass
class OfferRequest:
    """DTO for offer management request"""
    restaurant_id: int
    offer_type: OfferType
    offer_value: float
    customer_segments: List[str]
    
    def __post_init__(self):
        """Validate the request data"""
        if self.restaurant_id <= 0:
            raise ValueError("Restaurant ID must be positive")
        if self.offer_type not in OfferType:
            raise ValueError("Invalid offer type")
        if self.offer_value <= 0:
            raise ValueError("Offer value must be positive")
        if not self.customer_segments:
            raise ValueError("Customer segments cannot be empty")
        
        # Validate customer segments
        valid_segments = {"p1", "p2", "p3"}
        for segment in self.customer_segments:
            if segment not in valid_segments:
                raise ValueError(f"Invalid customer segment: {segment}")
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "restaurant_id": self.restaurant_id,
            "offer_type": self.offer_type.value,
            "offer_value": self.offer_value,
            "customer_segments": self.customer_segments
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'OfferRequest':
        """Create from dictionary"""
        offer_type = OfferType(data.get("offer_type", "FLATX"))
        return cls(
            restaurant_id=data.get("restaurant_id", 0),
            offer_type=offer_type,
            offer_value=data.get("offer_value", 0),
            customer_segments=data.get("customer_segments", [])
        )
