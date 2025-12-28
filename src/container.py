"""Dependency injection container."""
from typing import Optional

from .infrastructure.instagram import InstagramClient
from .infrastructure.geocoding import GeocodingService
from .infrastructure.nlp import (
    RegexLocationExtractor,
    NLPLocationExtractor,
    CompositeLocationExtractor
)
from .infrastructure.maps import GoogleMapsGenerator

from .application.services import LocationExtractionService
from .application.use_cases import (
    ExtractFromPostUseCase,
    ExtractFromCollectionUseCase,
    GenerateMapUseCase
)

from .presentation.cli import InstagramLocationCLI


class DependencyContainer:
    """Container for dependency injection."""
    
    def __init__(self, google_maps_api_key: Optional[str] = None):
        """
        Initialize container.
        
        Args:
            google_maps_api_key: Google Maps API key (optional)
        """
        # Infrastructure layer
        self._instagram_client = InstagramClient()
        self._geocoding_service = GeocodingService()
        
        # Composite location extractor with multiple strategies
        regex_extractor = RegexLocationExtractor()
        nlp_extractor = NLPLocationExtractor()
        self._location_extractor = CompositeLocationExtractor([
            regex_extractor,
            nlp_extractor
        ])
        
        self._map_generator = GoogleMapsGenerator(api_key=google_maps_api_key or "")
        
        # Application layer
        self._location_service = LocationExtractionService(
            extractor=self._location_extractor,
            geocoder=self._geocoding_service
        )
        
        self._extract_post_use_case = ExtractFromPostUseCase(
            instagram_repo=self._instagram_client,
            location_service=self._location_service
        )
        
        self._extract_collection_use_case = ExtractFromCollectionUseCase(
            instagram_repo=self._instagram_client,
            location_service=self._location_service
        )
        
        self._generate_map_use_case = GenerateMapUseCase(
            map_generator=self._map_generator
        )
        
        # Presentation layer
        self._cli = InstagramLocationCLI(
            extract_post_use_case=self._extract_post_use_case,
            extract_collection_use_case=self._extract_collection_use_case,
            generate_map_use_case=self._generate_map_use_case
        )
    
    @property
    def instagram_client(self) -> InstagramClient:
        """Get Instagram client."""
        return self._instagram_client
    
    @property
    def cli(self) -> InstagramLocationCLI:
        """Get CLI interface."""
        return self._cli
