"""Instagram API client implementation."""
import re
from typing import List, Optional
import instaloader

from ...domain.entities import InstagramPost, Location
from ...domain.repositories import IInstagramRepository


class InstagramClient(IInstagramRepository):
    """Instagram API client using Instaloader."""
    
    def __init__(self):
        """Initialize Instagram client."""
        self.loader = instaloader.Instaloader()
        self._logged_in = False
    
    def login(self, username: str, password: str) -> bool:
        """
        Login to Instagram.
        
        Args:
            username: Instagram username
            password: Instagram password
            
        Returns:
            True if login successful
            
        Raises:
            Exception: If login fails
        """
        try:
            self.loader.login(username, password)
            self._logged_in = True
            return True
        except Exception as e:
            raise Exception(f"Instagram login failed: {e}")
    
    def is_logged_in(self) -> bool:
        """Check if logged in."""
        return self._logged_in
    
    def get_post_by_shortcode(self, shortcode: str) -> InstagramPost:
        """
        Get a post by its shortcode.
        
        Args:
            shortcode: Instagram post shortcode
            
        Returns:
            InstagramPost entity
        """
        post = instaloader.Post.from_shortcode(self.loader.context, shortcode)
        return self._convert_to_entity(post)
    
    def get_post_by_url(self, url: str) -> InstagramPost:
        """
        Get a post by URL.
        
        Args:
            url: Instagram post URL
            
        Returns:
            InstagramPost entity
        """
        shortcode = self._extract_shortcode_from_url(url)
        return self.get_post_by_shortcode(shortcode)
    
    def get_saved_posts(self, username: str) -> List[InstagramPost]:
        """
        Get all saved posts for a user.
        
        Args:
            username: Instagram username
            
        Returns:
            List of InstagramPost entities
            
        Raises:
            Exception: If not logged in
        """
        if not self._logged_in:
            raise Exception("Must be logged in to access saved posts")
        
        profile = instaloader.Profile.from_username(self.loader.context, username)
        posts = []
        
        for post in profile.get_saved_posts():
            posts.append(self._convert_to_entity(post))
        
        return posts
    
    def _extract_shortcode_from_url(self, url: str) -> str:
        """Extract Instagram post shortcode from URL."""
        patterns = [
            r'instagram\.com/p/([A-Za-z0-9_-]+)',
            r'instagram\.com/reel/([A-Za-z0-9_-]+)',
            r'instagram\.com/tv/([A-Za-z0-9_-]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        raise ValueError("Invalid Instagram URL format")
    
    def _convert_to_entity(self, post: instaloader.Post) -> InstagramPost:
        """Convert Instaloader Post to InstagramPost entity."""
        tagged_location = None
        if post.location:
            tagged_location = Location(
                name=post.location.name,
                source="instagram_tag"
            )
        
        return InstagramPost(
            shortcode=post.shortcode,
            url=f"https://www.instagram.com/p/{post.shortcode}/",
            caption=post.caption,
            owner_username=post.owner_username,
            date=post.date,
            tagged_location=tagged_location
        )
