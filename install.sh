#!/bin/bash

echo "=========================================="
echo "JARVIS Installation Script"
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

echo "Python 3 found: $(python3 --version)"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install system dependencies for PyAudio (Linux)
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Detected Linux system. You may need to install system dependencies:"
    echo "  Ubuntu/Debian: sudo apt-get install portaudio19-dev python3-pyaudio"
    echo "  Fedora: sudo dnf install portaudio-devel"
    echo "  Arch: sudo pacman -S portaudio"
fi

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Create config file if it doesn't exist
if [ ! -f config.json ]; then
    echo "Creating config.json from template..."
    cp config.json config.json.backup 2>/dev/null || true
fi

echo ""
echo "=========================================="
echo "Installation complete!"
echo "=========================================="
echo ""
echo "To run JARVIS:"
echo "  1. Activate the virtual environment: source venv/bin/activate"
echo "  2. Run voice mode: python3 jarvis.py"
echo "  3. Or run CLI mode: python3 jarvis_cli.py"
echo ""
echo "Don't forget to configure your API keys in config.json!"
echo ""
