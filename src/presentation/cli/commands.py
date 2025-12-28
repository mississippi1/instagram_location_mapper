"""CLI commands for Instagram location mapping."""
import webbrowser
import getpass
from typing import Optional

from ...application.use_cases import (
    ExtractFromPostUseCase,
    ExtractFromCollectionUseCase,
    GenerateMapUseCase
)


class InstagramLocationCLI:
    """CLI interface for Instagram location extraction and mapping."""
    
    def __init__(
        self,
        extract_post_use_case: ExtractFromPostUseCase,
        extract_collection_use_case: ExtractFromCollectionUseCase,
        generate_map_use_case: GenerateMapUseCase
    ):
        """
        Initialize CLI.
        
        Args:
            extract_post_use_case: Use case for extracting from single post
            extract_collection_use_case: Use case for extracting from collection
            generate_map_use_case: Use case for generating map
        """
        self.extract_post = extract_post_use_case
        self.extract_collection = extract_collection_use_case
        self.generate_map = generate_map_use_case
    
    def run_single_post(self, post_url: str) -> None:
        """
        Run single post extraction workflow.
        
        Args:
            post_url: Instagram post URL
        """
        try:
            # Extract locations
            post = self.extract_post.execute(post_url)
            
            # Print summary
            self._print_summary()
            
            if not post.has_locations():
                print("\n✗ No locations found")
                return
            
            locations = post.get_all_locations()
            print(f"\n✓ Found {len(locations)} location(s):\n")
            
            for i, loc in enumerate(locations, 1):
                print(f"{i}. {loc.name} (Source: {loc.source})")
                if loc.is_verified():
                    print(f"   Address: {loc.address}")
                    print(f"   Coordinates: {loc.coordinates.latitude}, {loc.coordinates.longitude}")
                print()
            
            # Ask to create map
            create_map = input("Create map for this location? (y/n): ").lower() == 'y'
            if create_map:
                map_path = self.generate_map.execute([post])
                self._ask_open_map(map_path)
        
        except Exception as e:
            print(f"\n❌ Error: {e}")
            raise
    
    def run_collection(self, username: str) -> None:
        """
        Run collection extraction workflow.
        
        Args:
            username: Instagram username
        """
        try:
            # Extract locations from all posts
            posts = self.extract_collection.execute(username)
            
            # Print summary
            self._print_summary()
            
            if not posts:
                print("\n❌ No locations found in any posts")
                return
            
            total_locations = sum(len(p.get_all_locations()) for p in posts)
            print(f"\n✓ Processed {len(posts)} posts with locations")
            print(f"✓ Found {total_locations} total location(s)\n")
            
            # Generate map
            if total_locations > 0:
                map_path = self.generate_map.execute(posts)
                self._ask_open_map(map_path)
            else:
                print("❌ No locations to plot on map")
        
        except Exception as e:
            print(f"\n❌ Error: {e}")
            raise
    
    def _print_summary(self) -> None:
        """Print summary header."""
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
    
    def _ask_open_map(self, map_path: str) -> None:
        """Ask user if they want to open the map."""
        open_map = input("\nOpen map in browser? (y/n): ").lower() == 'y'
        if open_map:
            webbrowser.open(f'file://{map_path}')
            print("✓ Map opened in browser")


def prompt_for_credentials() -> tuple[str, str]:
    """
    Prompt user for Instagram credentials.
    
    Returns:
        Tuple of (username, password)
    """
    print("🔐 Instagram login required for collections\n")
    username = input("Instagram username: ")
    password = getpass.getpass("Instagram password: ")
    print()
    return username, password


def prompt_for_api_key() -> Optional[str]:
    """
    Prompt user for Google Maps API key.
    
    Returns:
        API key or None
    """
    use_api_key = input("Do you have a Google Maps API key? (y/n): ").lower() == 'y'
    if use_api_key:
        api_key = getpass.getpass("Google Maps API key (press Enter to skip): ")
        print()
        return api_key if api_key else None
    return None
