"""Repository interfaces (abstractions)."""
from abc import ABC, abstractmethod
from typing import List, Optional

from ..entities import InstagramPost, Location


class IInstagramRepository(ABC):
    """Interface for Instagram data access."""
    
    @abstractmethod
    def login(self, username: str, password: str) -> bool:
        """Login to Instagram."""
        pass
    
    @abstractmethod
    def get_post_by_shortcode(self, shortcode: str) -> InstagramPost:
        """Get a post by its shortcode."""
        pass
    
    @abstractmethod
    def get_saved_posts(self, username: str) -> List[InstagramPost]:
        """Get all saved posts for a user."""
        pass


class ILocationExtractor(ABC):
    """Interface for location extraction."""
    
    @abstractmethod
    def extract_from_text(self, text: str) -> List[str]:
        """Extract location strings from text."""
        pass


class IGeocoder(ABC):
    """Interface for geocoding service."""
    
    @abstractmethod
    def geocode(self, location_string: str) -> Optional[Location]:
        """Convert location string to Location with coordinates."""
        pass


class IMapGenerator(ABC):
    """Interface for map generation."""
    
    @abstractmethod
    def generate_map(self, posts: List[InstagramPost], output_file: str) -> str:
        """Generate a map from posts with locations."""
        pass
