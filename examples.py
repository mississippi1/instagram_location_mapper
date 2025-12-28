"""
Example usage of the Instagram Location Mapper.
"""
from src.container import DependencyContainer
from src.domain.entities import Location, Coordinates


def example_single_post():
    """Example: Extract locations from a single post."""
    print("Example 1: Single Post Extraction")
    print("="*50)
    
    # Initialize container
    container = DependencyContainer()
    
    # Example post URL
    post_url = "https://www.instagram.com/p/EXAMPLE/"
    
    # Run extraction
    try:
        container.cli.run_single_post(post_url)
    except Exception as e:
        print(f"Error: {e}")


def example_collection():
    """Example: Extract locations from a saved collection."""
    print("\nExample 2: Collection Extraction")
    print("="*50)
    
    # Initialize container with API key
    container = DependencyContainer(google_maps_api_key="YOUR_API_KEY")
    
    # Login to Instagram
    try:
        container.instagram_client.login("username", "password")
        
        # Run collection extraction
        container.cli.run_collection("username")
    
    except Exception as e:
        print(f"Error: {e}")


def example_programmatic_usage():
    """Example: Programmatic usage without CLI."""
    print("\nExample 3: Programmatic Usage")
    print("="*50)
    
    # Initialize container
    container = DependencyContainer()
    
    # Get use cases
    extract_post = container._extract_post_use_case
    generate_map = container._generate_map_use_case
    
    # Extract from post
    post_url = "https://www.instagram.com/p/EXAMPLE/"
    try:
        post = extract_post.execute(post_url, verbose=False)
        
        if post.has_locations():
            print(f"Found {len(post.get_all_locations())} locations")
            
            # Generate map
            map_path = generate_map.execute([post], verbose=False)
            print(f"Map generated: {map_path}")
        else:
            print("No locations found")
    
    except Exception as e:
        print(f"Error: {e}")


def example_custom_location():
    """Example: Working with Location entities directly."""
    print("\nExample 4: Custom Location Creation")
    print("="*50)
    
    # Create a location manually
    location = Location(
        name="Eiffel Tower",
        address="Champ de Mars, 5 Avenue Anatole France, 75007 Paris, France",
        coordinates=Coordinates(48.8584, 2.2945),
        source="manual"
    )
    
    print(f"Location: {location.name}")
    print(f"Verified: {location.is_verified()}")
    print(f"Coordinates: {location.coordinates.latitude}, {location.coordinates.longitude}")
    
    # Convert to dict
    location_dict = location.to_dict()
    print(f"As dict: {location_dict}")


if __name__ == "__main__":
    print("Instagram Location Mapper - Usage Examples")
    print("="*50 + "\n")
    
    # Uncomment the example you want to run:
    
    # example_single_post()
    # example_collection()
    # example_programmatic_usage()
    example_custom_location()
