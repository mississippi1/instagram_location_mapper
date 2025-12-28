#!/bin/bash
# Setup script for Instagram Location Mapper

set -e  # Exit on error

echo "================================================"
echo "Instagram Location Mapper - Setup"
echo "================================================"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"

# Create virtual environment (optional but recommended)
read -p "Create virtual environment? (y/n): " create_venv
if [ "$create_venv" = "y" ] || [ "$create_venv" = "Y" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    echo "✓ Virtual environment created and activated"
    echo "  To activate later: source venv/bin/activate"
fi

echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "Downloading spaCy language model..."
python -m spacy download en_core_web_sm

echo ""
echo "================================================"
echo "✓ Setup Complete!"
echo "================================================"
echo ""
echo "Quick Start:"
echo "  1. Single post:     python main.py 'https://www.instagram.com/p/POST_ID/'"
echo "  2. Collection:      python main.py --collection username"
echo "  3. View examples:   python examples.py"
echo "  4. Run tests:       python test_entities.py"
echo ""
echo "Read QUICKSTART.md for more information."
echo ""
