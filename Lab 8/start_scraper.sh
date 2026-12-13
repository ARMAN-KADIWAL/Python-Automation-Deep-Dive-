#!/bin/bash

echo "Starting News Scraper..."
echo "========================"

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3."
    exit 1
fi

# Check if required files exist
if [ ! -f "enhanced_scraper.py" ]; then
    echo "enhanced_scraper.py not found. Please ensure the file exists."
    exit 1
fi

if [ ! -f "config.py" ]; then
    echo "config.py not found. Please ensure the file exists."
    exit 1
fi

# Start the scraper
echo "Starting the enhanced news scraper..."
python3 enhanced_scraper.py
