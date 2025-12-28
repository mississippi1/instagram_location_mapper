"""
Unit tests for domain entities.
"""
import unittest
from datetime import datetime

from src.domain.entities import Location, Coordinates, InstagramPost


class TestCoordinates(unittest.TestCase):
    """Test Coordinates entity."""
    
    def test_to_dict(self):
        """Test conversion to dictionary."""
        coords = Coordinates(40.7128, -74.0060)
        result = coords.to_dict()
        
        self.assertEqual(result['latitude'], 40.7128)
        self.assertEqual(result['longitude'], -74.0060)


class TestLocation(unittest.TestCase):
    """Test Location entity."""
    
    def test_is_verified_with_coordinates(self):
        """Test is_verified returns True when coordinates exist."""
        location = Location(
            name="New York",
            coordinates=Coordinates(40.7128, -74.0060)
        )
        self.assertTrue(location.is_verified())
    
    def test_is_verified_without_coordinates(self):
        """Test is_verified returns False when coordinates are None."""
        location = Location(name="New York")
        self.assertFalse(location.is_verified())
    
    def test_equality_with_coordinates(self):
        """Test equality based on coordinates."""
        loc1 = Location(
            name="Location 1",
            coordinates=Coordinates(40.7128, -74.0060)
        )
        loc2 = Location(
            name="Location 2",
            coordinates=Coordinates(40.7128, -74.0060)
        )
        self.assertEqual(loc1, loc2)
    
    def test_equality_with_name(self):
        """Test equality based on name when no coordinates."""
        loc1 = Location(name="New York")
        loc2 = Location(name="new york")
        self.assertEqual(loc1, loc2)
    
    def test_hash(self):
        """Test hashing for use in sets."""
        loc1 = Location(
            name="New York",
            coordinates=Coordinates(40.7128, -74.0060)
        )
        loc2 = Location(
            name="New York City",
            coordinates=Coordinates(40.7128, -74.0060)
        )
        
        # Should be equal based on coordinates
        locations_set = {loc1, loc2}
        self.assertEqual(len(locations_set), 1)


class TestInstagramPost(unittest.TestCase):
    """Test InstagramPost entity."""
    
    def test_add_location(self):
        """Test adding a location to post."""
        post = InstagramPost(
            shortcode="ABC123",
            url="https://www.instagram.com/p/ABC123/"
        )
        
        location = Location(name="Test Location")
        post.add_location(location)
        
        self.assertEqual(len(post.extracted_locations), 1)
        self.assertEqual(post.extracted_locations[0], location)
    
    def test_add_duplicate_location(self):
        """Test that duplicate locations are not added."""
        post = InstagramPost(
            shortcode="ABC123",
            url="https://www.instagram.com/p/ABC123/"
        )
        
        location = Location(name="Test Location")
        post.add_location(location)
        post.add_location(location)
        
        self.assertEqual(len(post.extracted_locations), 1)
    
    def test_get_all_locations(self):
        """Test getting all locations including tagged."""
        tagged = Location(name="Tagged Location")
        post = InstagramPost(
            shortcode="ABC123",
            url="https://www.instagram.com/p/ABC123/",
            tagged_location=tagged
        )
        
        extracted = Location(name="Extracted Location")
        post.add_location(extracted)
        
        all_locations = post.get_all_locations()
        self.assertEqual(len(all_locations), 2)
        self.assertIn(tagged, all_locations)
        self.assertIn(extracted, all_locations)
    
    def test_has_locations(self):
        """Test has_locations method."""
        post = InstagramPost(
            shortcode="ABC123",
            url="https://www.instagram.com/p/ABC123/"
        )
        
        self.assertFalse(post.has_locations())
        
        post.add_location(Location(name="Test"))
        self.assertTrue(post.has_locations())


if __name__ == '__main__':
    unittest.main()
