# Quick Start Guide

## Installation

```bash
# 1. Navigate to the project directory
cd instagram_location_mapper

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download spaCy model
python -m spacy download en_core_web_sm
```

## Usage

### Example 1: Single Post

```bash
python main.py "https://www.instagram.com/p/ABC123/"
```

**What happens:**
1. Fetches the post from Instagram
2. Extracts locations from caption and tagged location
3. Geocodes and verifies locations
4. Offers to create an interactive map
5. Optionally opens the map in your browser

### Example 2: Saved Collection

```bash
python main.py --collection tomerpeker
```

**What happens:**
1. Prompts for Instagram login (required)
2. Prompts for Google Maps API key (optional)
3. Fetches all saved posts
4. Extracts locations from each post
5. Generates map with all locations
6. Optionally opens the map in your browser

## Running Tests

```bash
# Run unit tests
python -m pytest test_entities.py

# Or using unittest
python test_entities.py
```

## View Architecture

```bash
# Display architecture diagram
python architecture_diagram.py
```

## Examples

```bash
# Run example code
python examples.py
```

## Project Structure at a Glance

```
instagram_location_mapper/
├── main.py                    # Start here!
├── src/
│   ├── domain/                # Business entities & rules
│   ├── application/           # Use cases & services
│   ├── infrastructure/        # External APIs & services
│   ├── presentation/          # CLI interface
│   └── container.py           # Dependency injection
```

## Common Issues

### "spaCy model not found"
```bash
python -m spacy download en_core_web_sm
```

### "Instagram login failed"
- Check username/password
- If 2FA enabled, use app-specific password
- Try logging in via web browser first

### "No locations found"
- Not all posts have location data
- Some locations may be in images (not accessible)
- Try posts with explicit location mentions in captions

## Next Steps

1. **Modify extractors**: Add custom location extraction in `src/infrastructure/nlp/extractors.py`
2. **Change map style**: Modify `src/infrastructure/maps/google_maps.py`
3. **Add new features**: Create new use cases in `src/application/use_cases/`
4. **Switch services**: Implement interfaces in `src/domain/repositories/interfaces.py`

## Getting Help

- Check [README.md](README.md) for detailed documentation
- Review [examples.py](examples.py) for programmatic usage
- Examine [architecture_diagram.py](architecture_diagram.py) to understand structure
