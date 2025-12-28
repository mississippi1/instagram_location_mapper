"""NLP-based location extractor."""
import re
from typing import List, Optional
import spacy

from ...domain.repositories import ILocationExtractor


class RegexLocationExtractor(ILocationExtractor):
    """Extract locations using regex patterns."""
    
    def extract_from_text(self, text: str) -> List[str]:
        """
        Extract potential addresses using regex patterns.
        
        Args:
            text: Text to search for addresses
            
        Returns:
            List of potential location strings
        """
        if not text:
            return []
        
        locations = []
        
        # Pattern for street addresses (US format)
        street_pattern = r'\d+\s+[A-Za-z\s]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Lane|Ln|Way|Court|Ct|Place|Pl)\.?\s*,?\s*[A-Za-z\s]+,?\s*[A-Z]{2}?\s*\d{5}?'
        
        # Pattern for European/International street addresses with postal codes
        # Matches: "Altensteinstraße 15A, 14195 Berlin" or "Street Name 123, 12345 City"
        intl_address_pattern = r'[A-ZÀ-ÿ][A-Za-zÀ-ÿßäöüÄÖÜ]+(?:straße|strasse|str\.|street|rue|via|calle|avenida|avenue)?[\s\-]*\d+[A-Za-z]?\s*,?\s*\d{4,6}\s+[A-ZÀ-ÿ][A-Za-zÀ-ÿ\s]+'
        
        # Pattern for "Name: Address" format (common in Instagram captions)
        # Matches: "Das Café: Altensteinstraße 15A, 14195 Berlin"
        named_address_pattern = r'[A-ZÀ-ÿ][^:]{2,50}:\s*([A-ZÀ-ÿ][A-Za-zÀ-ÿßäöüÄÖÜ]+(?:straße|strasse|str\.|street|rue|via)?[\s\-]*\d+[A-Za-z]?\s*,?\s*\d{4,6}\s+[A-ZÀ-ÿ][A-Za-zÀ-ÿ\s]+)'
        
        # Pattern for city, state combinations
        city_state_pattern = r'[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*,\s*[A-Z]{2}'
        
        # Pattern for cities with country
        city_country_pattern = r'[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*,\s*[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*'
        
        # Find matches
        locations.extend(re.findall(street_pattern, text))
        locations.extend(re.findall(intl_address_pattern, text))
        
        # Extract addresses from "Name: Address" format
        named_matches = re.findall(named_address_pattern, text)
        locations.extend(named_matches)
        
        locations.extend(re.findall(city_state_pattern, text))
        locations.extend(re.findall(city_country_pattern, text))
        
        return list(set(locations))  # Remove duplicates


class NLPLocationExtractor(ILocationExtractor):
    """Extract locations using NLP (spaCy)."""
    
    def __init__(self, model_name: str = "en_core_web_sm"):
        """
        Initialize NLP extractor.
        
        Args:
            model_name: spaCy model name
        """
        try:
            self.nlp = spacy.load(model_name)
            self._available = True
        except OSError:
            print(f"⚠ Spacy model '{model_name}' not found. Run: python -m spacy download {model_name}")
            self.nlp = None
            self._available = False
    
    def is_available(self) -> bool:
        """Check if NLP model is available."""
        return self._available
    
    def extract_from_text(self, text: str) -> List[str]:
        """
        Extract location entities using spaCy NLP.
        
        Args:
            text: Text to analyze
            
        Returns:
            List of location entity strings
        """
        if not text or not self._available:
            return []
        
        doc = self.nlp(text)
        locations = []
        
        # Extract GPE (geopolitical entities), LOC (locations), and FAC (facilities)
        for ent in doc.ents:
            if ent.label_ in ['GPE', 'LOC', 'FAC']:
                locations.append(ent.text)
        
        return locations


class CompositeLocationExtractor(ILocationExtractor):
    """Composite extractor combining multiple strategies."""
    
    def __init__(self, extractors: List[ILocationExtractor]):
        """
        Initialize composite extractor.
        
        Args:
            extractors: List of location extractors
        """
        self.extractors = extractors
    
    def extract_from_text(self, text: str) -> List[str]:
        """
        Extract locations using all available extractors.
        
        Args:
            text: Text to analyze
            
        Returns:
            Combined list of unique location strings
        """
        all_locations = []
        
        for extractor in self.extractors:
            locations = extractor.extract_from_text(text)
            all_locations.extend(locations)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_locations = []
        for loc in all_locations:
            if loc.lower() not in seen:
                seen.add(loc.lower())
                unique_locations.append(loc)
        
        return unique_locations
