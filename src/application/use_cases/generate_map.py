"""Generate map use case."""
from typing import List

from ...domain.entities import InstagramPost
from ...domain.repositories import IMapGenerator


class GenerateMapUseCase:
    """Use case for generating a map from posts with locations."""
    
    def __init__(self, map_generator: IMapGenerator):
        """
        Initialize use case.
        
        Args:
            map_generator: Map generator implementation
        """
        self.map_generator = map_generator
    
    def execute(
        self,
        posts: List[InstagramPost],
        output_file: str = "instagram_map.html",
        verbose: bool = True
    ) -> str:
        """
        Generate a map from posts with locations.
        
        Args:
            posts: List of Instagram posts with locations
            output_file: Output HTML file path
            verbose: Whether to print progress
            
        Returns:
            Path to generated map file
        """
        # Filter posts that have locations
        posts_with_locations = [p for p in posts if p.has_locations()]
        
        if not posts_with_locations:
            raise ValueError("No posts with locations to map")
        
        # Count total locations
        total_locations = sum(len(p.get_all_locations()) for p in posts_with_locations)
        
        if verbose:
            print(f"\n📍 Generating map with {total_locations} location(s)...")
        
        # Generate map
        map_path = self.map_generator.generate_map(posts_with_locations, output_file)
        
        if verbose:
            print(f"✓ Map created: {map_path}")
            print(f"  {total_locations} location(s) plotted")
        
        return map_path
