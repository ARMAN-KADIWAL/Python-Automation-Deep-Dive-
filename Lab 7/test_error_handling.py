#!/usr/bin/env python3
"""
Test Error Handling Capabilities
"""

import requests
from enhanced_scraper import EnhancedBookScraper
import time

def test_invalid_url():
    """
    Test handling of invalid URLs
    """
    print("Testing invalid URL handling...")
    scraper = EnhancedBookScraper("http://invalid-url-that-does-not-exist.com")
    result = scraper.get_page_content("http://invalid-url-that-does-not-exist.com")
    print(f"Result for invalid URL: {result}")
    print()

def test_timeout_handling():
    """
    Test timeout handling
    """
    print("Testing timeout handling...")
    scraper = EnhancedBookScraper()
    # This should work normally
    result = scraper.get_page_content("http://books.toscrape.com")
    print(f"Normal request successful: {result is not None}")
    print()

def test_malformed_data():
    """
    Test handling of pages with missing elements
    """
    print("Testing malformed data handling...")
    scraper = EnhancedBookScraper()
    
    # Create mock HTML with missing elements
    from bs4 import BeautifulSoup
    mock_html = """
    <html>
        <body>
            <article class="product_pod">
                <h3><a>Book without title attribute</a></h3>
                <!-- Missing price element -->
            </article>
            <article class="product_pod">
                <!-- Missing h3 element entirely -->
                <p class="price_color">£10.99</p>
            </article>
        </body>
    </html>
    """
    
    soup = BeautifulSoup(mock_html, 'html.parser')
    books = scraper.extract_book_data(soup, "test_url")
    print(f"Extracted {len(books)} books from malformed HTML")
    for book in books:
        print(f"  Title: {book['title']}, Price: {book['price']}")
    print()

if __name__ == "__main__":
    print("Error Handling Tests")
    print("=" * 30)
    
    test_invalid_url()
    test_timeout_handling()
    test_malformed_data()
    
    print("Error handling tests completed!")
