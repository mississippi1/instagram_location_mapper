"""Configuration settings for the application."""
from dataclasses import dataclass
from typing import Optional
import os


@dataclass
class AppConfig:
    """Application configuration."""
    
    # Instagram settings
    instagram_username: Optional[str] = None
    instagram_password: Optional[str] = None
    
    # Google Maps settings
    google_maps_api_key: Optional[str] = None
    
    # Geocoding settings
    geocoding_timeout: int = 10
    geocoding_user_agent: str = "instagram_location_mapper"
    
    # NLP settings
    spacy_model: str = "en_core_web_sm"
    
    # Output settings
    default_map_filename: str = "instagram_map.html"
    
    @classmethod
    def from_env(cls) -> "AppConfig":
        """
        Load configuration from environment variables.
        
        Returns:
            AppConfig instance
        """
        return cls(
            instagram_username=os.getenv("INSTAGRAM_USERNAME"),
            instagram_password=os.getenv("INSTAGRAM_PASSWORD"),
            google_maps_api_key=os.getenv("GOOGLE_MAPS_API_KEY"),
            geocoding_timeout=int(os.getenv("GEOCODING_TIMEOUT", "10")),
            spacy_model=os.getenv("SPACY_MODEL", "en_core_web_sm"),
            default_map_filename=os.getenv("DEFAULT_MAP_FILENAME", "instagram_map.html")
        )
