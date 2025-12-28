"""Location extraction service."""
from typing import List

from ...domain.entities import InstagramPost, Location
from ...domain.repositories import ILocationExtractor, IGeocoder


class LocationExtractionService:
    """Service for extracting and verifying locations."""
    
    def __init__(self, extractor: ILocationExtractor, geocoder: IGeocoder):
        """
        Initialize location extraction service.
        
        Args:
            extractor: Location extractor (regex, NLP, or composite)
            geocoder: Geocoding service
        """
        self.extractor = extractor
        self.geocoder = geocoder
    
    def extract_and_verify_locations(self, text: str, source: str = "extracted") -> List[Location]:
        """
        Extract location strings from text and verify them with geocoding.
        
        Args:
            text: Text to extract locations from
            source: Source identifier (e.g., "regex", "nlp")
            
        Returns:
            List of verified Location entities
        """
        if not text:
            return []
        
        # Extract location strings
        location_strings = self.extractor.extract_from_text(text)
        
        # Verify and convert to Location entities
        verified_locations = []
        for loc_string in location_strings:
            location = self.geocoder.geocode(loc_string)
            if location:
                location.source = source
                verified_locations.append(location)
        
        return verified_locations
    
    def enrich_post_with_locations(self, post: InstagramPost) -> InstagramPost:
        """
        Extract locations from post caption and add to post.
        
        Args:
            post: Instagram post to enrich
            
        Returns:
            Post with extracted locations
        """
        if post.caption:
            locations = self.extract_and_verify_locations(post.caption)
            for location in locations:
                post.add_location(location)
        
        # Also verify tagged location if present
        if post.tagged_location and not post.tagged_location.is_verified():
            verified = self.geocoder.geocode(post.tagged_location.name)
            if verified:
                post.tagged_location = verified
                post.tagged_location.source = "instagram_tag"
        
        return post
