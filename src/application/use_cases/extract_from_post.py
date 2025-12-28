"""Extract locations from a single post use case."""
from ...domain.entities import InstagramPost
from ...domain.repositories import IInstagramRepository
from ..services import LocationExtractionService


class ExtractFromPostUseCase:
    """Use case for extracting locations from a single Instagram post."""
    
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
    
    def execute(self, post_url: str, verbose: bool = True) -> InstagramPost:
        """
        Extract locations from a single Instagram post.
        
        Args:
            post_url: Instagram post URL
            verbose: Whether to print progress
            
        Returns:
            InstagramPost with extracted locations
        """
        if verbose:
            print(f"📍 Analyzing Instagram post: {post_url}\n")
        
        # Fetch post
        post = self.instagram_repo.get_post_by_url(post_url)
        
        if verbose:
            if post.tagged_location:
                print(f"✓ Instagram tagged location: {post.tagged_location.name}")
            
            if post.caption:
                caption_preview = post.caption[:200] + '...' if len(post.caption) > 200 else post.caption
                print(f"\n📝 Caption: {caption_preview}\n")
        
        # Extract and verify locations
        post = self.location_service.enrich_post_with_locations(post)
        
        if verbose:
            all_locations = post.get_all_locations()
            if all_locations:
                print(f"✓ Found {len(all_locations)} location(s)")
                for loc in all_locations:
                    if loc.is_verified():
                        print(f"  - {loc.name} ({loc.source})")
            else:
                print("✗ No locations found")
        
        return post
