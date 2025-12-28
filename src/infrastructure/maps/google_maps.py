"""Google Maps HTML generator."""
import json
from datetime import datetime
from pathlib import Path
from typing import List

from ...domain.entities import InstagramPost, Location
from ...domain.repositories import IMapGenerator


class GoogleMapsGenerator(IMapGenerator):
    """Generate interactive HTML maps with Google Maps."""
    
    def __init__(self, api_key: str = ""):
        """
        Initialize map generator.
        
        Args:
            api_key: Google Maps API key (optional)
        """
        self.api_key = api_key if api_key else "YOUR_API_KEY"
    
    def generate_map(self, posts: List[InstagramPost], output_file: str = "instagram_map.html") -> str:
        """
        Generate a map from posts with locations.
        
        Args:
            posts: List of Instagram posts with locations
            output_file: Output HTML file path
            
        Returns:
            Absolute path to generated HTML file
        """
        markers = self._collect_markers(posts)
        
        if not markers:
            raise ValueError("No valid coordinates to plot")
        
        # Calculate center point
        center_lat = sum(m['lat'] for m in markers) / len(markers)
        center_lng = sum(m['lng'] for m in markers) / len(markers)
        
        # Generate HTML
        html_content = self._generate_html(markers, center_lat, center_lng)
        
        # Write file
        output_path = Path(output_file)
        output_path.write_text(html_content)
        
        return str(output_path.absolute())
    
    def _collect_markers(self, posts: List[InstagramPost]) -> List[dict]:
        """Collect unique location markers from posts."""
        markers = []
        seen_coords = set()
        
        for post in posts:
            for location in post.get_all_locations():
                if location.is_verified() and location.coordinates:
                    lat = location.coordinates.latitude
                    lng = location.coordinates.longitude
                    coord_key = f"{lat},{lng}"
                    
                    if coord_key not in seen_coords:
                        seen_coords.add(coord_key)
                        markers.append({
                            'lat': lat,
                            'lng': lng,
                            'title': location.name,
                            'address': location.address or 'N/A',
                            'post_url': post.url
                        })
        
        return markers
    
    def _generate_html(self, markers: List[dict], center_lat: float, center_lng: float) -> str:
        """Generate HTML content for the map."""
        # Use OpenStreetMap/Leaflet if no valid API key, otherwise use Google Maps
        if self.api_key == "YOUR_API_KEY":
            return self._generate_leaflet_html(markers, center_lat, center_lng)
        else:
            return self._generate_google_maps_html(markers, center_lat, center_lng)
    
    def _generate_leaflet_html(self, markers: List[dict], center_lat: float, center_lng: float) -> str:
        """Generate HTML content using Leaflet (OpenStreetMap) - no API key required."""
        return f"""<!DOCTYPE html>
<html>
<head>
    <title>Instagram Locations Map</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <style>
        body {{
            margin: 0;
            padding: 0;
            font-family: Arial, sans-serif;
        }}
        #map {{
            height: 100vh;
            width: 100%;
        }}
        .info-window {{
            max-width: 300px;
        }}
        .info-window h3 {{
            margin: 0 0 10px 0;
            color: #E1306C;
        }}
        .info-window p {{
            margin: 5px 0;
            font-size: 14px;
        }}
        .info-window a {{
            color: #0095f6;
            text-decoration: none;
        }}
        .info-window a:hover {{
            text-decoration: underline;
        }}
        #stats {{
            position: absolute;
            top: 10px;
            left: 10px;
            background: white;
            padding: 15px;
            border-radius: 8px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.3);
            z-index: 1000;
        }}
        #stats h2 {{
            margin: 0 0 10px 0;
            font-size: 18px;
            color: #E1306C;
        }}
        #stats p {{
            margin: 5px 0;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div id="stats">
        <h2>📍 Instagram Locations</h2>
        <p><strong>Total Locations:</strong> {len(markers)}</p>
        <p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
    </div>
    <div id="map"></div>
    
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script>
        const markers = {json.dumps(markers)};
        
        // Initialize map
        const map = L.map('map').setView([{center_lat}, {center_lng}], 12);
        
        // Add OpenStreetMap tiles
        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
            attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
            maxZoom: 19
        }}).addTo(map);
        
        // Create bounds for auto-fitting
        const bounds = L.latLngBounds();
        
        // Add markers
        markers.forEach((markerData) => {{
            const marker = L.marker([markerData.lat, markerData.lng]).addTo(map);
            
            const popupContent = `
                <div class="info-window">
                    <h3>${{markerData.title}}</h3>
                    <p><strong>Address:</strong><br>${{markerData.address}}</p>
                    <p><strong>Coordinates:</strong><br>${{markerData.lat.toFixed(6)}}, ${{markerData.lng.toFixed(6)}}</p>
                    <p><a href="${{markerData.post_url}}" target="_blank">View Instagram Post →</a></p>
                </div>
            `;
            
            marker.bindPopup(popupContent);
            bounds.extend([markerData.lat, markerData.lng]);
        }});
        
        // Fit map to markers if multiple locations
        if (markers.length > 1) {{
            map.fitBounds(bounds, {{ padding: [50, 50] }});
        }}
    </script>
</body>
</html>"""
    
    def _generate_google_maps_html(self, markers: List[dict], center_lat: float, center_lng: float) -> str:
        """Generate HTML content using Google Maps API."""
        return f"""<!DOCTYPE html>
<html>
<head>
    <title>Instagram Locations Map</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {{
            margin: 0;
            padding: 0;
            font-family: Arial, sans-serif;
        }}
        #map {{
            height: 100vh;
            width: 100%;
        }}
        .info-window {{
            max-width: 300px;
        }}
        .info-window h3 {{
            margin: 0 0 10px 0;
            color: #E1306C;
        }}
        .info-window p {{
            margin: 5px 0;
            font-size: 14px;
        }}
        .info-window a {{
            color: #0095f6;
            text-decoration: none;
        }}
        .info-window a:hover {{
            text-decoration: underline;
        }}
        #stats {{
            position: absolute;
            top: 10px;
            left: 10px;
            background: white;
            padding: 15px;
            border-radius: 8px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.3);
            z-index: 1000;
        }}
        #stats h2 {{
            margin: 0 0 10px 0;
            font-size: 18px;
            color: #E1306C;
        }}
        #stats p {{
            margin: 5px 0;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div id="stats">
        <h2>📍 Instagram Locations</h2>
        <p><strong>Total Locations:</strong> {len(markers)}</p>
        <p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
    </div>
    <div id="map"></div>
    
    <script>
        let map;
        let markers = {json.dumps(markers)};
        
        function initMap() {{
            map = new google.maps.Map(document.getElementById("map"), {{
                zoom: 12,
                center: {{ lat: {center_lat}, lng: {center_lng} }},
                mapTypeId: 'roadmap'
            }});
            
            const bounds = new google.maps.LatLngBounds();
            
            markers.forEach((markerData, index) => {{
                const position = {{ lat: markerData.lat, lng: markerData.lng }};
                
                const marker = new google.maps.Marker({{
                    position: position,
                    map: map,
                    title: markerData.title,
                    animation: google.maps.Animation.DROP,
                    icon: {{
                        url: 'http://maps.google.com/mapfiles/ms/icons/red-dot.png'
                    }}
                }});
                
                const infoWindow = new google.maps.InfoWindow({{
                    content: `
                        <div class="info-window">
                            <h3>${{markerData.title}}</h3>
                            <p><strong>Address:</strong><br>${{markerData.address}}</p>
                            <p><strong>Coordinates:</strong><br>${{markerData.lat.toFixed(6)}}, ${{markerData.lng.toFixed(6)}}</p>
                            <p><a href="${{markerData.post_url}}" target="_blank">View Instagram Post →</a></p>
                        </div>
                    `
                }});
                
                marker.addListener('click', () => {{
                    infoWindow.open(map, marker);
                }});
                
                bounds.extend(position);
            }});
            
            if (markers.length > 1) {{
                map.fitBounds(bounds);
            }}
        }}
        
        window.initMap = initMap;
    </script>
    
    <script async defer
        src="https://maps.googleapis.com/maps/api/js?key={self.api_key}&callback=initMap&loading=async">
    </script>
</body>
</html>"""
