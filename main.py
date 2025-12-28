#!/usr/bin/env python3
"""
Instagram Location Mapper
Main entry point for the application.
"""
import sys

from src.container import DependencyContainer
from src.presentation.cli import prompt_for_credentials, prompt_for_api_key


def print_header():
    """Print application header."""
    print("="*60)
    print("Instagram Location Extractor & Mapper")
    print("="*60 + "\n")


def print_usage():
    """Print usage information."""
    print("Usage:")
    print("  Single post:")
    print("    python main.py <post_url>")
    print("\n  Collection (requires login):")
    print("    python main.py --collection <username>")
    print("\nExamples:")
    print("  python main.py https://www.instagram.com/p/ABC123/")
    print("  python main.py --collection tomerpeker")


def main():
    """Main entry point."""
    print_header()
    
    # Parse arguments
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)
    
    # Check if it's a collection request
    is_collection = sys.argv[1] == "--collection"
    
    if is_collection and len(sys.argv) < 3:
        print("❌ Error: Username required for collection mode\n")
        print_usage()
        sys.exit(1)
    
    # Get credentials if needed
    username = None
    password = None
    
    if is_collection:
        username, password = prompt_for_credentials()
    
    # Get Google Maps API key (optional)
    google_api_key = prompt_for_api_key()
    
    # Initialize dependency container
    container = DependencyContainer(google_maps_api_key=google_api_key)
    
    try:
        # Login to Instagram if credentials provided
        if username and password:
            print("🔐 Logging in to Instagram...")
            container.instagram_client.login(username, password)
            print("✓ Logged in successfully\n")
        
        # Execute appropriate workflow
        if is_collection:
            target_username = sys.argv[2]
            container.cli.run_collection(target_username)
        else:
            post_url = sys.argv[1]
            container.cli.run_single_post(post_url)
    
    except KeyboardInterrupt:
        print("\n\n⚠ Interrupted by user")
        sys.exit(0)
    
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
