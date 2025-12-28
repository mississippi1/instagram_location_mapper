"""Location domain entity."""
from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class Coordinates:
    """Geographic coordinates."""
    latitude: float
    longitude: float
    
    def to_dict(self) -> Dict[str, float]:
        """Convert to dictionary."""
        return {
            'latitude': self.latitude,
            'longitude': self.longitude
        }


@dataclass
class Location:
    """Location entity representing a geographic location."""
    name: str
    address: Optional[str] = None
    coordinates: Optional[Coordinates] = None
    source: str = "unknown"  # instagram_tag, regex, nlp
    raw_data: Optional[Dict[str, Any]] = None
    
    def is_verified(self) -> bool:
        """Check if location has verified coordinates."""
        return self.coordinates is not None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            'name': self.name,
            'address': self.address,
            'coordinates': self.coordinates.to_dict() if self.coordinates else None,
            'source': self.source,
            'is_verified': self.is_verified()
        }
    
    def __eq__(self, other: object) -> bool:
        """Check equality based on coordinates or name."""
        if not isinstance(other, Location):
            return False
        
        # If both have coordinates, compare them
        if self.coordinates and other.coordinates:
            return (abs(self.coordinates.latitude - other.coordinates.latitude) < 0.0001 and
                    abs(self.coordinates.longitude - other.coordinates.longitude) < 0.0001)
        
        # Otherwise compare names
        return self.name.lower() == other.name.lower()
    
    def __hash__(self) -> int:
        """Hash based on coordinates or name."""
        if self.coordinates:
            return hash((round(self.coordinates.latitude, 4), 
                        round(self.coordinates.longitude, 4)))
        return hash(self.name.lower())
