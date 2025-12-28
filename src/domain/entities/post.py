"""Post domain entity."""
from dataclasses import dataclass, field
from typing import Optional, List
from datetime import datetime

from .location import Location


@dataclass
class InstagramPost:
    """Instagram post entity."""
    shortcode: str
    url: str
    caption: Optional[str] = None
    owner_username: Optional[str] = None
    date: Optional[datetime] = None
    tagged_location: Optional[Location] = None
    extracted_locations: List[Location] = field(default_factory=list)
    
    def add_location(self, location: Location) -> None:
        """Add a location to the post if not already present."""
        if location not in self.extracted_locations:
            self.extracted_locations.append(location)
    
    def get_all_locations(self) -> List[Location]:
        """Get all locations (tagged + extracted)."""
        locations = []
        if self.tagged_location:
            locations.append(self.tagged_location)
        locations.extend(self.extracted_locations)
        return locations
    
    def has_locations(self) -> bool:
        """Check if post has any locations."""
        return bool(self.tagged_location or self.extracted_locations)
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            'shortcode': self.shortcode,
            'url': self.url,
            'caption': self.caption,
            'owner': self.owner_username,
            'date': self.date.isoformat() if self.date else None,
            'tagged_location': self.tagged_location.to_dict() if self.tagged_location else None,
            'extracted_locations': [loc.to_dict() for loc in self.extracted_locations],
            'total_locations': len(self.get_all_locations())
        }
