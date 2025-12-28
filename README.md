# Instagram Location Mapper

A clean architecture Python application that extracts location information from Instagram posts and collections, then visualizes them on an interactive Google Maps interface.

## Architecture

This project follows **Clean Architecture** and **SOLID principles**:

```
instagram_location_mapper/
├── main.py                          # Application entry point
├── requirements.txt                 # Dependencies
├── README.md                        # This file
└── src/
    ├── domain/                      # Domain Layer (Business Logic)
    │   ├── entities/                # Domain entities
    │   │   ├── location.py          # Location and Coordinates entities
    │   │   └── post.py              # InstagramPost entity
    │   └── repositories/            # Repository interfaces (abstractions)
    │       └── interfaces.py        # IInstagramRepository, IGeocoder, etc.
    │
    ├── application/                 # Application Layer (Use Cases)
    │   ├── services/                # Application services
    │   │   └── location_service.py  # Location extraction orchestration
    │   └── use_cases/               # Use case implementations
    │       ├── extract_from_post.py           # Single post extraction
    │       ├── extract_from_collection.py     # Collection extraction
    │       └── generate_map.py                # Map generation
    │
    ├── infrastructure/              # Infrastructure Layer (External Services)
    │   ├── instagram/               # Instagram API integration
    │   │   └── client.py            # InstagramClient implementation
    │   ├── geocoding/               # Geocoding service
    │   │   └── service.py           # GeocodingService implementation
    │   ├── nlp/                     # NLP-based extraction
    │   │   └── extractors.py        # Regex, NLP, Composite extractors
    │   └── maps/                    # Map generation
    │       └── google_maps.py       # GoogleMapsGenerator implementation
    │
    ├── presentation/                # Presentation Layer (UI/CLI)
    │   └── cli/                     # Command-line interface
    │       └── commands.py          # CLI commands and prompts
    │
    └── container.py                 # Dependency injection container
```

## SOLID Principles Applied

### Single Responsibility Principle (SRP)
- Each class has one reason to change
- `InstagramClient`: Only handles Instagram API communication
- `GeocodingService`: Only handles geocoding
- `LocationExtractionService`: Only orchestrates location extraction

### Open/Closed Principle (OCP)
- Open for extension, closed for modification
- `ILocationExtractor` interface allows multiple extraction strategies
- `CompositeLocationExtractor` combines multiple extractors without modifying them

### Liskov Substitution Principle (LSP)
- Any `ILocationExtractor` implementation can replace another
- Any `IGeocoder` implementation can replace another

### Interface Segregation Principle (ISP)
- Small, focused interfaces: `IInstagramRepository`, `IGeocoder`, `ILocationExtractor`, `IMapGenerator`
- Clients only depend on interfaces they use

### Dependency Inversion Principle (DIP)
- High-level modules (use cases) depend on abstractions (interfaces)
- Low-level modules (infrastructure) implement abstractions
- Dependencies injected via constructor (see `container.py`)

## Installation

1. **Clone or navigate to the project:**
```bash
cd instagram_location_mapper
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Download spaCy language model:**
```bash
python -m spacy download en_core_web_sm
```

4. **(Optional) Get Google Maps API key:**
   - Visit [Google Cloud Console](https://console.cloud.google.com/)
   - Enable Maps JavaScript API
   - Create credentials (API key)

## Usage

### Single Post Analysis

Extract locations from a single Instagram post:

```bash
python main.py "https://www.instagram.com/p/POST_ID/"
```

### Collection Analysis

Extract locations from all saved posts (requires Instagram login):

```bash
python main.py --collection your_instagram_username
```

The application will prompt for:
- Instagram password
- Google Maps API key (optional)

## Example

```bash
$ python main.py --collection tomerpeker

============================================================
Instagram Location Extractor & Mapper
============================================================

🔐 Instagram login required for collections

Instagram username: tomerpeker
Instagram password: ********

Do you have a Google Maps API key? (y/n): n

🔐 Logging in to Instagram...
✓ Logged in successfully

📚 Fetching saved posts for @tomerpeker...
✓ Retrieved 25 saved posts

============================================================
EXTRACTING LOCATIONS FROM POSTS
============================================================

[1/25] Processing post: CxQzABCDEFG
  ✓ Found 2 location(s)

[2/25] Processing post: CyRzABCDEFG
  ✓ Found 1 location(s)

...

============================================================
SUMMARY
============================================================

✓ Processed 25 posts with locations
✓ Found 32 total location(s)

📍 Generating map with 32 location(s)...
✓ Map created: /tmp/instagram_location_mapper/instagram_map.html
  32 location(s) plotted

Open map in browser? (y/n): y
✓ Map opened in browser
```

## Features

### Multi-Strategy Location Extraction
- **Instagram Tags**: Built-in location tags from posts
- **Regex Patterns**: Street addresses, city/state, city/country formats
- **NLP Entities**: spaCy-based named entity recognition (GPE, LOC, FAC)

### Location Verification
- Geocoding via Nominatim (OpenStreetMap)
- Coordinate validation
- Full address resolution

### Interactive Maps
- Google Maps integration
- Clickable markers with post links
- Auto-zoom to fit all locations
- Responsive design

## Testing the Architecture

Each layer can be tested independently:

```python
# Test domain entities
from src.domain.entities import Location, Coordinates

location = Location(
    name="Central Park",
    coordinates=Coordinates(40.785091, -73.968285)
)
assert location.is_verified() == True

# Test use cases with mocks
from unittest.mock import Mock
from src.application.use_cases import ExtractFromPostUseCase

mock_repo = Mock()
mock_service = Mock()
use_case = ExtractFromPostUseCase(mock_repo, mock_service)
```

## Extending the Application

### Add a New Location Extractor

1. Implement `ILocationExtractor`:
```python
from src.domain.repositories import ILocationExtractor

class MyCustomExtractor(ILocationExtractor):
    def extract_from_text(self, text: str) -> List[str]:
        # Your implementation
        pass
```

2. Register in container:
```python
# In src/container.py
custom_extractor = MyCustomExtractor()
self._location_extractor = CompositeLocationExtractor([
    regex_extractor,
    nlp_extractor,
    custom_extractor  # Add here
])
```

### Add a New Map Generator

1. Implement `IMapGenerator`:
```python
from src.domain.repositories import IMapGenerator

class LeafletMapGenerator(IMapGenerator):
    def generate_map(self, posts: List[InstagramPost], output_file: str) -> str:
        # Your implementation
        pass
```

2. Use in container:
```python
self._map_generator = LeafletMapGenerator()
```

## Benefits of This Architecture

1. **Testability**: Each component can be tested in isolation
2. **Maintainability**: Changes in one layer don't affect others
3. **Flexibility**: Easy to swap implementations (e.g., different map providers)
4. **Scalability**: Add new features without modifying existing code
5. **Clear Dependencies**: Dependency flow is explicit and controlled

## License

This tool is for educational and personal use only. Respect Instagram's Terms of Service and rate limits.
