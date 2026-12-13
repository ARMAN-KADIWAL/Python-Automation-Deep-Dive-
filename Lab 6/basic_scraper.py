#!/usr/bin/env python3
"""
Basic Web Scraper
This script fetches HTML content from a URL and extracts all hyperlinks.
"""

import requests
from bs4 import BeautifulSoup
import sys
from urllib.parse import urljoin, urlparse

def fetch_and_parse_links(url):
    """
    Fetch HTML content from URL and extract all hyperlinks
    
    Args:
        url (str): The URL to scrape
        
    Returns:
        list: List of extracted links
    """
    try:
        # Send HTTP GET request to the URL
        print(f"Fetching content from: {url}")
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        print(f"Successfully fetched content. Status code: {response.status_code}")
        print(f"Content length: {len(response.content)} bytes")
        
        # Parse HTML content using BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all anchor tags with href attributes
        links = []
        anchor_tags = soup.find_all('a', href=True)
        
        print(f"Found {len(anchor_tags)} anchor tags")
        
        for tag in anchor_tags:
            href = tag['href']
            # Convert relative URLs to absolute URLs
            absolute_url = urljoin(url, href)
            
            # Get link text (if available)
            link_text = tag.get_text(strip=True)
            
            # Store link information
            link_info = {
                'url': absolute_url,
                'text': link_text if link_text else 'No text',
                'original_href': href
            }
            links.append(link_info)
        
        return links
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return []
    except Exception as e:
        print(f"Error parsing content: {e}")
        return []

def save_links_to_file(links, filename='links.txt'):
    """
    Save extracted links to a text file
    
    Args:
        links (list): List of link dictionaries
        filename (str): Output filename
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("Web Scraping Results\n")
            file.write("=" * 50 + "\n\n")
            
            for i, link in enumerate(links, 1):
                file.write(f"Link {i}:\n")
                file.write(f"  URL: {link['url']}\n")
                file.write(f"  Text: {link['text']}\n")
                file.write(f"  Original href: {link['original_href']}\n")
                file.write("-" * 30 + "\n")
        
        print(f"Successfully saved {len(links)} links to {filename}")
        
    except Exception as e:
        print(f"Error saving links to file: {e}")

def main():
    """
    Main function to run the web scraper
    """
    # Default URL to scrape
    default_url = "https://example.com"
    
    # Check if URL is provided as command line argument
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = default_url
    
    print("=" * 60)
    print("Basic Web Scraper - Lab 6")
    print("=" * 60)
    
    # Validate URL format
    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        print("Error: Invalid URL format. Please provide a complete URL (e.g., https://example.com)")
        return
    
    # Fetch and parse links
    links = fetch_and_parse_links(url)
    
    if links:
        print(f"\nExtracted {len(links)} links:")
        print("-" * 40)
        
        # Display first 5 links as preview
        for i, link in enumerate(links[:5], 1):
            print(f"{i}. {link['text'][:50]}...")
            print(f"   URL: {link['url']}")
            print()
        
        if len(links) > 5:
            print(f"... and {len(links) - 5} more links")
        
        # Save links to file
        save_links_to_file(links)
        
        print(f"\nScraping completed successfully!")
        print(f"Results saved to: links.txt")
        
    else:
        print("No links were extracted. Please check the URL and try again.")

if __name__ == "__main__":
    main()
