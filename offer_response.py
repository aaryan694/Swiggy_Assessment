from dataclasses import dataclass

@dataclass
class OfferResponse:
    """DTO for offer management response"""
    response_msg: str
    
    def __post_init__(self):
        """Validate the response data"""
        if not self.response_msg:
            raise ValueError("Response message cannot be empty")
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "response_msg": self.response_msg
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'OfferResponse':
        """Create from dictionary"""
        return cls(
            response_msg=data.get("response_msg", "")
        )
