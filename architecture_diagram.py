"""
Architecture Diagram Generator
Creates a visual representation of the clean architecture layers.
"""


def print_architecture_diagram():
    """Print ASCII architecture diagram."""
    diagram = """
╔══════════════════════════════════════════════════════════════════════════╗
║                        CLEAN ARCHITECTURE LAYERS                         ║
╚══════════════════════════════════════════════════════════════════════════╝

┌──────────────────────────────────────────────────────────────────────────┐
│                        PRESENTATION LAYER (CLI)                          │
│  ┌────────────────────────────────────────────────────────────────────┐  │
│  │ InstagramLocationCLI                                               │  │
│  │  - run_single_post()                                               │  │
│  │  - run_collection()                                                │  │
│  └────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────┘
                                    │ uses
                                    ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                     APPLICATION LAYER (Use Cases)                        │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌────────────────┐  │
│  │ExtractFromPostUseCase│ │ExtractFromCollection│  │GenerateMapUse  │  │
│  │                      │  │UseCase              │  │Case            │  │
│  └─────────────────────┘  └─────────────────────┘  └────────────────┘  │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐  │
│  │ LocationExtractionService                                          │  │
│  │  - extract_and_verify_locations()                                  │  │
│  │  - enrich_post_with_locations()                                    │  │
│  └────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────┘
                                    │ depends on
                                    ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                    DOMAIN LAYER (Business Logic)                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ Entities                                                          │   │
│  │  - Location, Coordinates                                          │   │
│  │  - InstagramPost                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ Repository Interfaces (Abstractions)                             │   │
│  │  - IInstagramRepository                                           │   │
│  │  - ILocationExtractor                                             │   │
│  │  - IGeocoder                                                      │   │
│  │  - IMapGenerator                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────────────┘
                                    ▲ implements
                                    │
┌──────────────────────────────────────────────────────────────────────────┐
│                 INFRASTRUCTURE LAYER (External Services)                 │
│  ┌─────────────────┐  ┌──────────────────┐  ┌────────────────────────┐  │
│  │InstagramClient  │  │GeocodingService  │  │GoogleMapsGenerator     │  │
│  │(Instaloader)    │  │(Nominatim)       │  │                        │  │
│  └─────────────────┘  └──────────────────┘  └────────────────────────┘  │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │ Location Extractors                                             │    │
│  │  - RegexLocationExtractor                                       │    │
│  │  - NLPLocationExtractor (spaCy)                                 │    │
│  │  - CompositeLocationExtractor                                   │    │
│  └─────────────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│                      DEPENDENCY INJECTION                                │
│  ┌────────────────────────────────────────────────────────────────────┐  │
│  │ DependencyContainer                                                │  │
│  │  - Wires all dependencies                                          │  │
│  │  - Ensures Dependency Inversion Principle                          │  │
│  └────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────┘

╔══════════════════════════════════════════════════════════════════════════╗
║                            DEPENDENCY FLOW                               ║
║                                                                          ║
║  Presentation → Application → Domain ← Infrastructure                   ║
║                                                                          ║
║  All dependencies point INWARD toward the Domain layer                  ║
║  Infrastructure implements Domain interfaces                            ║
╚══════════════════════════════════════════════════════════════════════════╝
    """
    print(diagram)


if __name__ == "__main__":
    print_architecture_diagram()
