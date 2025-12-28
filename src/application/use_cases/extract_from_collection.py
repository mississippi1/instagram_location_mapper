"""Extract locations from collection use case."""
from typing import List

from ...domain.entities import InstagramPost
from ...domain.repositories import IInstagramRepository
from ..services import LocationExtractionService


class ExtractFromCollectionUseCase:
    """Use case for extracting locations from Instagram saved collection."""
    
    def __init__(
        self,
        instagram_repo: IInstagramRepository,
        location_service: LocationExtractionService
    ):
        """
        Initialize use case.
        
        Args:
            instagram_repo: Instagram repository
            location_service: Location extraction service
        """
        self.instagram_repo = instagram_repo
        self.location_service = location_service
    
    def execute(self, username: str, verbose: bool = True) -> List[InstagramPost]:
        """
        Extract locations from all saved posts.
        
        Args:
            username: Instagram username
            verbose: Whether to print progress
            
        Returns:
            List of InstagramPost entities with locations
        """
        if verbose:
            print(f"📚 Fetching saved posts for @{username}...")
        
        # Fetch all saved posts
        posts = self.instagram_repo.get_saved_posts(username)
        
        if verbose:
            print(f"✓ Retrieved {len(posts)} saved posts\n")
            print("="*60)
            print("EXTRACTING LOCATIONS FROM POSTS")
            print("="*60 + "\n")
        
        # Process each post
        posts_with_locations = []
        
        for i, post in enumerate(posts, 1):
            if verbose:
                print(f"[{i}/{len(posts)}] Processing post: {post.shortcode}")
            
            try:
                # Extract locations
                enriched_post = self.location_service.enrich_post_with_locations(post)
                
                if enriched_post.has_locations():
                    posts_with_locations.append(enriched_post)
                    if verbose:
                        locations = enriched_post.get_all_locations()
                        print(f"  ✓ Found {len(locations)} location(s)")
                else:
                    if verbose:
                        print("  ✗ No locations found")
            
            except Exception as e:
                if verbose:
                    print(f"  ❌ Error: {e}")
                continue
        
        if verbose:
            print(f"\n✓ Processed {len(posts)} posts")
            print(f"✓ Found locations in {len(posts_with_locations)} posts")
        
        return posts_with_locations
