"""Geocoding service implementation."""
from typing import Optional
from geopy.geocoders import Nominatim

from ...domain.entities import Location, Coordinates
from ...domain.repositories import IGeocoder


class GeocodingService(IGeocoder):
    """Geocoding service using Nominatim (OpenStreetMap)."""
    
    def __init__(self, user_agent: str = "instagram_location_mapper"):
        """
        Initialize geocoding service.
        
        Args:
            user_agent: User agent for Nominatim
        """
        self.geocoder = Nominatim(user_agent=user_agent)
    
    def geocode(self, location_string: str) -> Optional[Location]:
        """
        Convert location string to Location with coordinates.
        
        Args:
            location_string: Location name or address
            
        Returns:
            Location entity with coordinates, or None if not found
        """
        try:
            result = self.geocoder.geocode(location_string, timeout=10)
            
            if result:
                return Location(
                    name=location_string,
                    address=result.address,
                    coordinates=Coordinates(
                        latitude=result.latitude,
                        longitude=result.longitude
                    ),
                    raw_data=result.raw
                )
            
            return None
            
        except Exception as e:
            print(f"⚠ Geocoding error for '{location_string}': {e}")
            return None
