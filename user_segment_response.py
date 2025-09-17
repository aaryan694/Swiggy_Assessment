from dataclasses import dataclass

@dataclass
class UserSegmentResponse:
    """DTO for user segment response"""
    segment: str
    
    def __post_init__(self):
        """Validate the response data"""
        valid_segments = {"p1", "p2", "p3"}
        if self.segment not in valid_segments:
            raise ValueError(f"Invalid user segment: {self.segment}")
    
    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "segment": self.segment
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'UserSegmentResponse':
        """Create from dictionary"""
        return cls(
            segment=data.get("segment", "")
        )
